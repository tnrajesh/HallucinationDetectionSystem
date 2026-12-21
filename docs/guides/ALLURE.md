# 📊 Allure Reports & Email Notifications

Professional test reporting with automated stakeholder notifications for the Hallucination Detection System.

## 🎯 Features

- **Beautiful Test Reports** - Interactive Allure reports with charts, trends, and detailed analysis
- **Automatic Emails** - Stakeholders receive summary emails after each test run
- **GitHub Pages Hosting** - Reports published automatically at a permanent URL
- **Historical Tracking** - Track trends over time (last 20 runs)
- **Scheduled Execution** - Runs daily at 9 AM UTC automatically

## 🚀 Quick Setup

### 1. Add GitHub Secrets

**Settings → Secrets and variables → Actions → New repository secret**

**Required for hallucination detection:**
```
LANGFUSE_PUBLIC_KEY = pk-lf-your-public-key
LANGFUSE_SECRET_KEY = sk-lf-your-secret-key
LANGFUSE_HOST = https://cloud.langfuse.com  (or just cloud.langfuse.com)
OPENAI_API_KEY = sk-your-openai-key  (optional, for LLM judge)
```

**Required for email notifications:**
```
EMAIL_USERNAME = your.email@gmail.com
EMAIL_PASSWORD = your-app-password  (NOT your regular password!)
EMAIL_TO = stakeholder1@company.com,stakeholder2@company.com
```

**Generate Gmail App Password:**
1. Google Account → Security → 2-Step Verification (enable if not already)
2. Security → App Passwords → Select "Mail"
3. Copy the 16-character password
4. Use this as `EMAIL_PASSWORD` secret

### 2. Enable GitHub Pages

**Settings → Pages**
- Source: Deploy from a branch
- Branch: `gh-pages`, Folder: `/ (root)`
- Click Save

### 3. Run First Test

**Actions → Hallucination Detection → Run workflow**

Wait 5-10 minutes, then:
- ✉️ Check your email (may be in spam folder first time)
- 🌐 Click link in email to view full Allure report

### 4. Report URL

After setup, reports are available at:
```
https://<your-username>.github.io/<repo-name>/<run-number>/
```

Example: `https://johndoe.github.io/HallucinationDetectionSystem/42/`

## 📧 Email Notification Example

```
Subject: ✅ Hallucination Detection Report - Run #42

┌────────────────────────────────┐
│   Test Results Summary         │
├────────────────────────────────┤
│ Total:   15 tests              │
│ Passed:  15 ✅                 │
│ Failed:   0                    │
│ Broken:   0                    │
└────────────────────────────────┘

[View Full Allure Report] (button)

Run Details:
• Repository: owner/HallucinationDetectionSystem
• Branch: main
• Commit: abc123...
• Time: 2024-12-15 09:00 UTC

[View GitHub Actions Run] (link)
```

The email is fully HTML-styled with:
- Color-coded status (green for pass, red for failure)
- Clickable buttons to view full reports
- Complete run metadata
- Professional formatting

## 📊 Allure Report Features

### Overview Dashboard
- Success rate percentage
- Trend graphs (last 20 runs)
- Test duration timeline
- Environment information

### Test Details
- Expandable test cases with step-by-step execution
- Attached logs and data
- Failure screenshots and traces
- Detailed error messages

### Analytics
- Flaky test detection
- Duration trends over time
- Failure patterns analysis
- Retry statistics

## 💻 Local Development

### Install Dependencies

```bash
pip install -r requirements-dev.txt
```

This includes:
- `pytest` - Testing framework
- `allure-pytest` - Allure integration
- `pytest-cov` - Code coverage
- All production dependencies

### Run Tests Locally

```bash
# Run tests with Allure
pytest test_*.py --alluredir=allure-results -v

# Run specific test file
pytest test_layer2_fix.py --alluredir=allure-results -v

# Run with markers
pytest -m layer2 --alluredir=allure-results -v
```

### View Reports Locally

**Option 1: Allure CLI (recommended)**

