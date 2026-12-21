# Quick Start: Allure Reports & Email Notifications

## 🚀 Quick Setup (5 minutes)

### 1. Add GitHub Secrets

Go to **Settings** → **Secrets and variables** → **Actions** → **New repository secret**

Add these three secrets:
```
EMAIL_USERNAME = your.email@gmail.com
EMAIL_PASSWORD = your-app-password-here
EMAIL_TO = stakeholder1@company.com,stakeholder2@company.com
```

### 2. Enable GitHub Pages

Go to **Settings** → **Pages** → Select branch `gh-pages` → Save

### 3. Trigger Workflow

Go to **Actions** → **Hallucination Detection** → **Run workflow**

### 4. Check Your Email! 📧

Stakeholders will receive a beautiful HTML email with:
- ✅/❌ Test status
- Test statistics (passed/failed/broken)
- Link to full Allure report
- Run details and links

## 📊 What You Get

### Interactive Allure Reports
- **Overview**: Success rate, timeline, test categories
- **Suites**: Tests organized by feature/story
- **Graphs**: Trends over time, duration, retries
- **Timeline**: Visual execution timeline
- **Behaviors**: BDD-style feature breakdown
- **Categories**: Failure classification
- **History**: Compare with previous runs

### Email Notifications
- **Automatic**: Sent after every test run
- **Styled HTML**: Professional, branded format
- **Summary Stats**: Quick overview without opening links
- **Deep Links**: Direct access to full report and logs
- **Mobile Friendly**: Readable on all devices

## 📝 Writing Tests with Allure

### Basic Structure

```python
import allure

@allure.feature('Your Feature Name')
@allure.story('Specific Story')
@allure.severity(allure.severity_level.CRITICAL)
def test_something():
    with allure.step("Step 1: Setup"):
        # Your code
        pass
    
    with allure.step("Step 2: Execute"):
        # Your code
        result = True
    
    with allure.step("Step 3: Verify"):
        assert result
```

### Add Context to Reports

```python
# Attach text
allure.attach("Some data", name="Debug Info", 
              attachment_type=allure.attachment_type.TEXT)

# Attach JSON
import json
allure.attach(json.dumps(data), name="Request", 
              attachment_type=allure.attachment_type.JSON)

# Attach logs
allure.attach.file("./app.log", name="Application Log", 
                   attachment_type=allure.attachment_type.TEXT)
```

### Categorize Tests

```python
# Severity levels
@allure.severity(allure.severity_level.BLOCKER)   # Critical path
@allure.severity(allure.severity_level.CRITICAL)  # Important
@allure.severity(allure.severity_level.NORMAL)    # Standard
@allure.severity(allure.severity_level.MINOR)     # Nice to have
@allure.severity(allure.severity_level.TRIVIAL)   # Cosmetic

# Link to issues
@allure.issue('JIRA-123', 'https://jira.com/JIRA-123')
@allure.link('https://docs.com/feature', name='Documentation')

# Test case ID
@allure.testcase('TC-001', 'https://testcases.com/TC-001')
```

## 🎯 Useful Commands

### Run Tests Locally with Allure

```bash
# Install dependencies
pip install -r requirements-dev.txt

# Run tests and generate results
pytest --alluredir=allure-results

# View report (requires Allure CLI)
allure serve allure-results
```

### Run Specific Test Categories

```bash
# Run only Layer 1 tests
pytest -m layer1 --alluredir=allure-results

# Run critical tests only
pytest -m critical --alluredir=allure-results

# Run integration tests
pytest -m integration --alluredir=allure-results
```

### Generate Static Report

```bash
# Generate report to specific folder
allure generate allure-results -o allure-report --clean

# Open in browser
# Windows
start allure-report/index.html

# Mac
open allure-report/index.html

# Linux
xdg-open allure-report/index.html
```

## 📧 Email Customization

### Change Recipients

Update the `EMAIL_TO` secret with comma-separated emails:
```
user1@company.com,user2@company.com,team@company.com
```

### Add CC/BCC

Edit `.github/workflows/hallucination-detection.yml`:
```yaml
cc: manager@company.com
bcc: archive@company.com
```

### Custom Subject Line

Edit the `subject:` field in the workflow:
```yaml
subject: "[Hallucination Detection] ${{ steps.test_summary.outputs.status_text }} - ${{ github.run_number }}"
```

## 🔗 Report URLs

After setup, reports will be at:
```
https://<username>.github.io/<repo-name>/<run-number>/
```

Example:
```
https://johndoe.github.io/HallucinationDetectionSystem/42/
```

The latest report number is in the email subject line.

## 🛠️ Troubleshooting

### Emails Not Arriving?

1. Check spam folder
2. Verify secrets are set correctly
3. For Gmail: Use App Password (not regular password)
4. Check GitHub Actions logs for SMTP errors

### Report Not Loading?

1. Wait 2-3 minutes after workflow completes
2. Check GitHub Pages is enabled
3. Verify `gh-pages` branch exists
4. Check workflow logs for deployment errors

### Tests Not Running?

1. Ensure test files match `test_*.py` pattern
2. Check workflow logs for Python errors
3. Verify all secrets (Langfuse, OpenAI) are set
4. Run tests locally first to verify they work

## 📚 Additional Resources

- **Allure Documentation**: https://docs.qameta.io/allure/
- **Allure Python**: https://docs.qameta.io/allure-pytest/
- **Example Test File**: See `test_allure_example.py` in this repo
- **Full Setup Guide**: See `ALLURE_EMAIL_SETUP.md`

## 💡 Pro Tips

1. **Use Steps**: Break tests into steps for better debugging
2. **Add Attachments**: Include logs, screenshots, or JSON data
3. **Categorize Tests**: Use markers for filtering and reporting
4. **Link Issues**: Connect tests to Jira/GitHub issues
5. **Set Severity**: Helps prioritize test failures
6. **Add Descriptions**: Use docstrings for test documentation
7. **Parametrize**: Use `@pytest.mark.parametrize` for data-driven tests

## 🎉 You're Ready!

Your Hallucination Detection System now has:
- ✅ Professional test reports
- ✅ Automatic stakeholder notifications
- ✅ Historical trend tracking
- ✅ GitHub Pages hosting
- ✅ Daily automated runs

Happy testing! 🚀
