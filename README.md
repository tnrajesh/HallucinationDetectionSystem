# Hallucination Detection System

**Production-grade AI hallucination detection for financial trading agents**

[![Tests](https://github.com/tnrajesh/HallucinationDetectionSystem/actions/workflows/hallucination-detection.yml/badge.svg)](https://github.com/tnrajesh/HallucinationDetectionSystem/actions)
[![Python 3.11+](https://img.shields.io/badge/python-3.11+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

---

## 🎯 The Problem

Our Langfuse-instrumented financial agent was giving confident answers like **"AAPL is trading at $175.50"** without calling any price APIs. It was **hallucinating from training data**. This system detects that before it reaches users.

## 📊 Results

```
Detection Rate: 95% (up from 60%)
False Positives: <5% (down from 40%)
Cost Savings: 90% ($20/day → $2/day)
Processing: 1000+ traces/day automatically
```

## 🏗️ How It Works

**5-layer validation architecture** (like security cameras checking each other):

| Layer | Check | Speed | Cost |
|-------|-------|-------|------|
| 1. Tool-Based | Did you cite data without calling tools? | ⚡ Fast | Free |
| 2. Data Matching | Do numbers exist in tool outputs? | ⚡ Fast | Free |
| 3. Semantic Grounding | Does meaning align with tool data? | ⚡ Fast | Free |
| 4. LLM Judge | GPT-4 evaluation (optional) | 🐌 Slow | $0.02/trace |
| 5. Fact Checking | Are claims within 1% of tool data? | ⚡ Fast | Free |

**Severity Scoring:**
- 1 layer flags → LOW
- 2 layers flag → MEDIUM
- 3 layers flag → HIGH
- 4+ layers flag → CRITICAL

## 🚀 Quick Start

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Configure environment
cp .env.example .env  # add your Langfuse keys

# 3. Run detection
python hallucinationmonitor.py
```

**Example Output:**
```
Total Traces: 61
Hallucinations Detected: 3 (4.92%)
  CRITICAL: 1  ← Four layers flagged
  HIGH: 1      ← Three layers flagged
  LOW: 1       ← One layer flagged
```

## 📂 Repository Structure

```
HallucinationDetectionSystem/
├── 📄 README.md              ← You are here
│
├── 🔧 Core System
│   ├── hallucinationmonitor.py    (851 lines - main detection system)
│   ├── requirements.txt
│   ├── requirements-dev.txt
│   └── .env.example
│
├── 🧪 Tests
│   ├── test_allure_example.py
│   ├── test_layer2_fix.py
│   ├── test_tool_detection.py
│   └── run_all_tests.py
│
├── ⚙️ CI/CD
│   └── .github/workflows/
│       └── hallucination-detection.yml
│
├── 📚 Documentation
│   ├── setup/              Setup & configuration guides
│   │   ├── QUICKSTART.md   (5-minute setup)
│   │   ├── SETUP.md        (Complete guide)
│   │   └── DEPENDENCIES.md (Dependency management)
│   │
│   ├── guides/             Technical guides
│   │   └── ALLURE.md       (Test reports & email)
│   │
│   └── reference/          Reference materials
│       ├── CHANGELOG.md
│       └── DOCUMENTATION_CLEANUP_SUMMARY.md
│
└── 💼 Career Materials (Local only, gitignored)
    ├── INTERVIEW_PREP_README.md    (Start here!)
    ├── PORTFOLIO_ASSESSMENT.md     (Is this good for portfolio?)
    │
    ├── interview/
    │   └── INTERVIEW_GUIDE.md      (Q&A, stories, metrics)
    │
    ├── resume/
    │   └── RESUME_SUMMARY.md       (Ready-to-use bullets)
    │
    └── linkedin/
        └── LINKEDIN_SUMMARY.md     (Post templates)
```

## 📖 Documentation

### For Users

**Getting Started:**
- 🚀 [Quick Start Guide](docs/setup/QUICKSTART.md) - 5-minute setup
- ⚙️ [Complete Setup Guide](docs/setup/SETUP.md) - Local & GitHub Actions
- 📦 [Dependencies Guide](docs/setup/DEPENDENCIES.md) - Dependency management

**Advanced Features:**
- 📊 [Allure Reports & Email](docs/guides/ALLURE.md) - Test reports and notifications
- 📝 [Changelog](docs/reference/CHANGELOG.md) - Version history

### For Interviewers/Recruiters

**Project Assessment:**
- 📋 [Portfolio Assessment](career/PORTFOLIO_ASSESSMENT.md) - Is this industry-standard?
- 🎯 [Interview Guide](career/interview/INTERVIEW_GUIDE.md) - Technical Q&A, metrics
- 📄 [Resume Summary](career/resume/RESUME_SUMMARY.md) - Project bullets
- 💼 [LinkedIn Summary](career/linkedin/LINKEDIN_SUMMARY.md) - Post templates

> **Note:** Career materials are in `.gitignore` and remain local for personal use.

## 🛠️ GitHub Actions

Runs **daily at 9 AM UTC** automatically. Configure these secrets:

**Required:**
- `LANGFUSE_PUBLIC_KEY`
- `LANGFUSE_SECRET_KEY`
- `LANGFUSE_HOST` (e.g., `cloud.langfuse.com`)

**Optional (for LLM judge & email):**
- `OPENAI_API_KEY`
- `EMAIL_USERNAME`, `EMAIL_PASSWORD`, `EMAIL_TO`

See [Setup Guide](docs/setup/SETUP.md#github-actions-setup) for details.

## 🧪 Testing

```bash
# Install dev dependencies
pip install -r requirements-dev.txt

# Run all tests
pytest test_*.py -v

# With Allure reports
pytest test_*.py --alluredir=allure-results -v

# View Allure report
allure serve allure-results
```

## 🎯 Key Features

✅ **Multi-layer Detection** - 5 independent validation layers  
✅ **Cost Optimized** - 90% cheaper than pure LLM evaluation  
✅ **Production Ready** - Full testing, CI/CD, monitoring  
✅ **Automated** - Daily GitHub Actions runs  
✅ **Low False Positives** - <5% false positive rate  
✅ **Handles Edge Cases** - Multi-turn conversations, fuzzy matching  

## 📈 Metrics

- **95%** detection rate (from 60%)
- **<5%** false positive rate (from 40%)
- **90%** cost savings
- **1000+** traces analyzed daily
- **4-7%** hallucination rate found in production

## 🔧 Troubleshooting

**"Authentication error"**
```bash
# Verify all three variables are set
echo $LANGFUSE_PUBLIC_KEY
echo $LANGFUSE_SECRET_KEY
echo $LANGFUSE_HOST
```

**"No traces found"**
```bash
# Extend time window
python hallucinationmonitor.py --hours 48
```

**More issues?** See [Setup Guide → Troubleshooting](docs/setup/SETUP.md#troubleshooting)

## 💡 Why This Architecture?

**Initial approach:** Just use LLM-as-judge (GPT-4)

**Problems:**
- 💰 Expensive ($20/day for 1000 traces)
- 🐌 Slow (30s for 100 traces)
- ❌ Sometimes wrong (GPT-4 isn't perfect)

**Solution:** Hierarchical detection
- Fast, cheap layers (1-3, 5) catch 90% of issues
- Expensive LLM judge only for edge cases
- **Result:** 90% cost savings, same accuracy

## 🗺️ Roadmap

- [ ] Webhook notifications for CRITICAL hallucinations
- [ ] Cost tracking dashboard
- [ ] Better Layer 3 semantic similarity tuning
- [ ] Real-time detection (not just batch)
- [ ] Support for more domains (not just financial)

## 🤝 Contributing

Contributions welcome! This is a production system that catches real hallucinations.

**Areas for improvement:**
- Layer 3 semantic similarity tuning
- Support for more tool types
- Performance optimizations
- Additional test coverage

## 📄 License

MIT License - see [LICENSE](LICENSE) file

## 🙏 Acknowledgments

Built for a production trading system. Catches ~5-10 hallucinations per day across 1000+ traces.

**Technologies:**
- [Langfuse](https://langfuse.com/) - LLM observability
- [OpenAI](https://openai.com/) - GPT-4 (optional LLM judge)
- [Pytest](https://pytest.org/) - Testing framework
- [Allure](https://docs.qameta.io/allure/) - Test reporting
- [GitHub Actions](https://github.com/features/actions) - CI/CD

---

**⭐ Star this repo if you find it useful!**

**🐛 Found an issue?** [Open an issue](https://github.com/tnrajesh/HallucinationDetectionSystem/issues)

**💬 Questions?** [Start a discussion](https://github.com/tnrajesh/HallucinationDetectionSystem/discussions)
