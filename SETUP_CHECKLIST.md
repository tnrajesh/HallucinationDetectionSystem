# Allure Reports & Email Setup Checklist

Use this checklist to set up Allure reports with email notifications for your Hallucination Detection System.

## ✅ Pre-Setup Checklist

- [ ] Repository is on GitHub
- [ ] You have admin access to the repository
- [ ] You have a Gmail account (or other SMTP email)
- [ ] Python 3.11+ installed locally (for testing)

## 📧 Email Configuration

### Gmail Setup (Recommended)

- [ ] **Step 1:** Go to [Google Account Security](https://myaccount.google.com/security)
- [ ] **Step 2:** Enable 2-Step Verification
  - Security → 2-Step Verification → Get Started
  - Follow the prompts to set up
- [ ] **Step 3:** Generate App Password
  - Security → App Passwords → Select app: "Mail"
  - Copy the 16-character password (e.g., `abcd efgh ijkl mnop`)
- [ ] **Step 4:** Note down:
  - Your email: `____________________@gmail.com`
  - App password: `____________________________________`

### Alternative Email Providers

#### Microsoft 365/Outlook
- [ ] Email address: `____________________@outlook.com`
- [ ] App password generated
- [ ] Server: `smtp.office365.com`, Port: `587`

#### Yahoo Mail
- [ ] Email address: `____________________@yahoo.com`
- [ ] App password generated
- [ ] Server: `smtp.mail.yahoo.com`, Port: `587`

#### Custom SMTP
- [ ] Server address: `____________________`
- [ ] Server port: `____________________`
- [ ] Username: `____________________`
- [ ] Password: `____________________`

## 🔐 GitHub Secrets Setup

- [ ] **Step 1:** Go to your GitHub repository
- [ ] **Step 2:** Navigate to Settings → Secrets and variables → Actions
- [ ] **Step 3:** Click "New repository secret"
- [ ] **Step 4:** Add the following secrets:

### Required Secrets

| Secret Name | Value | Status |
|------------|-------|--------|
| `EMAIL_USERNAME` | Your email address | ⬜ |
| `EMAIL_PASSWORD` | App password (16 characters) | ⬜ |
| `EMAIL_TO` | Recipient emails (comma-separated) | ⬜ |
| `LANGFUSE_PUBLIC_KEY` | Your Langfuse public key | ⬜ |
| `LANGFUSE_SECRET_KEY` | Your Langfuse secret key | ⬜ |
| `LANGFUSE_HOST` | Your Langfuse host URL | ⬜ |
| `OPENAI_API_KEY` | Your OpenAI API key | ⬜ |

**Example EMAIL_TO:**
```
john.doe@company.com,jane.smith@company.com,team@company.com
```

## 📄 GitHub Pages Setup

- [ ] **Step 1:** Go to Settings → Pages
- [ ] **Step 2:** Under "Source", select:
  - Branch: `gh-pages` (will be created after first run)
  - Folder: `/ (root)`
- [ ] **Step 3:** Click "Save"
- [ ] **Step 4:** Note: "Your site will be published at..."
  - URL: `https://______________________.github.io/__________________/`

## 📦 Local Installation (Optional but Recommended)

- [ ] **Step 1:** Clone the repository
  ```bash
  git clone https://github.com/yourusername/HallucinationDetectionSystem.git
  cd HallucinationDetectionSystem
  ```

- [ ] **Step 2:** Install dependencies
  ```bash
  pip install -r requirements-dev.txt
  ```

- [ ] **Step 3:** Verify installation
  ```bash
  pytest --version
  python -c "import allure_pytest; print('Allure plugin installed')"
  ```

## 🧪 Test Local Execution

- [ ] **Step 1:** Run tests locally
  ```bash
  pytest test_*.py --alluredir=allure-results -v
  ```

- [ ] **Step 2:** Verify allure-results folder created
  ```bash
  dir allure-results  # Windows
  ls allure-results   # Mac/Linux
  ```

- [ ] **Step 3:** (Optional) Install Allure CLI and view report
  
  **Windows (Scoop):**
  ```powershell
  scoop install allure
  allure serve allure-results
  ```
  
  **Mac (Homebrew):**
  ```bash
  brew install allure
  allure serve allure-results
  ```

## 🚀 First Workflow Run

- [ ] **Step 1:** Go to GitHub Actions tab
- [ ] **Step 2:** Select "Hallucination Detection" workflow
- [ ] **Step 3:** Click "Run workflow"
- [ ] **Step 4:** Select branch (usually `main`)
- [ ] **Step 5:** Click green "Run workflow" button
- [ ] **Step 6:** Wait for workflow to complete (~5-10 minutes)
  - Watch the progress in real-time
  - Check each step completes successfully

## ✉️ Verify Email Delivery

- [ ] **Step 1:** Check inbox of recipient emails
- [ ] **Step 2:** If not in inbox, check spam/junk folder
- [ ] **Step 3:** Mark as "Not Spam" if in spam folder
- [ ] **Step 4:** Verify email contains:
  - [ ] Test statistics (passed/failed/broken)
  - [ ] Status emoji (✅ or ❌)
  - [ ] Link to Allure report
  - [ ] GitHub Actions run link
  - [ ] Run metadata

## 📊 Verify Report Publishing

- [ ] **Step 1:** Wait 2-3 minutes after workflow completes
- [ ] **Step 2:** Check if `gh-pages` branch was created
  - Go to Code → Branches
  - Look for `gh-pages` branch
- [ ] **Step 3:** Visit report URL from email
  - Should open interactive Allure report
  - Check all tabs load (Overview, Suites, Graphs, etc.)
- [ ] **Step 4:** Verify report content:
  - [ ] Test results visible
  - [ ] Can expand test details
  - [ ] Steps are shown
  - [ ] Attachments (if any) are accessible

## 🔄 Verify Scheduled Runs

- [ ] **Step 1:** Go to Actions → Hallucination Detection
- [ ] **Step 2:** Verify scheduled runs show up:
  - Runs at 9 AM UTC daily
  - Check after 24 hours for first scheduled run
- [ ] **Step 3:** Confirm emails sent for scheduled runs

## 📈 Verify Report History (After 2+ Runs)

After running the workflow at least twice:

- [ ] **Step 1:** Open latest Allure report
- [ ] **Step 2:** Click "Trend" or "History" tab
- [ ] **Step 3:** Verify historical data appears:
  - [ ] Previous run data visible
  - [ ] Trend graphs showing
  - [ ] Comparison with previous run

## 🎨 Customization (Optional)

- [ ] **Email Recipients:**
  - [ ] Updated EMAIL_TO secret with all stakeholders
  
- [ ] **Email Styling:**
  - [ ] Reviewed HTML template in workflow file
  - [ ] Customized colors/branding (if needed)
  
- [ ] **Schedule:**
  - [ ] Reviewed cron schedule (default: daily 9 AM UTC)
  - [ ] Changed if needed
  
- [ ] **Test Categories:**
  - [ ] Added markers to existing tests
  - [ ] Can filter tests by category

## 📚 Documentation Review

- [ ] Read `QUICK_START_ALLURE.md`
- [ ] Read `ALLURE_EMAIL_SETUP.md`
- [ ] Read `ALLURE_EMAIL_SUMMARY.md`
- [ ] Reviewed `.github/workflows/README.md`
- [ ] Reviewed `test_allure_example.py`

## 👥 Team Communication

- [ ] **Informed stakeholders** about:
  - [ ] New email reports they'll receive
  - [ ] How to access full Allure reports
  - [ ] Report URL format
  - [ ] Schedule (daily at 9 AM UTC)

- [ ] **Shared documentation** with team:
  - [ ] Repository URL
  - [ ] Report URL format
  - [ ] How to run tests locally

## 🐛 Troubleshooting (If Issues Occur)

### Email Issues
- [ ] Checked spam folder
- [ ] Verified EMAIL_USERNAME is correct
- [ ] Verified EMAIL_PASSWORD is App Password (not regular password)
- [ ] Checked GitHub Actions logs for SMTP errors
- [ ] Tried sending test email manually

### Report Issues
- [ ] Waited 2-3 minutes after workflow completion
- [ ] Cleared browser cache
- [ ] Checked GitHub Pages is enabled
- [ ] Verified gh-pages branch exists
- [ ] Checked workflow logs for deployment errors

### Test Issues
- [ ] Ran tests locally to verify they work
- [ ] Checked all required secrets are set
- [ ] Reviewed test execution logs
- [ ] Verified dependencies are installed

## ✅ Success Criteria

Your setup is complete when:

- [x] ✅ Workflow runs successfully (green checkmark)
- [x] ✅ Email received by all stakeholders
- [x] ✅ Allure report accessible via GitHub Pages
- [x] ✅ Report shows test results correctly
- [x] ✅ No errors in GitHub Actions logs
- [x] ✅ Scheduled runs work automatically

## 📝 Notes & Issues

Use this space to track any issues or customizations:

```
Date: ________________
Issue/Note: ______________________________________________
Resolution: ______________________________________________

Date: ________________
Issue/Note: ______________________________________________
Resolution: ______________________________________________

Date: ________________
Issue/Note: ______________________________________________
Resolution: ______________________________________________
```

## 🎉 Completion

- [ ] **All checks completed above**
- [ ] **System running smoothly**
- [ ] **Team informed and trained**
- [ ] **Documentation accessible**

**Setup completed by:** ____________________

**Date:** ____________________

**Next review date:** ____________________

---

## 🆘 Need Help?

**Documentation:**
- Quick Start: `QUICK_START_ALLURE.md`
- Full Setup: `ALLURE_EMAIL_SETUP.md`
- Workflow Details: `.github/workflows/README.md`

**External Resources:**
- Allure Documentation: https://docs.qameta.io/allure/
- GitHub Actions: https://docs.github.com/en/actions
- Gmail App Passwords: https://support.google.com/accounts/answer/185833

**Support:**
- Create GitHub issue in this repository
- Review GitHub Actions logs
- Check workflow README

---

**Congratulations! Your Hallucination Detection System now has professional reporting! 🚀**
