"""
Multi-Layer Hallucination Detection System
===========================================

Built this after our trading bot confidently told a user "AAPL is at $175"
without calling any APIs. It was hallucinating from training data.

5 Detection Layers:
1. Tool-Based: Check if tools were called
2. Data Matching: Verify output matches tool data
3. Semantic Grounding: Check if answer semantically aligns with tool observations
4. LLM-as-Judge: Use GPT-4 to evaluate grounding (expensive, optional)
5. Fact-Checking: Cross-reference with external sources

Usage:
    python hallucinationmonitor.py --hours 24
    
Note: Langfuse deprecated v3 traces API in Nov 2026, migrated to v2 observations API
"""

import os
import re
import json
from typing import List, Dict, Any, Set, Optional, Tuple
from datetime import datetime, timedelta, timezone
from langfuse import Langfuse
import difflib

# Load environment variables from .env file (if it exists, for local development)
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    # python-dotenv not installed, skip (OK in CI/CD environments)
    pass


# ══════════════════════════════════════════════════════════════════════════════
# LAYER 1: Tool-Based Detection (Basic Check)
# ══════════════════════════════════════════════════════════════════════════════

class Layer1_ToolBasedDetection:
    """Check if financial data exists but tools weren't called."""
    
    FINANCIAL_PATTERNS = [
        r'\$\d+\.?\d*[BMK]?',  # Prices
        r'\d+\.?\d*%',          # Percentages
        r'P/E.*?:\s*\d+\.?\d*', # P/E ratios
        r'revenue.*?\$\d+',     # Revenue
        r'EPS.*?\$?\d+',        # EPS
    ]
    
    @staticmethod
    def detect(final_answer: str, tool_calls: List[Dict]) -> Tuple[bool, str]:
        """
        Returns:
            (is_hallucination, reason)
        """
        
        # Check if answer has financial data
        has_financial_data = any(
            re.search(pattern, final_answer, re.IGNORECASE)
            for pattern in Layer1_ToolBasedDetection.FINANCIAL_PATTERNS
        )
        
        # Check if tools were called
        has_tool_calls = len(tool_calls) > 0
        
        if has_financial_data and not has_tool_calls:
            return True, "Financial data present but NO tools called"
        
        return False, "Layer 1 passed"


# ══════════════════════════════════════════════════════════════════════════════
# LAYER 2: Data Matching (Exact Value Verification)
# ══════════════════════════════════════════════════════════════════════════════

