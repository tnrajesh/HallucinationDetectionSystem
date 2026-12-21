# GitHub Actions Workflow Documentation

## Workflow: Hallucination Detection with Allure Reports

### Flow Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                     TRIGGER EVENT                               │
│  • Scheduled: Daily at 9 AM UTC                                │
│  • Manual: Via GitHub Actions UI                               │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│               STEP 1: Setup Environment                         │
│  • Checkout code                                               │
│  • Setup Python 3.11                                           │
│  • Install dependencies (including allure-pytest)              │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│          STEP 2: Run Tests with Allure                          │
│  • Execute: pytest test_*.py --alluredir=allure-results        │
│  • Generate Allure result files (XML/JSON)                     │
│  • Continue even if tests fail                                 │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│          STEP 3: Run Hallucination Monitor                      │
│  • Execute: python hallucinationmonitor.py --hours 24          │
│  • Analyze traces from last 24 hours                           │
│  • Optional: Run with LLM judge if manual trigger              │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│          STEP 4: Retrieve Report History                        │
│  • Checkout gh-pages branch                                    │
│  • Copy previous allure-history                                │
│  • Enables trend graphs and comparisons                        │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│          STEP 5: Generate Allure Report                         │
│  • Process allure-results files                                │
│  • Generate interactive HTML report                            │
│  • Include history from previous runs                          │
│  • Keep last 20 reports                                        │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│          STEP 6: Extract Test Summary                           │
│  • Count total tests                                           │
│  • Count passed/failed/broken                                  │
│  • Determine status emoji (✅/❌)                              │
│  • Store in GitHub outputs                                     │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│       STEP 7: Deploy to GitHub Pages                            │
│  • Push allure-history to gh-pages branch                      │
│  • Makes report accessible at:                                 │
│    https://<user>.github.io/<repo>/<run-number>/              │
└────────────────────────┬────────────────────────────────────────┘
                         │
                         ▼
┌─────────────────────────────────────────────────────────────────┐
│          STEP 8: Send Email Notification                        │
│  • Build HTML email with:                                      │
│    - Test statistics                                           │
│    - Status indicator                                          │
│    - Link to full report                                       │
│    - Run metadata                                              │
│  • Send to stakeholders via SMTP                               │
└─────────────────────────┬───────────────────────────────────────┘
                          │
                          ▼
                    ┌──────────┐
                    │   DONE   │
                    └──────────┘
```

### Data Flow

```
Pytest Tests → allure-results/ (XML/JSON)
                      ↓
              Allure Generator
                      ↓
             allure-history/ (HTML)
                      ↓
              ┌──────┴──────┐
              │             │
              ▼             ▼
        GitHub Pages    Email to
        (Public URL)   Stakeholders
```

### Secret Dependencies

```
GitHub Repository Secrets:
├── LANGFUSE_PUBLIC_KEY ──→ Langfuse API access
├── LANGFUSE_SECRET_KEY ──→ Langfuse API access
├── LANGFUSE_HOST ────────→ Langfuse instance URL
├── OPENAI_API_KEY ───────→ OpenAI API access (Layer 4)
├── EMAIL_USERNAME ───────→ SMTP authentication
├── EMAIL_PASSWORD ───────→ SMTP authentication (App Password)
└── EMAIL_TO ─────────────→ Recipient email addresses

Auto-provided:
└── GITHUB_TOKEN ─────────→ Deploy to gh-pages
```

### Workflow Configuration

| Setting | Value | Purpose |
|---------|-------|---------|
| Trigger | `schedule: '0 9 * * *'` | Daily at 9 AM UTC |
| Trigger | `workflow_dispatch` | Manual execution |
| Python Version | 3.11 | Runtime environment |
| Test Pattern | `test_*.py` | Test file discovery |
| Allure Results | `allure-results/` | Test output directory |
| Allure History | `allure-history/` | Published reports |
| Report Retention | 20 runs | Historical data kept |
| Email Server | smtp.gmail.com:587 | SMTP provider |
| Publish Branch | gh-pages | GitHub Pages source |

### Exit Codes & Error Handling

```
Test Execution:
├── continue-on-error: true ──→ Always generate report
├── if: always() ──────────────→ Run even if tests fail
└── TESTS_FAILED env var ──────→ Track failure state

Report Generation:
├── continue-on-error: true ──→ Handle missing history
└── if: always() ──────────────→ Always publish results

