# Hallucination Detection System - Setup Guide

## Local Development Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

Or install manually:
```bash
pip install langfuse requests openai python-dotenv
```

**For development with testing tools:**
```bash
pip install -r requirements-dev.txt
```

This includes all production dependencies plus:
- `pytest` - Testing framework
- `pytest-cov` - Code coverage
- `black` - Code formatter
- `flake8` - Linter
- `mypy` - Type checker

### 2. Create `.env` File

Create a `.env` file in the project root:

```env
LANGFUSE_PUBLIC_KEY=pk-lf-your-public-key
LANGFUSE_SECRET_KEY=sk-lf-your-secret-key
LANGFUSE_HOST=https://us.cloud.langfuse.com
OPENAI_API_KEY=sk-your-openai-key  # Optional, only needed for LLM judge
```

### 3. Run Locally

```bash
# Basic detection (5 layers, no LLM judge) - analyzes last 24 hours
python hallucinationmonitor.py

# Analyze last 7 days
python hallucinationmonitor.py --hours 168

# With LLM judge (more expensive, uses OpenAI API)
python hallucinationmonitor.py --enable-llm-judge
```

---

## GitHub Actions Setup

### 1. Add GitHub Secrets

Go to your repository **Settings → Secrets and variables → Actions** and add:

- `LANGFUSE_PUBLIC_KEY`: Your Langfuse public key
- `LANGFUSE_SECRET_KEY`: Your Langfuse secret key  
- `LANGFUSE_HOST`: Your Langfuse host URL (e.g., `https://us.cloud.langfuse.com`)
- `OPENAI_API_KEY`: Your OpenAI API key (optional, only if using LLM judge)

### 2. GitHub Actions Workflow

The workflow is already configured in `.github/workflows/hallucination-detection.yml`.

It will:
- Run **daily at 9 AM UTC** (cron schedule)
- Analyze traces from the last **24 hours**
- Can be triggered manually from the Actions tab
- Run on every push to `main` branch
- Install dependencies from `requirements.txt` automatically

**Benefits of using `requirements.txt` in GitHub Actions:**
- ✅ Single source of truth for dependencies
- ✅ Version pinning ensures reproducible builds
- ✅ Easy to update versions in one place
- ✅ Consistent between local and CI/CD environments

**Note:** `python-dotenv` is NOT required in CI/CD - environment variables are set directly by GitHub Actions.

#### Customize the Schedule

To change the daily run time, edit the cron expression in `.github/workflows/hallucination-detection.yml`:

```yaml
# Examples:
- cron: '0 0 * * *'   # Daily at midnight UTC
- cron: '0 9 * * *'   # Daily at 9 AM UTC (default)
- cron: '0 17 * * *'  # Daily at 5 PM UTC
- cron: '0 9 * * 1'   # Weekly on Mondays at 9 AM UTC
```

Cron format: `minute hour day month weekday`

---

## How It Works

### Environment Variable Loading

The script uses this pattern:

```python
try:
    from dotenv import load_dotenv
    load_dotenv()
except ImportError:
    pass  # OK in CI/CD, env vars are already set
```

This means:
- **Local development**: Loads `.env` file if `python-dotenv` is installed
- **GitHub Actions**: Uses environment variables from secrets (no `.env` needed)
- **No failures**: If `python-dotenv` isn't installed, it just skips loading

### Detection Layers

1. **Layer 1 - Tool-Based**: Checks if financial data exists but no tools were called
2. **Layer 2 - Data Matching**: Verifies numbers in output match tool data exactly
3. **Layer 3 - Semantic Grounding**: Checks content similarity with tool observations
4. **Layer 4 - LLM Judge**: Uses GPT-4 to evaluate grounding (optional, requires OpenAI)
5. **Layer 5 - Fact-Checking**: Cross-references specific claims with tool data

### Severity Levels

- **CRITICAL**: 4-5 layers detected hallucination
- **HIGH**: 3 layers detected hallucination
- **MEDIUM**: 2 layers detected hallucination
- **LOW**: Only 1 layer detected hallucination
- **NONE**: All layers passed

---

## Troubleshooting

### "Authentication error: Langfuse client initialized without public_key"

**Solution**: Make sure your environment variables are set correctly.

**Local development:**
```bash
# Check if .env file exists and contains keys
cat .env
```

**GitHub Actions:**
- Verify secrets are added in repository settings
- Check the workflow logs to see if secrets are being passed

### "Error fetching traces: 410"

**Solution**: The Langfuse v3 traces API was deprecated. This script uses the v2 observations API automatically.

### "No traces to analyze"

This is normal if:
- You haven't logged any traces to Langfuse in the specified time window
- Your Langfuse project is empty

Try extending the time window:
```bash
python hallucinationmonitor.py --hours 24
```

---

## Example Output

```
[Multi-Layer Detection] Analyzing 42 traces...
================================================================================
MULTI-LAYER HALLUCINATION DETECTION REPORT
================================================================================
Total Traces: 42
Hallucinations Detected: 3
Hallucination Rate: 7.14%

Severity Breakdown:
  CRITICAL: 1
  HIGH: 1
  LOW: 1

Detection Layer Effectiveness:
  layer1_tool_based: 2 detections
  layer2_data_matching: 3 detections
  layer3_semantic_grounding: 1 detections
  layer4_llm_judge: 0 detections
  layer5_fact_checking: 2 detections

🚨 CRITICAL ISSUES:

  Trace ID: abc-123-def-456
  Verdict: Hallucination detected by: Layer 1 (Tool-Based), Layer 2 (Data Matching), Layer 3 (Semantic Grounding), Layer 5 (Fact-Checking)
  Link: https://cloud.langfuse.com/trace/abc-123-def-456
================================================================================
```