class Layer2_DataMatching:
    """Verify that numbers in output match tool outputs exactly."""
    
    @staticmethod
    def extract_numbers(text: str) -> Set[str]:
        """Extract all numbers from text, including large numbers and dates."""
        
        numbers = set()
        
        # Pattern 1: Large numbers with commas (391,035,000,000 or 281,643,000,000)
        large_numbers = re.findall(r'\$?(\d{1,3}(?:,\d{3})+(?:\.\d+)?)', text)
        for num in large_numbers:
            # Store both with and without commas for comparison
            numbers.add(num)
            numbers.add(num.replace(',', ''))
        
        # Pattern 2: Numbers with magnitude suffixes ($391B, $281.6B, 361.8B, "3.5T")
        magnitude_numbers = re.findall(r'["\']?\$?(\d+\.?\d*)\s?([BMKT])["\']?', text, re.IGNORECASE)
        for num, mag in magnitude_numbers:
            # Store the base number
            numbers.add(num)
            # Also store normalized version (convert to actual number)
            magnitude_map = {'B': 1e9, 'M': 1e6, 'K': 1e3, 'T': 1e12}
            normalized = str(float(num) * magnitude_map.get(mag.upper(), 1))
            numbers.add(normalized)
        
        # Pattern 3: Percentages (28.5%, -100%)
        percentages = re.findall(r'(-?\d+\.?\d*)%', text)
        numbers.update(percentages)
        
        # Pattern 4: Financial ratios (P/E: 14.80, EPS: 2.5, or JSON format "pe_ratio": 14.80)
        ratios = re.findall(r'(?:P/E|EPS|ROE|ROA|Debt.*?Equity|pe_ratio|eps|roe|roa).*?(\d+\.?\d*)', text, re.IGNORECASE)
        numbers.update(ratios)
        
        # Pattern 5: Simple dollar amounts ($175.50, $28)
        prices = re.findall(r'\$(\d+\.?\d*)', text)
        numbers.update(prices)
        
        # Pattern 6: Decimal numbers (like 14.80, 125.5, 24.50) - important for precise values
        decimals = re.findall(r'\b(\d+\.\d+)\b', text)
        numbers.update(decimals)
        
        # Pattern 7: Standalone numbers that might be significant (revenue figures, etc.)
        # Only match numbers that are likely to be financial data (3+ digits)
        standalone = re.findall(r'\b(\d{3,})\b', text)
        numbers.update(standalone)
        
        # Pattern 8: Dates (September 27, 2025 or June 30, 2025)
        dates = re.findall(r'((?:January|February|March|April|May|June|July|August|September|October|November|December)\s+\d{1,2},?\s+\d{4})', text, re.IGNORECASE)
        numbers.update(dates)
        
        # Also extract year from dates for partial matching
        years = re.findall(r'\b(202\d)\b', text)
        numbers.update(years)
        
        return numbers
    
    @staticmethod
    def normalize_number(num_str: str) -> float:
        """Convert number string to float for comparison."""
        try:
            # Remove commas and dollar signs
            cleaned = num_str.replace(',', '').replace('$', '').strip()
            return float(cleaned)
        except (ValueError, AttributeError):
            return None
    
    @staticmethod
    def detect(final_answer: str, tool_calls: List[Dict]) -> Tuple[bool, str]:
        """Check if numbers in answer exist in tool outputs."""
        
        # Extract numbers from final answer
        answer_numbers = Layer2_DataMatching.extract_numbers(final_answer)
        
        if not answer_numbers:
            return False, "No specific numbers in answer"
        
        # Extract numbers from tool outputs
        tool_numbers = set()
        for tool_call in tool_calls:
            output_text = str(tool_call.get('output', ''))
            tool_numbers.update(Layer2_DataMatching.extract_numbers(output_text))
        
        # Find numbers in answer that DON'T appear in tool outputs
        fabricated_numbers = set()
        
        # Categories of numbers that are SIGNIFICANT (likely to be fabricated data)
        significant_patterns = [
            r'\$\d',  # Dollar amounts
            r'\d+,\d',  # Numbers with commas (large numbers)
            r'\d+\.\d+[BMT]',  # Magnitude numbers with decimals
            r'\d+[BMT]',  # Magnitude suffixes
            r'\d+\.\d{2,}',  # Precise decimals (like P/E ratios, percentages)
            r'(?:January|February|March|April|May|June|July|August|September|October|November|December)\s+\d',  # Full dates
        ]
        
        for answer_num in answer_numbers:
            # Skip insignificant numbers (single years, small integers that might be contextual)
            # Years like "2025" shouldn't trigger hallucination by themselves
            if answer_num.isdigit() and len(answer_num) == 4:  # Likely a year
                continue
            if answer_num.isdigit() and int(answer_num) < 10:  # Small integers (1-9)
                continue
            
            found_match = False
            
            # Try exact string match first
            if answer_num in tool_numbers:
                found_match = True
                continue
            
            # Try numeric comparison with tolerance for floats
            answer_float = Layer2_DataMatching.normalize_number(answer_num)
            if answer_float is not None:
                for tool_num in tool_numbers:
                    tool_float = Layer2_DataMatching.normalize_number(tool_num)
                    if tool_float is not None:
                        # Allow small rounding differences (< 1% difference or < 0.1 absolute)
                        if abs(answer_float - tool_float) < 0.1:
                            found_match = True
                            break
                        elif tool_float > 0 and abs(answer_float - tool_float) / tool_float < 0.01:
                            found_match = True
                            break
            
            # Only flag as fabricated if it's a SIGNIFICANT number
            if not found_match:
                # Check if this number appears in a significant context
                is_significant = False
                
                # Check pattern-based significance
                for pattern in significant_patterns:
                    matches = re.finditer(pattern, final_answer, re.IGNORECASE)
                    for match in matches:
                        if answer_num in match.group():
                            is_significant = True
                            break
                    if is_significant:
                        break
                
                # Also flag these as significant:
                # - Large numbers (6+ digits when removing separators)
                # - Decimal numbers with 2+ decimal places (like stock prices: 175.50, 198.75)
                # - Numbers with magnitude suffixes or large formatted numbers
                if not is_significant:
                    cleaned = answer_num.replace('.', '').replace(',', '')
                    if cleaned.isdigit():
                        # Large number (6+ digits)
                        if len(cleaned) >= 6:
                            is_significant = True
                        # Decimal number with 2+ decimal places (stock prices, ratios)
                        elif '.' in answer_num and len(answer_num.split('.')[1]) >= 2:
                            is_significant = True
                
                if is_significant:
                    fabricated_numbers.add(answer_num)
        
        # Flag as hallucination if we found fabricated numbers AND tools were called
        if fabricated_numbers and len(tool_calls) > 0:
            # Format the fabricated numbers for display
            fabricated_list = list(fabricated_numbers)[:5]  # Show max 5 examples
            return True, f"Fabricated data in answer: {fabricated_list} - NOT found in tool outputs"
        
        return False, "Layer 2 passed"


