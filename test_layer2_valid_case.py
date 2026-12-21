"""Test Layer 2 with a VALID case (no hallucination)."""

from hallucinationmonitor import Layer2_DataMatching

# Example from NVDA trace - tool output has REAL data
final_answer = """
Based on the fundamental analysis for NVIDIA (NVDA):

**Financial Metrics:**
- Annual Revenue: $361.8 billion
- P/E Ratio: 14.80
- Market Capitalization: $3.5 trillion
- Debt-to-Equity: 0.15
- Return on Equity: 125.5%

NVIDIA shows strong fundamentals with high revenue and excellent ROE.
"""

# Tool output has the ACTUAL data
tool_calls = [
    {
        'tool': 'get_fundamentals',
        'input': {'ticker': 'NVDA'},
        'output': '''
        {
            "symbol": "NVDA",
            "revenue": "361.8B",
            "pe_ratio": 14.80,
            "market_cap": "3.5T",
            "debt_to_equity": 0.15,
            "roe": 125.5,
            "eps": 24.50
        }
        '''
    }
]

print("=" * 80)
print("TEST: Layer 2 - Valid Case (No Hallucination)")
print("=" * 80)

print("\n1. FINAL ANSWER:")
print("-" * 80)
print(final_answer)

print("\n2. TOOL OUTPUT (has real data):")
print("-" * 80)
print(tool_calls[0]['output'])

print("\n3. EXTRACTING NUMBERS FROM ANSWER:")
print("-" * 80)
answer_numbers = Layer2_DataMatching.extract_numbers(final_answer)
print(f"Found {len(answer_numbers)} numbers in answer:")
for num in sorted(answer_numbers, key=lambda x: (len(x), x), reverse=True):
    print(f"  • {num}")

print("\n4. EXTRACTING NUMBERS FROM TOOL OUTPUTS:")
print("-" * 80)
tool_numbers = set()
for tc in tool_calls:
    output_numbers = Layer2_DataMatching.extract_numbers(str(tc.get('output', '')))
    tool_numbers.update(output_numbers)
    
print(f"Found {len(tool_numbers)} numbers in tool outputs:")
for num in sorted(tool_numbers, key=lambda x: (len(x), x), reverse=True):
    print(f"  • {num}")

print("\n5. DETECTION RESULT:")
print("-" * 80)
is_hallucination, reason = Layer2_DataMatching.detect(final_answer, tool_calls)

if is_hallucination:
    print("❌ FALSE POSITIVE: Incorrectly flagged as hallucination!")
    print(f"Reason: {reason}")
else:
    print("✅ CORRECT: No hallucination detected")
    print(f"Reason: {reason}")

print("\n" + "=" * 80)
print("TEST CONCLUSION:")
print("=" * 80)
if not is_hallucination:
    print("✅ SUCCESS: Layer 2 correctly passed valid data!")
    print("   All numbers in the answer were found in tool outputs.")
else:
    print("❌ FAILURE: False positive - valid data incorrectly flagged.")
