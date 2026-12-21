# Quick Start Guide

## 🚀 5-Minute Setup

### Local Development

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Create `.env` file:**
   ```bash
   LANGFUSE_PUBLIC_KEY=pk-lf-your-key
   LANGFUSE_SECRET_KEY=sk-lf-your-key
   LANGFUSE_HOST=https://cloud.langfuse.com  # or just cloud.langfuse.com
   OPENAI_API_KEY=sk-your-openai-key  # Optional, for LLM judge
   ```

3. **Run:**
   ```bash
   python hallucinationmonitor.py
   ```

### GitHub Actions

1. **Add secrets** in GitHub Settings → Secrets → Actions:
   - `LANGFUSE_PUBLIC_KEY`
   - `LANGFUSE_SECRET_KEY`
   - `LANGFUSE_HOST`
   - `OPENAI_API_KEY` (optional)
   - `EMAIL_USERNAME`, `EMAIL_PASSWORD`, `EMAIL_TO` (optional, for notifications)

2. **Enable GitHub Pages** (Settings → Pages → Source: gh-pages branch)

3. **Run workflow** (Actions → Hallucination Detection → Run workflow)

4. **Done!** Runs daily at 9 AM UTC, sends email reports

---

## 📊 What It Does

Analyzes your Langfuse traces for hallucinations using **5 detection layers**:

| Layer | What it checks | Speed |
|-------|----------------|-------|
| 1. Tool-Based | Financial data without tool calls | ⚡ Fast |
| 2. Data Matching | Numbers match tool outputs | ⚡ Fast |
| 3. Semantic Grounding | Content similarity | ⚡ Fast |
| 4. LLM Judge | GPT-4 evaluation | 🐌 Slow (optional) |
| 5. Fact-Checking | Cross-reference claims | ⚡ Fast |

---

## 🎯 Common Commands

```bash
# Default: Last 24 hours
python hallucinationmonitor.py

# Last 7 days
python hallucinationmonitor.py --hours 168

# With expensive LLM judge
python hallucinationmonitor.py --enable-llm-judge

# Custom time range with judge
python hallucinationmonitor.py --hours 48 --enable-llm-judge
```

---

## 🔧 Customization

### Change GitHub Actions Schedule

Edit `.github/workflows/hallucination-detection.yml`:

```yaml
schedule:
  - cron: '0 9 * * *'      # Daily at 9 AM UTC (default)
  # - cron: '0 0 * * *'    # Daily at midnight
  # - cron: '0 */12 * * *' # Every 12 hours
  # - cron: '0 9 * * 1'    # Weekly on Mondays
```

### Adjust Detection Thresholds

Edit `hallucinationmonitor.py` constants:

```python
# In Layer3_SemanticGrounding class
MIN_OVERLAP = 0.3  # Minimum semantic overlap (default: 30%)
MAX_UNGROUNDED_PHRASES = 2  # Max phrases not in tools

# In Layer5_ExternalFactChecking class
tolerance = 0.01  # Price tolerance (default: 1%)
```

---

## 📈 Output Example

```
[Multi-Layer Detection] Analyzing 61 traces...
================================================================================
MULTI-LAYER HALLUCINATION DETECTION REPORT
================================================================================
Total Traces: 61
Hallucinations Detected: 3
Hallucination Rate: 4.92%

Severity Breakdown:
  CRITICAL: 1
  HIGH: 1
  LOW: 1

🚨 CRITICAL ISSUES:
  Trace ID: abc123
  Verdict: Hallucination detected by: Layer 1, Layer 2, Layer 3, Layer 5
  Link: https://cloud.langfuse.com/trace/abc123
================================================================================
```

---

## ❓ Troubleshooting

| Issue | Solution |
|-------|----------|
| "Authentication error" | Check `.env` file or GitHub Secrets |
| "No traces to analyze" | Extend time window: `--hours 48` |
| Email not received | Check spam folder, verify Gmail app password |
| Slow execution | Disable LLM judge (remove `--enable-llm-judge`) |

---

## 📚 More Info

- **Full setup guide**: See [SETUP.md](SETUP.md)
- **Allure reports & email**: See [ALLURE.md](ALLURE.md)
- **Dependencies**: See [DEPENDENCIES.md](DEPENDENCIES.md)
- **Change log**: See [CHANGELOG.md](CHANGELOG.md)