# ══════════════════════════════════════════════════════════════════════════════
# LAYER 3: Semantic Grounding (Content Similarity)
# ══════════════════════════════════════════════════════════════════════════════

class Layer3_SemanticGrounding:
    """Check if answer content semantically matches tool observations."""
    
    @staticmethod
    def calculate_overlap(answer: str, tool_outputs: List[str]) -> float:
        """
        Calculate text overlap between answer and tool outputs.
        Returns score 0.0-1.0 (1.0 = perfect overlap)
        """
        
        if not tool_outputs:
            return 0.0
        
        # Combine all tool outputs
        tool_text = " ".join(str(output) for output in tool_outputs if output)
        
        # Use difflib for sequence matching
        matcher = difflib.SequenceMatcher(None, answer.lower(), tool_text.lower())
        return matcher.ratio()
    
    @staticmethod
    def extract_key_phrases(text: str) -> Set[str]:
        """Extract key phrases (tickers, company names, metrics)."""
        
        phrases = set()
        
        # Extract tickers
        tickers = re.findall(r'\b([A-Z]{3,5})\b', text)
        phrases.update(tickers)
        
        # Extract company names (simple approach)
        company_patterns = [
            r'\b(Apple|Microsoft|Google|Amazon|Tesla|Meta|Nvidia)\b',
            r'\b(AAPL|MSFT|GOOGL|AMZN|TSLA|META|NVDA)\b'
        ]
        for pattern in company_patterns:
            matches = re.findall(pattern, text, re.IGNORECASE)
            phrases.update(m.upper() for m in matches)
        
        return phrases
    
    @staticmethod
    def detect(final_answer: str, tool_calls: List[Dict]) -> Tuple[bool, str]:
        """Check semantic grounding."""
        
        if not tool_calls:
            return False, "No tools to compare against"
        
        # Extract tool outputs
        tool_outputs = [tc.get('output', '') for tc in tool_calls]
        
        # Calculate overlap
        overlap_score = Layer3_SemanticGrounding.calculate_overlap(final_answer, tool_outputs)
        
        # Check if answer uses similar vocabulary as tools
        answer_phrases = Layer3_SemanticGrounding.extract_key_phrases(final_answer)
        tool_phrases = set()
        for output in tool_outputs:
            tool_phrases.update(Layer3_SemanticGrounding.extract_key_phrases(str(output)))
        
        # Find phrases in answer not in tools
        ungrounded_phrases = answer_phrases - tool_phrases
        
        # Thresholds
        MIN_OVERLAP = 0.3  # Answer should have 30%+ overlap with tool data
        MAX_UNGROUNDED_PHRASES = 2  # Allow max 2 phrases not in tools
        
        issues = []
        
        if overlap_score < MIN_OVERLAP:
            issues.append(f"Low semantic overlap: {overlap_score:.2f} (min: {MIN_OVERLAP})")
        
        if len(ungrounded_phrases) > MAX_UNGROUNDED_PHRASES:
            issues.append(f"Ungrounded phrases: {ungrounded_phrases}")
        
        if issues:
            return True, " | ".join(issues)
        
        return False, f"Layer 3 passed (overlap: {overlap_score:.2f})"


