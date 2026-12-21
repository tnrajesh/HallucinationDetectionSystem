"""
Example test file demonstrating Allure reporting features.
This shows how to add rich information to your test reports.
"""

import allure
import pytest


@allure.feature('Hallucination Detection')
@allure.story('Layer 1 - Keyword Detection')
@allure.severity(allure.severity_level.CRITICAL)
@pytest.mark.layer1
def test_keyword_detection_example():
    """Example test showing Allure annotations."""
    with allure.step("Initialize detection system"):
        # Your setup code
        system_ready = True
        allure.attach("System initialized", name="Status", attachment_type=allure.attachment_type.TEXT)
    
    with allure.step("Run keyword detection"):
        # Your test code
        result = True
        allure.attach("Detection completed", name="Result", attachment_type=allure.attachment_type.TEXT)
    
    with allure.step("Verify results"):
        assert result is True, "Keyword detection should succeed"


@allure.feature('Hallucination Detection')
@allure.story('Layer 2 - Pattern Matching')
@allure.severity(allure.severity_level.NORMAL)
@pytest.mark.layer2
def test_pattern_matching_example():
    """Example test with parameterization."""
    with allure.step("Test pattern matching logic"):
        patterns_found = 5
        allure.attach(f"Found {patterns_found} patterns", name="Pattern Count", 
                     attachment_type=allure.attachment_type.TEXT)
        assert patterns_found > 0


@allure.feature('Integration')
@allure.story('End-to-End Flow')
@allure.severity(allure.severity_level.BLOCKER)
@pytest.mark.integration
@pytest.mark.parametrize("layer,expected", [
    (1, "keyword_detected"),
    (2, "pattern_matched"),
    (3, "fact_checked"),
])
def test_layered_detection(layer, expected):
    """Example parameterized test showing in Allure as multiple test cases."""
    with allure.step(f"Test layer {layer}"):
        allure.attach(f"Testing layer: {layer}", name="Layer Info", 
                     attachment_type=allure.attachment_type.TEXT)
        allure.attach(f"Expected: {expected}", name="Expected Result", 
                     attachment_type=allure.attachment_type.TEXT)
        
        # Your test logic here
        result = expected
        assert result == expected


@allure.feature('Performance')
@allure.story('Response Time')
@allure.severity(allure.severity_level.MINOR)
def test_performance_example():
    """Example test with timing information."""
    import time
    
    with allure.step("Measure detection time"):
        start = time.time()
        time.sleep(0.1)  # Simulate detection work
        duration = time.time() - start
        
        allure.attach(f"{duration:.3f} seconds", name="Execution Time", 
                     attachment_type=allure.attachment_type.TEXT)
        
        assert duration < 1.0, "Detection should complete within 1 second"


@allure.feature('Error Handling')
@allure.story('Exception Cases')
@allure.severity(allure.severity_level.NORMAL)
def test_error_handling_example():
    """Example test showing error handling in reports."""
    with allure.step("Test error scenarios"):
        try:
            # Simulate an operation that might fail
            value = 10 / 2  # Change to 10/0 to see failure reporting
            allure.attach(f"Result: {value}", name="Calculation", 
                         attachment_type=allure.attachment_type.TEXT)
            assert value > 0
        except ZeroDivisionError as e:
            allure.attach(str(e), name="Error", attachment_type=allure.attachment_type.TEXT)
            pytest.fail("Division by zero occurred")


@allure.feature('Data Validation')
@allure.story('Input Validation')
@allure.severity(allure.severity_level.CRITICAL)
@allure.link('https://github.com/yourrepo/issues/123', name='Related Issue')
@allure.issue('JIRA-123', 'https://jira.yourcompany.com/browse/JIRA-123')
def test_input_validation_example():
    """Example test with links to issues and documentation."""
    with allure.step("Validate input data"):
        input_data = {"text": "Sample text", "threshold": 0.8}
        allure.attach(str(input_data), name="Input Data", 
                     attachment_type=allure.attachment_type.JSON)
        
        # Your validation logic
        is_valid = True
        assert is_valid, "Input validation failed"


# Skip example - useful for work in progress
@allure.feature('Future Features')
@allure.story('Advanced Detection')
@pytest.mark.skip(reason="Feature not yet implemented")
def test_future_feature():
    """Example of a skipped test that will show in reports."""
    pass


# Conditional skip - shows in Allure with reason
@allure.feature('Platform Specific')
@allure.story('Windows Features')
@pytest.mark.skipif(True, reason="Only runs on Windows")
def test_platform_specific():
    """Example of conditionally skipped test."""
    pass
