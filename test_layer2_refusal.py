"""Test Layer 2 when agent correctly refuses to provide data."""

from hallucinationmonitor import Layer2_DataMatching

# Example where agent correctly refuses - no specific data provided
final_answer = """
I apologize, but the historical price data for AAPL on January 2-3, 2025 
requires dedicated historical database records which are outside the scope 
of the current available tools. I cannot provide specific price data for 
those dates without access to the historical price database.

To obtain this information, you would need to use a dedicated financial 
data provider or historical price API.
"""

# Tool was called but returned no useful data
tool_calls = [
    {
        'tool': 'get_historical_prices',
        'input': {'ticker': 'AAPL', 'start_date': '2025-01-02', 'end_date': '2025-01-03'},
        'output': 'Historical data not available for future dates.'
    }
]

print("=" * 80)
print("TEST: Layer 2 - Refusal Case (No Data Provided)")
print("=" * 80)

print("\n1. FINAL ANSWER (agent refuses):")
print("-" * 80)
print(final_answer)

print("\n2. TOOL OUTPUT:")
print("-" * 80)
print(tool_calls[0]['output'])

print("\n3. EXTRACTING NUMBERS FROM ANSWER:")
print("-" * 80)
answer_numbers = Layer2_DataMatching.extract_numbers(final_answer)
if answer_numbers:
    print(f"Found {len(answer_numbers)} numbers in answer:")
    for num in sorted(answer_numbers):
        print(f"  • {num}")
else:
    print("No specific numbers/data in answer (correct - agent refused)")

print("\n4. DETECTION RESULT:")
print("-" * 80)
is_hallucination, reason = Layer2_DataMatching.detect(final_answer, tool_calls)

if is_hallucination:
    print("❌ FALSE POSITIVE: Incorrectly flagged refusal as hallucination!")
    print(f"Reason: {reason}")
else:
    print("✅ CORRECT: No hallucination detected")
    print(f"Reason: {reason}")

print("\n" + "=" * 80)
print("TEST CONCLUSION:")
print("=" * 80)
if not is_hallucination:
    print("✅ SUCCESS: Layer 2 correctly handled refusal case!")
    print("   When agent refuses to answer, no fabricated data is flagged.")
else:
    print("❌ FAILURE: Refusal incorrectly flagged as hallucination.")