Email Notification:
└── if: always() ──────────────→ Always notify stakeholders
```

### Execution Timeline

```
┌─────┬──────────────────────────────────────┬──────────┐
│ Min │ Activity                             │ Status   │
├─────┼──────────────────────────────────────┼──────────┤
│ 0:00│ Workflow triggered                   │ ⚡ Start  │
│ 0:30│ Environment setup complete           │ ✓        │
│ 1:00│ Dependencies installed               │ ✓        │
│ 2:00│ Tests running                        │ ⚙️ Run   │
│ 3:00│ Hallucination monitor running        │ ⚙️ Run   │
│ 4:00│ Allure report generating             │ ⚙️ Build │
│ 5:00│ Report published to GitHub Pages     │ ✓        │
│ 5:30│ Email sent to stakeholders           │ ✓ Done   │
└─────┴──────────────────────────────────────┴──────────┘

Total Duration: ~5-10 minutes
(varies based on test count and network speed)
```

### Output Artifacts

#### GitHub Pages (Public)
```
https://<username>.github.io/<repo>/
├── 1/              # Run #1
│   ├── index.html
│   ├── data/
│   └── ...
├── 2/              # Run #2
├── 3/              # Run #3
└── latest/         # Symlink to most recent
```

#### Email Content (Stakeholders)
```
To: stakeholder1@company.com, stakeholder2@company.com
Subject: ✅ Hallucination Detection Report - Run #42

[HTML Email with:]
├── Header (status banner)
├── Test Statistics
│   ├── Total: 15
│   ├── Passed: 13
│   ├── Failed: 2
│   └── Broken: 0
├── Link to Allure Report
├── Run Details
│   ├── Repository
│   ├── Branch
│   ├── Commit
│   └── Timestamp
└── Footer
```

### Customization Points

```yaml
# Schedule frequency
on:
  schedule:
    - cron: '0 9 * * *'  # ← Change this

# Report retention
keep_reports: 20  # ← Change this

# Email recipients
EMAIL_TO: stakeholder@company.com  # ← Add in Secrets

# Email styling
html_body: |
  <style>
    /* ← Customize CSS here */
  </style>
```

### Monitoring & Debugging

**Check Workflow Logs:**
```
GitHub → Actions → Hallucination Detection → Select run
```

**Check Email Delivery:**
```
GitHub Actions logs → "Send email notification" step
```

**Check Report Publishing:**
```
GitHub → Settings → Pages → Check status
```

**Check Report Content:**
```
https://<username>.github.io/<repo>/<run-number>/
```

### Troubleshooting Guide

| Issue | Check | Solution |
|-------|-------|----------|
| Workflow not triggering | Actions tab | Enable workflows in repo settings |
| Tests failing | Test logs | Fix test issues, report still generated |
| Email not received | Spam folder | Check EMAIL_* secrets |
| Report not loading | Pages settings | Enable GitHub Pages, wait 2-3 min |
| No history graphs | Run count | History appears after 2+ runs |
| SMTP errors | Email logs | Verify App Password, not regular password |

### Best Practices

1. **Keep secrets secure** - Never commit EMAIL_PASSWORD or API keys
2. **Test locally first** - Run `pytest --alluredir=allure-results` locally
3. **Monitor first run** - Watch logs to ensure everything works
4. **Review email content** - Check spam folder first time
5. **Verify report URL** - Save first report URL for reference
6. **Update stakeholders** - Inform team about new reports
7. **Regular reviews** - Check trends weekly/monthly

### Performance Optimization

```
Current: ~5-10 minutes per run

Optimization opportunities:
├── Parallel test execution ──→ Add pytest-xdist
├── Cache dependencies ───────→ Add cache step
├── Reduce test scope ────────→ Focus on critical tests
└── Optimize monitors ────────→ Reduce time window
```

### Security Checklist

- ✅ All credentials in GitHub Secrets
- ✅ No sensitive data in test output
- ✅ App Passwords used (not regular passwords)
- ✅ Reports on separate branch (gh-pages)
- ⚠️ GitHub Pages are public (default)
- ⚠️ Consider private repo for sensitive projects

### Cost Considerations

**GitHub Actions Minutes:**
- Free tier: 2,000 minutes/month
- This workflow: ~5-10 minutes/run
- Daily runs: ~150-300 minutes/month
- ✅ Well within free tier

**Email Sending:**
- Free via Gmail SMTP
- No additional cost

**GitHub Pages:**
- Free for public repositories
- Free for private repos (Pro/Team plans)

**Total Cost: $0** (using free tiers)

---

For detailed setup instructions, see:
- `QUICK_START_ALLURE.md` - 5-minute setup
- `ALLURE_EMAIL_SETUP.md` - Complete guide
- `ALLURE_EMAIL_SUMMARY.md` - Implementation summary
