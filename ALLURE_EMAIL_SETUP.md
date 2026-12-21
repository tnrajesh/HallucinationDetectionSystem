# Allure Reports & Email Notifications Setup

This document explains how to set up Allure reports with email notifications for the Hallucination Detection System.

## Features

✅ **Allure Reports**: Beautiful, interactive HTML reports with test history
✅ **GitHub Pages Hosting**: Reports automatically published and accessible via URL
✅ **Email Notifications**: Stakeholders receive summary emails with embedded stats
✅ **Report History**: Track test trends over time (keeps last 20 reports)
✅ **Automatic Execution**: Runs daily at 9 AM UTC or manually triggered

## Setup Steps

### 1. Enable GitHub Pages

1. Go to your repository on GitHub
2. Navigate to **Settings** → **Pages**
3. Under **Source**, select:
   - Branch: `gh-pages`
   - Folder: `/ (root)`
4. Click **Save**

After the first workflow run, your reports will be available at:
```
https://<your-username>.github.io/<repository-name>/<run-number>/
```

### 2. Configure Email Secrets

Add these secrets in your GitHub repository settings (**Settings** → **Secrets and variables** → **Actions**):

#### For Gmail:

1. **EMAIL_USERNAME**: Your Gmail address (e.g., `yourname@gmail.com`)
2. **EMAIL_PASSWORD**: 
   - **Don't use your regular password!**
   - Generate an App Password:
     1. Go to Google Account → Security
     2. Enable 2-Step Verification
     3. Go to App Passwords
     4. Generate password for "Mail"
     5. Use this 16-character password
3. **EMAIL_TO**: Comma-separated list of recipient emails
   ```
   stakeholder1@company.com,stakeholder2@company.com,team@company.com
   ```

#### For Other Email Providers:

Update the workflow file with your SMTP settings:

**Microsoft 365/Outlook:**
```yaml
server_address: smtp.office365.com
server_port: 587
```

**Yahoo:**
```yaml
server_address: smtp.mail.yahoo.com
server_port: 587
```

**Custom SMTP:**
```yaml
server_address: smtp.yourcompany.com
server_port: 587 # or 465 for SSL
```

### 3. Install Development Dependencies

```bash
pip install -r requirements-dev.txt
```

This includes `allure-pytest` for generating Allure results.

### 4. Run Tests Locally with Allure

```bash
# Run tests and generate Allure results
pytest test_*.py --alluredir=allure-results

# Generate and serve Allure report
allure serve allure-results
```

Note: You'll need to install Allure command-line tool:

**Windows (using Scoop):**
```powershell
scoop install allure
```

**Mac (using Homebrew):**
```bash
brew install allure
```

**Linux:**
```bash
# Download and extract from GitHub releases
wget https://github.com/allure-framework/allure2/releases/download/2.25.0/allure-2.25.0.tgz
tar -zxvf allure-2.25.0.tgz
sudo mv allure-2.25.0 /opt/allure
export PATH=$PATH:/opt/allure/bin
```

## Email Content

The email includes:

### Header
- Status emoji (✅ or ❌)
- Run number
- Trigger type (scheduled/manual)

### Test Summary
- Total tests executed
- Passed tests count
- Failed tests count
- Broken tests count

### Links
- **View Full Allure Report**: Direct link to detailed report on GitHub Pages
- **View GitHub Actions Run**: Link to the workflow execution logs

### Run Details
- Repository name
- Branch
- Commit SHA
- Triggered by user
- Timestamp

## Email Example

```
Subject: ✅ Hallucination Detection Report - Run #42

[Styled HTML Email with:]
- Green header (or red if failures)
- Test statistics in boxes
- Button link to full Allure report
- GitHub Actions run link
- Commit and branch details
```

## Customization

### Change Email Recipients

Edit the `EMAIL_TO` secret to add/remove stakeholders.

### Change Email Template

Modify the `html_body` section in `.github/workflows/hallucination-detection.yml`:
- Update styles in `<style>` section
- Modify content in `<body>` section
- Add custom branding or logos

### Change Report Retention

In the workflow, modify `keep_reports` value:
```yaml
with:
  allure_results: allure-results
  allure_history: allure-history
  keep_reports: 20  # Change this number
```

### Add Attachments

To attach the report as ZIP (may be large):

Add after the "Generate Allure Report" step:
```yaml
- name: Create report archive
  if: always()
  run: |
    zip -r allure-report.zip allure-history

- name: Send email with attachment
  uses: dawidd6/action-send-mail@v3
  with:
    # ... existing config ...
    attachments: allure-report.zip
```

## Troubleshooting

### Email Not Sending

1. **Check secrets**: Ensure all EMAIL_* secrets are set correctly
2. **Gmail blocked**: Enable "Less secure app access" or use App Password
3. **Check logs**: View GitHub Actions logs for SMTP errors
4. **Test SMTP**: Use online SMTP testers to verify credentials

### Reports Not Publishing

1. **Enable GitHub Pages**: Check Settings → Pages
2. **Wait for deployment**: First run may take 5-10 minutes
3. **Check branch**: Ensure `gh-pages` branch exists after first run
4. **Permissions**: Repository needs Actions write permissions

### No Test Results

1. **Check test execution**: Ensure tests are running (check workflow logs)
2. **Allure results**: Verify `allure-results` directory is created
3. **Test file pattern**: Workflow runs `test_*.py` files
4. **Dependencies**: Ensure `allure-pytest` is installed

### Report History Not Working

1. **First run**: History starts accumulating after 2+ runs
2. **gh-pages branch**: Must exist and have previous reports
3. **Checkout step**: The "Get Allure history" step must succeed

## Security Notes

🔒 **Never commit these secrets to your repository:**
- Email passwords
- API keys
- Access tokens

✅ **Always use GitHub Secrets for sensitive data**

🔐 **Use App Passwords instead of regular passwords**

⚠️ **Be cautious with public repositories:**
- Reports on GitHub Pages are publicly accessible
- Ensure no sensitive data in test results
- Consider private repository for sensitive projects

## Support

For issues with:
- **Allure**: https://github.com/allure-framework/allure2
- **GitHub Actions email**: https://github.com/dawidd6/action-send-mail
- **This workflow**: Create issue in this repository
