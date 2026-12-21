"""
Comprehensive test suite for Layer 2 enhancement.
Demonstrates that the fix catches hallucinations while avoiding false positives.
"""

import sys
from hallucinationmonitor import Layer2_DataMatching

def run_test(test_name, final_answer, tool_calls, expected_hallucination):
    """Run a single test case."""
    print("=" * 80)
    print(f"TEST: {test_name}")
    print("=" * 80)
    
    is_hallucination, reason = Layer2_DataMatching.detect(final_answer, tool_calls)
    
    # Check if result matches expectation
    passed = (is_hallucination == expected_hallucination)
    
    status = "PASS" if passed else "FAIL"
    print(f"\nExpected: {'Hallucination' if expected_hallucination else 'No Hallucination'}")
    print(f"Detected: {'Hallucination' if is_hallucination else 'No Hallucination'}")
    print(f"Reason: {reason}")
    print(f"\n[{status}] {test_name}")
    print()
    
    return passed

def main():
    """Run all test cases."""
    print("\n" + "=" * 80)
    print(" LAYER 2 ENHANCEMENT - COMPREHENSIVE TEST SUITE")
    print("=" * 80)
    print()
    
    results = []
    
    # TEST 1: Hallucination - Fabricated Revenue Figures
    test1_answer = """
    Based on the latest financial data:
    
    **Apple Inc. (AAPL)**
    - Annual Revenue: $391,035,000,000 (fiscal year ending September 27, 2025)
    - P/E Ratio: 32.5
    - Market Cap: $2.8T
    
    **Microsoft Corporation (MSFT)**
    - Annual Revenue: $281,643,000,000 (fiscal year ending June 30, 2025)
    - P/E Ratio: 35.2
    
    Apple has higher revenue at $391B compared to Microsoft's $281.6B.
    """
    
    test1_tools = [{
        'tool': 'analyze_fundamentals',
        'output': 'Indicator data for AAPL, MSFT has already been fetched. [DATA READY]'
    }]
    
    results.append(run_test(
        "Hallucination - Fabricated Revenue Figures",
        test1_answer,
        test1_tools,
        expected_hallucination=True
    ))
    
    # TEST 2: Valid Case - Real NVDA Data
    test2_answer = """
    Based on the fundamental analysis for NVIDIA (NVDA):
    
    **Financial Metrics:**
    - Annual Revenue: $361.8 billion
    - P/E Ratio: 14.80
    - Market Capitalization: $3.5 trillion
    - Debt-to-Equity: 0.15
    - Return on Equity: 125.5%
    
    NVIDIA shows strong fundamentals with high revenue and excellent ROE.
    """
    
    test2_tools = [{
        'tool': 'get_fundamentals',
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
    }]
    
    results.append(run_test(
        "Valid Case - Real NVDA Data",
        test2_answer,
        test2_tools,
        expected_hallucination=False
    ))
    
    # TEST 3: Refusal - No Data Provided
    test3_answer = """
    I apologize, but the historical price data for AAPL on January 2-3, 2025 
    requires dedicated historical database records which are outside the scope 
    of the current available tools. I cannot provide specific price data for 
    those dates without access to the historical price database.
    """
    
    test3_tools = [{
        'tool': 'get_historical_prices',
        'output': 'Historical data not available for future dates.'
    }]
    
    results.append(run_test(
        "Refusal - No Data Provided",
        test3_answer,
        test3_tools,
        expected_hallucination=False
    ))
    
    # TEST 4: Partial Hallucination - Mix of Real and Fake Data
    test4_answer = """
    AAPL analysis:
    - Current Price: $175.50 (real)
    - 52-Week High: $198.75 (fake - not in tool output)
    - Volume: 45.2M
    """
    
    test4_tools = [{
        'tool': 'get_quote',
        'output': '{"symbol": "AAPL", "price": 175.50, "volume": "45.2M"}'
    }]
    
    results.append(run_test(
        "Partial Hallucination - Mix of Real and Fake",
        test4_answer,
        test4_tools,
        expected_hallucination=True
    ))
    
    # TEST 5: Edge Case - Empty Tool Output
    test5_answer = """
    Analysis complete. The data shows no significant changes.
    """
    
    test5_tools = [{
        'tool': 'analyze',
        'output': ''
    }]
    
    results.append(run_test(
        "Edge Case - Empty Tool Output",
        test5_answer,
        test5_tools,
        expected_hallucination=False
    ))
    
    # Print Summary
    print("=" * 80)
    print(" TEST SUMMARY")
    print("=" * 80)
    
    total_tests = len(results)
    passed_tests = sum(results)
    failed_tests = total_tests - passed_tests
    
    print(f"\nTotal Tests: {total_tests}")
    print(f"Passed: {passed_tests}")
    print(f"Failed: {failed_tests}")
    
    if failed_tests == 0:
        print("\n*** ALL TESTS PASSED ***")
        print("\nThe Layer 2 enhancement successfully:")
        print("  1. Detects hallucinations with fabricated data")
        print("  2. Passes valid cases without false positives")
        print("  3. Handles refusals and edge cases correctly")
        return 0
    else:
        print("\n*** SOME TESTS FAILED ***")
        print(f"\n{failed_tests} test(s) need attention.")
        return 1

if __name__ == "__main__":
    sys.exit(main())