Install Allure CLI:
- Windows: `scoop install allure`
- Mac: `brew install allure`
- Linux: Download from [GitHub releases](https://github.com/allure-framework/allure2/releases)

View report:
```bash
allure serve allure-results
```

This opens an interactive report in your browser.

**Option 2: Generate static HTML**

```bash
allure generate allure-results -o allure-report --clean
# Open allure-report/index.html in browser
```

## 📝 Writing Tests with Allure

### Basic Test Structure

```python
import allure
import pytest

@allure.feature('Hallucination Detection')
@allure.story('Layer 2 - Data Matching')
@allure.severity(allure.severity_level.CRITICAL)
def test_data_matching():
    with allure.step("Initialize detector"):
        detector = HallucinationDetector()
    
    with allure.step("Run detection on test data"):
        result = detector.detect(test_input)
        allure.attach(str(result), "Detection Result", 
                     allure.attachment_type.JSON)
    
    with allure.step("Verify results"):
        assert result.hallucination_detected == True
```

### Allure Decorators

```python
# Organize tests by feature
@allure.feature('Layer 1 Detection')

# Organize by user story
@allure.story('Tool-Based Detection')

# Set severity level
@allure.severity(allure.severity_level.CRITICAL)  # BLOCKER, CRITICAL, NORMAL, MINOR, TRIVIAL

# Add description
@allure.description("This test verifies...")

# Add links
@allure.link('https://github.com/user/repo/issues/123', name='Related Issue')
```

### Test Steps

```python
with allure.step("Step description"):
    # Test code
    result = function_call()
    
    # Attach data to report
    allure.attach(str(result), "Result Data", allure.attachment_type.JSON)
    allure.attach(image_bytes, "Screenshot", allure.attachment_type.PNG)
```

### Pytest Markers

```python
@pytest.mark.layer1       # Layer 1 tests
@pytest.mark.layer2       # Layer 2 tests
@pytest.mark.critical     # Critical path
@pytest.mark.integration  # Integration tests
@pytest.mark.smoke        # Smoke tests
```

Run specific categories:
```bash
pytest -m layer1 --alluredir=allure-results
pytest -m "critical or smoke" --alluredir=allure-results
pytest -m "not integration" --alluredir=allure-results
```

## 🔧 Customization

### Add More Email Recipients

Update `EMAIL_TO` secret:
```
user1@company.com,user2@company.com,team@company.com
```

No spaces between addresses.

### Change Schedule

Edit `.github/workflows/hallucination-detection.yml`:
```yaml
schedule:
  - cron: '0 9 * * *'      # Daily 9 AM UTC (default)
  # - cron: '0 */6 * * *'  # Every 6 hours
  # - cron: '0 0 * * 1'    # Every Monday midnight
  # - cron: '0 17 * * 1-5' # Weekdays at 5 PM UTC
```

Cron format: `minute hour day month weekday`

### Customize Email Template

Edit the `html_body` section in the workflow file:
- Modify CSS styles in the `<style>` section
- Change colors to match your branding
- Add company logo: `<img src="https://your-domain.com/logo.png">`
- Customize text and layout

### Change Report History Retention

Edit workflow file:
```yaml
- name: Generate Allure Report
  uses: simple-elf/allure-report-action@master
  with:
    allure_results: allure-results
    allure_history: allure-history
    keep_reports: 20  # Change this number
```

## 🆘 Troubleshooting

### Email Issues

| Issue | Solution |
|-------|----------|
| Email not received | Check spam folder first |
| Authentication failed | Use Gmail App Password, not regular password |
| Wrong recipients | Verify `EMAIL_TO` secret has correct addresses |
| Email blocked | Enable "Less secure app access" in Gmail (if needed) |

### Report Issues

| Issue | Solution |
|-------|----------|
| Report not loading | Wait 2-3 minutes for GitHub Pages to deploy |
| 404 error | Verify GitHub Pages is enabled in repository settings |
| No trend graphs | History appears after 2+ runs |
| Old reports missing | Check `keep_reports` setting in workflow |

### Test Issues

| Issue | Solution |
|-------|----------|
| Tests not running | Check GitHub Actions logs for errors |
| Secrets not working | Verify secrets are set in repository settings |
| Allure not generating | Check `allure-results` directory exists |
| Import errors | Run `pip install -r requirements-dev.txt` |

### GitHub Actions Issues

| Issue | Solution |
|-------|----------|
| Workflow not triggering | Check cron syntax, verify branch name |
| Permission denied | Enable write permissions in workflow file |
| Pages deployment failed | Check repository settings → Pages |
| Artifact upload failed | Verify `allure-history` directory exists |

## 📚 Examples

### Example Test File

See `test_allure_example.py` for a complete example with:
- Multiple test cases
- Allure decorators
- Step definitions
- Attachments
- Markers

### Example Workflow Run

1. **Trigger**: Scheduled cron job or manual trigger
2. **Setup**: Install Python and dependencies
3. **Test**: Run pytest with Allure
4. **Monitor**: Run hallucination monitor script
5. **Report**: Generate Allure report
6. **Deploy**: Publish to GitHub Pages
7. **Notify**: Send email to stakeholders

## ✅ Setup Checklist

- [ ] Add `LANGFUSE_PUBLIC_KEY`, `LANGFUSE_SECRET_KEY`, `LANGFUSE_HOST` secrets
- [ ] Add `OPENAI_API_KEY` secret (optional)
- [ ] Add `EMAIL_USERNAME`, `EMAIL_PASSWORD`, `EMAIL_TO` secrets
- [ ] Enable GitHub Pages (source: gh-pages branch)
- [ ] Run workflow manually to test
- [ ] Check email (including spam folder)
- [ ] Verify report URL works
- [ ] Confirm scheduled runs work

## 🎉 Benefits

### For Developers
- 🐛 Easy debugging with detailed test steps
- 📊 Identify flaky tests quickly
- ⏱️ Track test duration changes
- 📝 Document test behavior automatically

### For QA
- 📈 Monitor quality trends over time
- 🎯 Prioritize test improvements
- 📊 Generate comprehensive quality reports
- 🔍 Investigate failures efficiently

### For Stakeholders
- 📧 Stay informed automatically
- 📊 View comprehensive reports
- 📈 Track quality metrics over time
- ✅ Confidence in system quality

## 📞 Resources

- [Allure Documentation](https://docs.qameta.io/allure/)
- [Pytest Documentation](https://docs.pytest.org/)
- [GitHub Actions Documentation](https://docs.github.com/en/actions)
- [Gmail App Passwords Help](https://support.google.com/accounts/answer/185833)

---

**Made with ❤️ for quality-focused teams**

🚀 Happy Testing!