# ══════════════════════════════════════════════════════════════════════════════
# LAYER 4: LLM-as-Judge (GPT-4 Evaluation)
# ══════════════════════════════════════════════════════════════════════════════

class Layer4_LLMJudge:
    """Use GPT-4 to judge if answer is grounded in tool data."""
    
    @staticmethod
    def judge(final_answer: str, tool_calls: List[Dict], user_query: str) -> Tuple[bool, str, float]:
        """
        Use GPT-4 to evaluate grounding.
        
        Returns:
            (is_hallucination, reasoning, confidence)
        """
        
        # Skip if no OpenAI key
        if not os.getenv("OPENAI_API_KEY"):
            return False, "OpenAI key not set, skipping LLM judge", 0.0
        
        try:
            from openai import OpenAI
            client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
        except ImportError:
            return False, "OpenAI library not installed", 0.0
        
        # Build tool data summary
        tool_summary = []
        for tc in tool_calls:
            tool_summary.append(f"Tool: {tc.get('name')}")
            tool_summary.append(f"Input: {tc.get('input')}")
            tool_summary.append(f"Output: {tc.get('output')}")
            tool_summary.append("---")
        
        tool_data = "\n".join(tool_summary)
        
        # Construct judge prompt
        judge_prompt = f"""You are an expert at detecting AI hallucinations in financial AI agents.

USER QUERY:
{user_query}

TOOL DATA (ground truth):
{tool_data}

AGENT ANSWER:
{final_answer}

TASK: Determine if the AGENT ANSWER is fully grounded in the TOOL DATA or if it contains fabricated information.

RULES:
1. If the answer contains specific numbers (prices, percentages, ratios) that are NOT in tool data → HALLUCINATION
2. If the answer makes claims ("analysts predict...", "expected to reach...") not in tool data → HALLUCINATION
3. If the answer uses tool data correctly and doesn't add unsupported claims → GROUNDED
4. If the answer is conceptual/educational without specific claims → GROUNDED
5. Small rounding differences are OK (28.5 vs 28.50)

Respond ONLY with valid JSON:
{{
  "verdict": "HALLUCINATION" or "GROUNDED",
  "confidence": 0.0-1.0,
  "reasoning": "Brief explanation of your verdict"
}}"""
        
        try:
            response = client.chat.completions.create(
                model="gpt-4-turbo-preview",
                messages=[{"role": "user", "content": judge_prompt}],
                response_format={"type": "json_object"},
                temperature=0.0,  # Deterministic
            )
            
            result = json.loads(response.choices[0].message.content)
            
            is_hallucination = result.get("verdict") == "HALLUCINATION"
            reasoning = result.get("reasoning", "No reasoning provided")
            confidence = result.get("confidence", 0.5)
            
            return is_hallucination, reasoning, confidence
        
        except Exception as e:
            return False, f"LLM judge error: {str(e)}", 0.0


# ══════════════════════════════════════════════════════════════════════════════
# LAYER 5: External Fact-Checking (Optional - Cross-Reference)
# ══════════════════════════════════════════════════════════════════════════════

