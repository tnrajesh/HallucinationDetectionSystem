# 📊 Allure Reports & Email Notifications

> Professional test reporting with automated stakeholder notifications for the Hallucination Detection System

---

## 🎯 What This Gives You

✅ **Beautiful Test Reports** - Interactive Allure reports with charts, trends, and detailed analysis  
📧 **Automatic Emails** - Stakeholders receive summary emails after each test run  
🌐 **GitHub Pages Hosting** - Reports published automatically at a permanent URL  
📈 **Historical Tracking** - Track trends over time (last 20 runs)  
⏰ **Scheduled Execution** - Runs daily at 9 AM UTC automatically  

---

## 🚀 Quick Setup (5 Minutes)

### 1. Add GitHub Secrets

**Settings → Secrets and variables → Actions → New repository secret**

```
EMAIL_USERNAME = your.email@gmail.com
EMAIL_PASSWORD = your-app-password  (not your regular password!)
EMAIL_TO = stakeholder1@company.com,stakeholder2@company.com
```

**Generate Gmail App Password:**
1. Google Account → Security → 2-Step Verification (enable)
2. Security → App Passwords → Select "Mail"
3. Copy the 16-character password

### 2. Enable GitHub Pages

**Settings → Pages**
- Source: Branch `gh-pages`, Folder `/ (root)`
- Click Save

### 3. Run First Test

**Actions → Hallucination Detection → Run workflow**

Wait 5-10 minutes, then:
- ✉️ Check your email (may be in spam first time)
- 🌐 Click link to view full Allure report

---

## 📧 What Stakeholders Receive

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

[View Full Report] (button)

Run Details:
• Branch: main
• Commit: abc123...
• Time: 2024-12-15 09:00 UTC

[View GitHub Actions Run] (link)
```

**See `EMAIL_TEMPLATE_PREVIEW.html` for full styled version**

---

## 📊 Allure Report Features

### Overview Dashboard
- Success rate percentage
- Trend graphs (last 20 runs)
- Test duration timeline
- Environment information

### Test Details
- Expandable test cases
- Step-by-step execution
- Attached logs and data
- Failure screenshots

### Analytics
- Flaky test detection
- Duration trends
- Failure patterns
- Retry statistics

---

## 💻 Local Development

```bash
# Install dependencies
pip install -r requirements-dev.txt

# Run tests with Allure
pytest test_*.py --alluredir=allure-results -v

# View report (requires Allure CLI)
allure serve allure-results
```

**Install Allure CLI:**
- Windows: `scoop install allure`
- Mac: `brew install allure`
- Linux: Download from [GitHub releases](https://github.com/allure-framework/allure2/releases)

---

## 📝 Writing Tests

### Basic Test with Allure

```python
import allure

@allure.feature('Hallucination Detection')
@allure.story('Layer 1 - Keyword Detection')
@allure.severity(allure.severity_level.CRITICAL)
def test_keyword_detection():
    with allure.step("Initialize system"):
        system = HallucinationDetector()
    
    with allure.step("Run detection"):
        result = system.detect(text)
        allure.attach(str(result), "Detection Result", 
                     allure.attachment_type.JSON)
    
    with allure.step("Verify results"):
        assert result.hallucination_detected == True
```

### Test Categories

```python
@pytest.mark.layer1       # Layer 1 tests
@pytest.mark.layer2       # Layer 2 tests
@pytest.mark.critical     # Critical path
@pytest.mark.integration  # Integration tests
```

**Run specific categories:**
```bash
pytest -m layer1 --alluredir=allure-results
pytest -m "critical or smoke" --alluredir=allure-results
```

---

## 🔧 Customization

### Add More Recipients

Update `EMAIL_TO` secret:
```
user1@company.com,user2@company.com,team@company.com
```

### Change Schedule

Edit `.github/workflows/hallucination-detection.yml`:
```yaml
schedule:
  - cron: '0 9 * * *'   # Daily 9 AM UTC
  # - cron: '0 */6 * * *'  # Every 6 hours
  # - cron: '0 0 * * 1'    # Every Monday
```

### Customize Email Design

Edit `html_body` section in workflow file:
- Modify CSS styles
- Change colors/branding
- Add company logo

---

## 🌐 Report URLs

After setup, reports are available at:
```
https://<your-username>.github.io/<repo-name>/<run-number>/
```

Example:
```
https://johndoe.github.io/HallucinationDetectionSystem/42/
```

---

## 🆘 Troubleshooting

| Issue | Solution |
|-------|----------|
| Email not received | Check spam folder, verify App Password used |
| Report not loading | Wait 2-3 minutes, verify GitHub Pages enabled |
| Tests not running | Check GitHub Actions logs, verify secrets set |
| No trend graphs | History appears after 2+ runs |

**For more help, see `ALLURE_EMAIL_SETUP.md`**

---

## 📚 Documentation

- **`QUICK_START_ALLURE.md`** - 5-minute setup guide
- **`ALLURE_EMAIL_SETUP.md`** - Complete setup instructions
- **`SETUP_CHECKLIST.md`** - Interactive setup checklist
- **`IMPLEMENTATION_COMPLETE.md`** - Full implementation details
- **`test_allure_example.py`** - Example tests with Allure features

---

## ✅ Benefits

### For Developers
- 🐛 Easy debugging with detailed test steps
- 📊 Identify flaky tests quickly
- ⏱️ Track test duration changes
- 📝 Document test behavior

### For QA
- 📈 Monitor quality trends
- 🎯 Prioritize test improvements
- 📊 Generate quality reports
- 🔍 Investigate failures efficiently

### For Stakeholders
- 📧 Stay informed automatically
- 📊 View comprehensive reports
- 📈 Track quality over time
- ✅ Confidence in system quality

---

## 🎉 You're Ready!

**Setup Status:**
- [x] ✅ Code implemented
- [x] ✅ Documentation created
- [ ] ⏳ Configure GitHub Secrets
- [ ] ⏳ Enable GitHub Pages
- [ ] ⏳ Run first workflow

**Next Step:** Follow `QUICK_START_ALLURE.md` to complete setup!

---

## 📞 Support

- 📖 Read the documentation in this repository
- 🌐 [Allure Documentation](https://docs.qameta.io/allure/)
- 🐛 Create GitHub issue for problems
- 💬 Check GitHub Actions logs for errors

---

**Made with ❤️ for quality-focused teams**

🚀 Happy Testing!
