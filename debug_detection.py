"""
Debug script to test detection on actual traces from Langfuse
"""

import os
from datetime import datetime, timedelta, timezone
from langfuse import Langfuse
from hallucinationmonitor import MultiLayerHallucinationDetector, fetch_traces_from_langfuse

try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass

def main():
    # Initialize Langfuse
    langfuse_host = os.getenv("LANGFUSE_HOST", "https://cloud.langfuse.com")
    if not langfuse_host.startswith(("http://", "https://")):
        langfuse_host = f"https://{langfuse_host}"
    
    os.environ["LANGFUSE_HOST"] = langfuse_host
    
    langfuse = Langfuse(
        public_key=os.getenv("LANGFUSE_PUBLIC_KEY"),
        secret_key=os.getenv("LANGFUSE_SECRET_KEY"),
        host=langfuse_host
    )
    
    print("Fetching traces from last 30 days...")
    from_timestamp = datetime.now(timezone.utc) - timedelta(days=30)
    traces = fetch_traces_from_langfuse(langfuse, from_timestamp, limit=1000)
    
    print(f"Found {len(traces)} traces\n")
    
    # Initialize detector
    detector = MultiLayerHallucinationDetector(enable_llm_judge=False)
    
    # Look for the specific trace we know has hallucinations
    target_trace_id = "75236a225c5b0930dea2d5fc95025eb6"
    
    print(f"Looking for trace: {target_trace_id}")
    target_trace = None
    
    for trace in traces:
        trace_id = trace.get('id') if isinstance(trace, dict) else getattr(trace, 'id', None)
        if trace_id == target_trace_id:
            target_trace = trace
            print(f"✓ Found target trace!")
            break
    
    if not target_trace:
        print(f"✗ Target trace not found in fetched traces")
        print(f"\nAll trace IDs found:")
        for i, trace in enumerate(traces[:10]):
            trace_id = trace.get('id') if isinstance(trace, dict) else getattr(trace, 'id', None)
            print(f"  {i+1}. {trace_id}")
        if len(traces) > 10:
            print(f"  ... and {len(traces) - 10} more")
        
        # Try analyzing a few traces anyway
        print(f"\n{'='*80}")
        print("Analyzing first 5 traces for debugging:")
        print('='*80)
        
        for i, trace in enumerate(traces[:5]):
            trace_id = trace.get('id') if isinstance(trace, dict) else getattr(trace, 'id', None)
            print(f"\n--- Trace {i+1}: {trace_id} ---")
            
            # Extract data
            final_answer = detector._extract_final_answer(trace)
            tool_calls = detector._extract_tool_calls(trace)
            
            print(f"Final answer (first 200 chars): {final_answer[:200]}")
            print(f"Tool calls found: {len(tool_calls)}")
            
            if tool_calls:
                for j, tc in enumerate(tool_calls[:3]):
                    print(f"  Tool {j+1}: {tc.get('name')}")
                    output = str(tc.get('output', ''))[:100]
                    print(f"    Output (first 100 chars): {output}")
            
            # Run detection
            result = detector.analyze_trace(trace)
            print(f"\nHallucination detected: {result['hallucination_detected']}")
            if result['hallucination_detected']:
                print(f"Severity: {result['severity']}")
                print(f"Verdict: {result['final_verdict']}")
                
                for layer_name, layer_result in result['detection_layers'].items():
                    if layer_result['detected']:
                        print(f"  {layer_name}: {layer_result['reason']}")
        
        return
    
    # Analyze the target trace
    print(f"\n{'='*80}")
    print(f"ANALYZING TARGET TRACE: {target_trace_id}")
    print('='*80)
    
    # Extract data
    final_answer = detector._extract_final_answer(target_trace)
    tool_calls = detector._extract_tool_calls(target_trace)
    
    print(f"\n1. FINAL ANSWER:")
    print("-" * 80)
    print(final_answer[:500])
    if len(final_answer) > 500:
        print(f"... ({len(final_answer) - 500} more characters)")
    
    print(f"\n2. TOOL CALLS: {len(tool_calls)}")
    print("-" * 80)
    for i, tc in enumerate(tool_calls):
        print(f"\nTool {i+1}:")
        print(f"  Name: {tc.get('name')}")
        print(f"  Input: {tc.get('input')}")
        output = str(tc.get('output', ''))
        print(f"  Output: {output[:200]}")
        if len(output) > 200:
            print(f"    ... ({len(output) - 200} more characters)")
    
    # Run detection
    print(f"\n3. DETECTION RESULT:")
    print("-" * 80)
    result = detector.analyze_trace(target_trace)
    
    print(f"\nHallucination detected: {result['hallucination_detected']}")
    print(f"Severity: {result['severity']}")
    print(f"Verdict: {result['final_verdict']}")
    
    print(f"\n4. LAYER-BY-LAYER RESULTS:")
    print("-" * 80)
    for layer_name, layer_result in result['detection_layers'].items():
        status = "✓ DETECTED" if layer_result['detected'] else "✗ Passed"
        print(f"\n{layer_name}: {status}")
        print(f"  Reason: {layer_result['reason']}")
        if 'confidence' in layer_result:
            print(f"  Confidence: {layer_result['confidence']}")
    
    # If not detected, run manual Layer 2 test
    if not result['detection_layers']['layer2_data_matching']['detected']:
        print(f"\n5. MANUAL LAYER 2 DEBUG:")
        print("-" * 80)
        from hallucinationmonitor import Layer2_DataMatching
        
        answer_numbers = Layer2_DataMatching.extract_numbers(final_answer)
        print(f"Numbers extracted from answer ({len(answer_numbers)}):")
        for num in sorted(answer_numbers, key=lambda x: (len(x), x), reverse=True)[:20]:
            print(f"  {num}")
        
        tool_numbers = set()
        for tc in tool_calls:
            tc_numbers = Layer2_DataMatching.extract_numbers(str(tc.get('output', '')))
            tool_numbers.update(tc_numbers)
        
        print(f"\nNumbers extracted from tool outputs ({len(tool_numbers)}):")
        if tool_numbers:
            for num in sorted(tool_numbers, key=lambda x: (len(x), x), reverse=True)[:20]:
                print(f"  {num}")
        else:
            print("  (none)")
        
        is_hall, reason = Layer2_DataMatching.detect(final_answer, tool_calls)
        print(f"\nLayer 2 detection result:")
        print(f"  Hallucination: {is_hall}")
        print(f"  Reason: {reason}")

if __name__ == "__main__":
    main()