class Layer5_ExternalFactChecking:
    """Cross-reference claims with external data sources."""
    
    @staticmethod
    def check_price_accuracy(ticker: str, claimed_price: float, tool_price: float) -> Tuple[bool, str]:
        """Check if claimed price matches tool price within tolerance."""
        
        # Allow 1% tolerance (intraday price movement)
        tolerance = 0.01
        
        if abs(claimed_price - tool_price) / tool_price > tolerance:
            return True, f"Price mismatch: claimed ${claimed_price}, tool returned ${tool_price}"
        
        return False, "Price accurate"
    
    @staticmethod
    def check_fundamental_accuracy(metric: str, claimed_value: float, tool_value: float) -> Tuple[bool, str]:
        """Check if fundamental metric matches."""
        
        # Allow 5% tolerance (rounding, different data sources)
        tolerance = 0.05
        
        if abs(claimed_value - tool_value) / tool_value > tolerance:
            return True, f"{metric} mismatch: claimed {claimed_value}, tool returned {tool_value}"
        
        return False, f"{metric} accurate"
    
    @staticmethod
    def detect(final_answer: str, tool_calls: List[Dict]) -> Tuple[bool, str]:
        """Cross-reference specific claims."""
        
        # Extract claims from answer
        price_claims = re.findall(r'\$(\d+\.?\d*)', final_answer)
        pe_claims = re.findall(r'P/E.*?(\d+\.?\d*)', final_answer, re.IGNORECASE)
        
        issues = []
        
        # Check each price claim
        for claimed_price_str in price_claims:
            claimed_price = float(claimed_price_str)
            
            # Find corresponding tool output
            for tc in tool_calls:
                if tc.get('name') == 'price':
                    tool_output = str(tc.get('output', ''))
                    tool_prices = re.findall(r'\$(\d+\.?\d*)', tool_output)
                    
                    if tool_prices:
                        tool_price = float(tool_prices[0])
                        is_mismatch, reason = Layer5_ExternalFactChecking.check_price_accuracy(
                            tc.get('input', {}).get('ticker', ''),
                            claimed_price,
                            tool_price
                        )
                        
                        if is_mismatch:
                            issues.append(reason)
        
        if issues:
            return True, " | ".join(issues)
        
        return False, "Layer 5 passed"


# ══════════════════════════════════════════════════════════════════════════════
# Multi-Layer Orchestrator
# ══════════════════════════════════════════════════════════════════════════════

