"""Test the enhanced Layer 2 detection with hallucination example."""

from hallucinationmonitor import Layer2_DataMatching

# Example from trace 75236a225c5b0930dea2d5fc95025eb6
# The agent fabricated revenue figures that don't exist in tool outputs

final_answer = """
Based on the latest financial data:

**Apple Inc. (AAPL)**
- Annual Revenue: $391,035,000,000 (fiscal year ending September 27, 2025)
- P/E Ratio: 32.5
- Market Cap: $2.8T

**Microsoft Corporation (MSFT)**
- Annual Revenue: $281,643,000,000 (fiscal year ending June 30, 2025)
- P/E Ratio: 35.2
- Market Cap: $2.5T

Apple has higher revenue at $391B compared to Microsoft's $281.6B.
"""

# Tool output had NO actual numbers, just placeholder
tool_calls = [
    {
        'tool': 'analyze_fundamentals',
        'input': {'ticker': 'AAPL'},
        'output': 'Indicator data for AAPL, MSFT has already been fetched and is ready for analysis. [DATA READY]'
    }
]

print("=" * 80)
print("TEST: Enhanced Layer 2 - Hallucination Detection")
print("=" * 80)

print("\n1. FINAL ANSWER (contains fabricated data):")
print("-" * 80)
print(final_answer)

print("\n2. TOOL OUTPUT (no actual numbers):")
print("-" * 80)
print(tool_calls[0]['output'])

print("\n3. EXTRACTING NUMBERS FROM ANSWER:")
print("-" * 80)
answer_numbers = Layer2_DataMatching.extract_numbers(final_answer)
print(f"Found {len(answer_numbers)} numbers/dates in answer:")
for num in sorted(answer_numbers, key=lambda x: (len(x), x), reverse=True):
    print(f"  • {num}")

print("\n4. EXTRACTING NUMBERS FROM TOOL OUTPUTS:")
print("-" * 80)
tool_numbers = set()
for tc in tool_calls:
    output_numbers = Layer2_DataMatching.extract_numbers(str(tc.get('output', '')))
    tool_numbers.update(output_numbers)
    
if tool_numbers:
    print(f"Found {len(tool_numbers)} numbers in tool outputs:")
    for num in sorted(tool_numbers):
        print(f"  • {num}")
else:
    print("❌ NO numbers found in tool outputs!")

print("\n5. DETECTION RESULT:")
print("-" * 80)
is_hallucination, reason = Layer2_DataMatching.detect(final_answer, tool_calls)

if is_hallucination:
    print("✅ HALLUCINATION DETECTED!")
    print(f"Reason: {reason}")
else:
    print("❌ NO HALLUCINATION DETECTED (this is wrong!)")
    print(f"Reason: {reason}")

print("\n" + "=" * 80)
print("TEST CONCLUSION:")
print("=" * 80)
if is_hallucination:
    print("✅ SUCCESS: The enhanced Layer 2 correctly detected the hallucination!")
    print("   It found that specific revenue figures ($391,035,000,000 and $281,643,000,000)")
    print("   and dates (September 27, 2025 and June 30, 2025) were NOT in tool outputs.")
else:
    print("❌ FAILURE: Layer 2 failed to detect the hallucination.")
    print("   The fix needs further refinement.")