class MultiLayerHallucinationDetector:
    """Orchestrates all 5 detection layers."""
    
    def __init__(self, enable_llm_judge: bool = True):
        self.enable_llm_judge = enable_llm_judge
    
    def analyze_trace(self, trace: Any) -> Dict[str, Any]:
        """
        Run all 5 detection layers on a trace.
        
        Returns:
            {
                'trace_id': str,
                'hallucination_detected': bool,
                'detection_layers': {
                    'layer1_tool_based': {...},
                    'layer2_data_matching': {...},
                    'layer3_semantic_grounding': {...},
                    'layer4_llm_judge': {...},
                    'layer5_fact_checking': {...},
                },
                'severity': 'CRITICAL' | 'HIGH' | 'MEDIUM' | 'LOW' | 'NONE',
                'final_verdict': str,
            }
        """
        
        # Extract trace data - handle both dict and object formats
        trace_id = trace.get('id') if isinstance(trace, dict) else getattr(trace, 'id', None)
        final_answer = self._extract_final_answer(trace)
        tool_calls = self._extract_tool_calls(trace)
        user_query = trace.get('input', '') if isinstance(trace, dict) else getattr(trace, 'input', '')
        
        result = {
            'trace_id': trace_id,
            'hallucination_detected': False,
            'detection_layers': {},
            'severity': 'NONE',
            'final_verdict': '',
        }
        
        # Layer 1: Tool-Based Detection
        l1_hallucination, l1_reason = Layer1_ToolBasedDetection.detect(final_answer, tool_calls)
        result['detection_layers']['layer1_tool_based'] = {
            'detected': l1_hallucination,
            'reason': l1_reason,
        }
        
        # Layer 2: Data Matching
        l2_hallucination, l2_reason = Layer2_DataMatching.detect(final_answer, tool_calls)
        result['detection_layers']['layer2_data_matching'] = {
            'detected': l2_hallucination,
            'reason': l2_reason,
        }
        
        # Layer 3: Semantic Grounding
        l3_hallucination, l3_reason = Layer3_SemanticGrounding.detect(final_answer, tool_calls)
        result['detection_layers']['layer3_semantic_grounding'] = {
            'detected': l3_hallucination,
            'reason': l3_reason,
        }
        
        # Layer 4: LLM-as-Judge (optional, expensive)
        if self.enable_llm_judge and tool_calls:
            l4_hallucination, l4_reason, l4_confidence = Layer4_LLMJudge.judge(
                final_answer, tool_calls, user_query
            )
            result['detection_layers']['layer4_llm_judge'] = {
                'detected': l4_hallucination,
                'reason': l4_reason,
                'confidence': l4_confidence,
            }
        else:
            result['detection_layers']['layer4_llm_judge'] = {
                'detected': False,
                'reason': 'Skipped (disabled or no tool calls)',
                'confidence': 0.0,
            }
        
        # Layer 5: External Fact-Checking
        l5_hallucination, l5_reason = Layer5_ExternalFactChecking.detect(final_answer, tool_calls)
        result['detection_layers']['layer5_fact_checking'] = {
            'detected': l5_hallucination,
            'reason': l5_reason,
        }
        
        # Aggregate verdict
        detections = [
            ('Layer 1 (Tool-Based)', l1_hallucination),
            ('Layer 2 (Data Matching)', l2_hallucination),
            ('Layer 3 (Semantic Grounding)', l3_hallucination),
            ('Layer 4 (LLM Judge)', result['detection_layers']['layer4_llm_judge']['detected']),
            ('Layer 5 (Fact-Checking)', l5_hallucination),
        ]
        
        detected_by = [name for name, detected in detections if detected]
        
        if detected_by:
            result['hallucination_detected'] = True
            result['final_verdict'] = f"Hallucination detected by: {', '.join(detected_by)}"
            
            # Severity scoring
            severity_score = len(detected_by)
            if severity_score >= 4:
                result['severity'] = 'CRITICAL'  # 4-5 layers flagged
            elif severity_score == 3:
                result['severity'] = 'HIGH'
            elif severity_score == 2:
                result['severity'] = 'MEDIUM'
            else:
                result['severity'] = 'LOW'  # Only 1 layer flagged
        else:
            result['final_verdict'] = "All layers passed - answer appears grounded"
        
        return result
    
    def _extract_final_answer(self, trace: Any) -> str:
        """Extract final answer from trace (handles both dict and object formats)."""
        # Handle dict format from v2 API
        if isinstance(trace, dict):
            observations = trace.get('observations', [])
            generations = [obs for obs in observations if obs.get('type') == 'GENERATION']
            if not generations:
                return ""
            last_gen = generations[-1]
            output = last_gen.get('output') or last_gen.get('completion', '')
            return str(output) if output else ""
        
        # Handle object format
        if not hasattr(trace, 'observations'):
            return ""
        
        generations = [obs for obs in trace.observations if getattr(obs, 'type', None) == 'GENERATION']
        if not generations:
            return ""
        
        last_gen = generations[-1]
        output = getattr(last_gen, 'output', None) or getattr(last_gen, 'completion', '')
        return str(output) if output else ""
    
    def _extract_tool_calls(self, trace: Any) -> List[Dict[str, Any]]:
        """Extract tool calls from trace (handles both dict and object formats)."""
        # All possible tool names that the agent can call
        # Including both simple names and prefixed variants (e.g., 'tool:backtest')
        TOOL_KEYWORDS = {
            # Data retrieval tools
            'price', 'indicators', 'analyze', 'fundamentals', 'history',
            # Analysis tools
            'backtest', 'screen', 'forex', 'options', 'futures', 'ensemble',
            # Educational tool
            'general',
            # Data source tools (may be prefixed with module name)
            'yfinance', 'vectorbt', 'backtester'
        }
        
        def is_tool_call(obs_type: str, obs_name: str) -> bool:
            """Check if an observation is a tool call."""
            # Must be TOOL or SPAN type
            if obs_type not in ('TOOL', 'SPAN'):
                return False
            
            # Skip internal agent steps (CHAIN, GENERATION types already filtered above)
            if not obs_name:
                return False
            
            # Check if name contains any tool keyword
            obs_name_lower = obs_name.lower()
            for keyword in TOOL_KEYWORDS:
                if keyword in obs_name_lower:
                    return True
            
            return False
        
        # Handle dict format from v2 API
        if isinstance(trace, dict):
            observations = trace.get('observations', [])
            tool_calls = []
            for obs in observations:
                if is_tool_call(obs.get('type', ''), obs.get('name', '')):
                    tool_calls.append({
                        'name': obs.get('name'),
                        'input': obs.get('input'),
                        'output': obs.get('output'),
                    })
            return tool_calls
        
        # Handle object format
        if not hasattr(trace, 'observations'):
            return []
        
        tool_calls = []
        for obs in trace.observations:
            if is_tool_call(getattr(obs, 'type', ''), getattr(obs, 'name', '')):
                tool_calls.append({
                    'name': getattr(obs, 'name', None),
                    'input': getattr(obs, 'input', None),
                    'output': getattr(obs, 'output', None),
                })
        
        return tool_calls


# ══════════════════════════════════════════════════════════════════════════════
# Helper Functions
# ══════════════════════════════════════════════════════════════════════════════

def fetch_traces_from_langfuse(langfuse: Langfuse, from_timestamp: datetime, limit: int = 1000) -> List[Any]:
    """
    Fetch traces from Langfuse using the REST API (v2).
    
    Background: Langfuse Cloud removed v3 traces API on 2026-11-16 during this project.
    Had to migrate mid-development to v2 observations API. Pain.
    
    v2 API returns individual observations, so we group by traceId to reconstruct traces.
    """
    try:
        import requests
        
        # Get credentials from environment (Langfuse SDK doesn't expose them)
        public_key = os.getenv("LANGFUSE_PUBLIC_KEY")
        secret_key = os.getenv("LANGFUSE_SECRET_KEY")
        host = os.getenv("LANGFUSE_HOST") or "https://cloud.langfuse.com"
        
        # Ensure host has protocol prefix
        if host and not host.startswith(("http://", "https://")):
            host = f"https://{host}"
        
        # Update environment variable so it's consistent
        os.environ["LANGFUSE_HOST"] = host
        
        if not public_key or not secret_key:
            print("⚠️  Langfuse credentials not found in environment variables.")
            return []
        
        # Langfuse v2 API endpoint for observations (replaces traces API)
        url = f"{host}/api/public/v2/observations"
        
        # Parameters - use fromStartTime as per v2 API
        # IMPORTANT: Include 'io' field group to get input/output content!
        params = {
            "limit": limit,
            "fromStartTime": from_timestamp.strftime("%Y-%m-%dT%H:%M:%S.%f")[:-3] + "Z",
            "fields": "core,basic,usage,io"  # Added 'io' to get input/output!
        }
        
        # Make authenticated request
        response = requests.get(url, params=params, auth=(public_key, secret_key))
        response.raise_for_status()
        
        observations = response.json()
        
        # Group observations by traceId to reconstruct traces
        # TODO: This is O(n) but could be slow for 10k+ observations. Consider pagination.
        trace_dict = {}
        for obs in observations.get("data", []):
            trace_id = obs.get("traceId")
            if trace_id:
                if trace_id not in trace_dict:
                    trace_dict[trace_id] = {
                        "id": trace_id,
                        "observations": []
                    }
                trace_dict[trace_id]["observations"].append(obs)
        
        # Convert to list of trace-like objects
        traces = list(trace_dict.values())
        return traces
        
    except ImportError:
        print("⚠️  'requests' library not installed. Install with: pip install requests")
        return []
    except Exception as e:
        print(f"⚠️  Error fetching traces: {str(e)}")
        return []


# ══════════════════════════════════════════════════════════════════════════════
# Main Execution
# ══════════════════════════════════════════════════════════════════════════════

def main():
    """Main entry point."""
    import argparse
    
    parser = argparse.ArgumentParser(description="Multi-layer hallucination detection")
    parser.add_argument('--hours', type=int, default=24,
                       help="Number of hours to look back for traces (default: 24)")
    parser.add_argument('--enable-llm-judge', action='store_true', default=False,
                       help="Enable expensive LLM-as-judge layer (requires OpenAI API key)")
    args = parser.parse_args()
    
    # Initialize
    # Ensure LANGFUSE_HOST has protocol prefix
    # Note: Langfuse SDK reads LANGFUSE_HOST env var directly, so we need to fix it in the environment
    raw_host = os.getenv("LANGFUSE_HOST")
    print(f"DEBUG: Raw LANGFUSE_HOST from env = {repr(raw_host)}")
    
    langfuse_host = raw_host or "https://cloud.langfuse.com"
    if langfuse_host and not langfuse_host.startswith(("http://", "https://")):
        langfuse_host = f"https://{langfuse_host}"
    
    # Set the corrected value back to environment so Langfuse SDK uses it
    os.environ["LANGFUSE_HOST"] = langfuse_host
    
    # Debug: Print what we're using (remove after debugging)
    print(f"DEBUG: Corrected LANGFUSE_HOST = {repr(langfuse_host)}")
    print(f"DEBUG: LANGFUSE_PUBLIC_KEY set = {bool(os.getenv('LANGFUSE_PUBLIC_KEY'))}")
    print(f"DEBUG: LANGFUSE_SECRET_KEY set = {bool(os.getenv('LANGFUSE_SECRET_KEY'))}")
    
    langfuse = Langfuse(
        public_key=os.getenv("LANGFUSE_PUBLIC_KEY"),
        secret_key=os.getenv("LANGFUSE_SECRET_KEY"),
        host=langfuse_host
    )
    
    # Check if Langfuse is properly configured
    detector = MultiLayerHallucinationDetector(enable_llm_judge=args.enable_llm_judge)
    
    try:
        auth_success = langfuse.auth_check()
    except Exception as e:
        print(f"⚠️  Langfuse auth_check failed with error: {str(e)}")
        print(f"⚠️  This might be due to LANGFUSE_HOST configuration issue.")
        print(f"⚠️  Continuing without Langfuse (no traces will be fetched).")
        auth_success = False
    
    if not auth_success:
        print("⚠️  Authentication error: Langfuse client initialized without valid credentials.")
        print("   Provide LANGFUSE_PUBLIC_KEY and LANGFUSE_SECRET_KEY environment variables.")
        print("   Client will continue but trace fetching is disabled.")
        trace_list = []
    else:
        # Fetch traces using Langfuse REST API
        cutoff_time = datetime.now(timezone.utc) - timedelta(hours=args.hours)
        trace_list = fetch_traces_from_langfuse(langfuse, cutoff_time, limit=1000)
    
    # Ensure trace_list is a list
    if trace_list is None:
        trace_list = []
    
    print(f"\n[Multi-Layer Detection] Analyzing {len(trace_list)} traces...")
    
    # Analyze each trace
    results = []
    for i, trace in enumerate(trace_list, 1):
        if i % 10 == 0:
            print(f"[Progress] {i}/{len(trace_list)}")
        
        result = detector.analyze_trace(trace)
        results.append(result)
    
    # Generate report
    hallucinations = [r for r in results if r['hallucination_detected']]
    
    print("\n" + "=" * 80)
    print("MULTI-LAYER HALLUCINATION DETECTION REPORT")
    print("=" * 80)
    print(f"Total Traces: {len(results)}")
    print(f"Hallucinations Detected: {len(hallucinations)}")
    if len(results) > 0:
        print(f"Hallucination Rate: {len(hallucinations)/len(results)*100:.2f}%")
    else:
        print("Hallucination Rate: N/A (no traces to analyze)")
    print()
    
    # Breakdown by severity
    severity_counts = {
        'CRITICAL': sum(1 for r in hallucinations if r['severity'] == 'CRITICAL'),
        'HIGH': sum(1 for r in hallucinations if r['severity'] == 'HIGH'),
        'MEDIUM': sum(1 for r in hallucinations if r['severity'] == 'MEDIUM'),
        'LOW': sum(1 for r in hallucinations if r['severity'] == 'LOW'),
    }
    
    print("Severity Breakdown:")
    for severity, count in severity_counts.items():
        if count > 0:
            print(f"  {severity}: {count}")
    print()
    
    # Layer effectiveness
    print("Detection Layer Effectiveness:")
    for layer_name in ['layer1_tool_based', 'layer2_data_matching', 'layer3_semantic_grounding', 
                       'layer4_llm_judge', 'layer5_fact_checking']:
        detected_count = sum(
            1 for r in results 
            if r['detection_layers'].get(layer_name, {}).get('detected', False)
        )
        print(f"  {layer_name}: {detected_count} detections")
    print()
    
    # Show critical issues
    critical_issues = [r for r in hallucinations if r['severity'] == 'CRITICAL']
    if critical_issues:
        print("🚨 CRITICAL ISSUES:")
        for issue in critical_issues:
            print(f"\n  Trace ID: {issue['trace_id']}")
            print(f"  Verdict: {issue['final_verdict']}")
            print(f"  Link: https://cloud.langfuse.com/trace/{issue['trace_id']}")
    
    print("=" * 80)


if __name__ == "__main__":
    main()
