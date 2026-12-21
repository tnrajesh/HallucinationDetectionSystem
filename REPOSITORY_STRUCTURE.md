# Repository Structure Guide

**Usage-focused organization for different audiences**

---

## 📂 Directory Overview

```
HallucinationDetectionSystem/
│
├── 🔧 Core System Files (Root)
│   ├── hallucinationmonitor.py     (851 lines - main detection engine)
│   ├── requirements.txt              Production dependencies
│   ├── requirements-dev.txt          Development dependencies
│   ├── .env.example                  Environment template
│   └── pytest.ini                    Test configuration
│
├── 🧪 Test Files (Root)
│   ├── test_allure_example.py        Allure framework examples
│   ├── test_layer2_fix.py            Layer 2 data matching tests
│   ├── test_layer2_valid_case.py     Valid case handling tests
│   ├── test_layer2_refusal.py        Refusal handling tests
│   ├── test_tool_detection.py        Tool detection tests
│   └── run_all_tests.py              Test runner
│
├── 🛠️ Utility Scripts (Root)
│   ├── debug_detection.py            Debugging utilities
│   └── inspect_trace_structure.py    Trace inspection tool
│
├── ⚙️ CI/CD (.github/workflows/)
│   └── hallucination-detection.yml   GitHub Actions workflow
│
├── 📚 Documentation (docs/)
│   ├── README.md                     Documentation navigation
│   ├── setup/                        Setup & configuration
│   ├── guides/                       Technical guides
│   └── reference/                    Reference materials
│
└── 💼 Career Materials (career/) - LOCAL ONLY
    ├── INTERVIEW_PREP_README.md      Start here for interviews
    ├── PORTFOLIO_ASSESSMENT.md       Portfolio evaluation
    ├── interview/                    Interview preparation
    ├── resume/                       Resume materials
    └── linkedin/                     LinkedIn content
```

---

## 🎯 Find What You Need

### For Different Audiences

| I am a... | Start here | Then go to |
|-----------|------------|------------|
| **New User** | [README.md](README.md) | [docs/setup/QUICKSTART.md](docs/setup/QUICKSTART.md) |
| **Developer** | [docs/setup/SETUP.md](docs/setup/SETUP.md) | [docs/setup/DEPENDENCIES.md](docs/setup/DEPENDENCIES.md) |
| **DevOps Engineer** | [docs/setup/SETUP.md](docs/setup/SETUP.md) | [.github/workflows/](/.github/workflows/) |
| **QA Engineer** | [docs/guides/ALLURE.md](docs/guides/ALLURE.md) | Test files in root |
| **Interviewer/Recruiter** | [career/PORTFOLIO_ASSESSMENT.md](career/PORTFOLIO_ASSESSMENT.md) | [README.md](README.md) |
| **Job Applicant** | [career/INTERVIEW_PREP_README.md](career/INTERVIEW_PREP_README.md) | [career/interview/](career/interview/) |

---

## 📁 Detailed Directory Structure

### Root Directory (/)

**Purpose:** Core system files and tests

```
/
├── 📄 README.md                      Main project overview
├── 🐍 hallucinationmonitor.py       Detection engine (851 lines)
├── 🧪 test_*.py                      Test files
├── 📦 requirements*.txt              Dependencies
├── ⚙️ pytest.ini                      Test config
├── 🔧 .env.example                   Environment template
└── 🔍 debug_detection.py             Debugging tools
```

**What's here:**
- Main detection system
- All test files
- Configuration files
- Utility scripts

**Who uses this:**
- Developers (daily work)
- CI/CD (automated runs)
- Contributors (code changes)

---

### Documentation (docs/)

**Purpose:** All documentation organized by use case

```
docs/
├── 📖 README.md                      Documentation navigation
│
├── 🔧 setup/                         Setup & Configuration
│   ├── QUICKSTART.md                 5-minute setup guide
│   ├── SETUP.md                      Complete setup instructions
│   └── DEPENDENCIES.md               Dependency management
│
├── 📚 guides/                        Technical Guides
│   └── ALLURE.md                     Test reports & email setup
│
└── 📋 reference/                     Reference Materials
    ├── CHANGELOG.md                  Version history
    └── DOCUMENTATION_CLEANUP_SUMMARY.md
```

**What's here:**
- Getting started guides
- Configuration instructions
- Technical documentation
- Reference materials

**Who uses this:**
- New users (setup)
- Developers (configuration)
- Contributors (reference)

---

### Career Materials (career/) - LOCAL ONLY

**Purpose:** Interview and job application materials

```
career/                               ← In .gitignore (not on GitHub)
├── 📄 INTERVIEW_PREP_README.md       Quick start guide
├── 📄 PORTFOLIO_ASSESSMENT.md        Is this portfolio-worthy?
│
├── 🎤 interview/                     Interview Preparation
│   └── INTERVIEW_GUIDE.md            Q&A, stories, metrics
│
├── 📄 resume/                        Resume Materials
│   └── RESUME_SUMMARY.md             Ready-to-use bullets
│
└── 💼 linkedin/                      LinkedIn Content
    └── LINKEDIN_SUMMARY.md           Post templates
```

**What's here:**
- Interview preparation materials
- Resume bullets and guidance
- LinkedIn post templates
- Portfolio assessment

**Who uses this:**
- Job applicants (you!)
- Interview preparation
- Career development

**Important:** These files are in `.gitignore` and stay local (private).

---

### CI/CD (.github/workflows/)

**Purpose:** Automated testing and deployment

```
.github/workflows/
└── 📄 hallucination-detection.yml    Main workflow
```

**What's here:**
- GitHub Actions workflow
- Automated daily runs
- Test execution
- Report generation
- Email notifications

**Who uses this:**
- DevOps (configuration)
- Automated systems (daily runs)
- Stakeholders (via email reports)

---

## 🗺️ Navigation by Task

### "I want to..."

#### Setup & Configuration

| Task | Location | Time |
|------|----------|------|
| Quick setup | [docs/setup/QUICKSTART.md](docs/setup/QUICKSTART.md) | 5 min |
| Complete setup | [docs/setup/SETUP.md](docs/setup/SETUP.md) | 30 min |
| Configure GitHub Actions | [docs/setup/SETUP.md#github-actions](docs/setup/SETUP.md#github-actions-setup) | 15 min |
| Manage dependencies | [docs/setup/DEPENDENCIES.md](docs/setup/DEPENDENCIES.md) | 15 min |

#### Testing & Development

| Task | Location | Time |
|------|----------|------|
| Run tests | Root: `test_*.py` files | 2 min |
| Set up Allure reports | [docs/guides/ALLURE.md](docs/guides/ALLURE.md) | 1 hr |
| Debug detection | Root: `debug_detection.py` | - |
| Inspect traces | Root: `inspect_trace_structure.py` | - |

#### Interview & Career

| Task | Location | Time |
|------|----------|------|
| Interview prep overview | [career/INTERVIEW_PREP_README.md](career/INTERVIEW_PREP_README.md) | 10 min |
| Technical interview prep | [career/interview/INTERVIEW_GUIDE.md](career/interview/INTERVIEW_GUIDE.md) | 2 hrs |
| Update resume | [career/resume/RESUME_SUMMARY.md](career/resume/RESUME_SUMMARY.md) | 30 min |
| LinkedIn post | [career/linkedin/LINKEDIN_SUMMARY.md](career/linkedin/LINKEDIN_SUMMARY.md) | 30 min |
| Portfolio assessment | [career/PORTFOLIO_ASSESSMENT.md](career/PORTFOLIO_ASSESSMENT.md) | 15 min |

#### Reference

| Task | Location |
|------|----------|
| See what changed | [docs/reference/CHANGELOG.md](docs/reference/CHANGELOG.md) |
| Browse all docs | [docs/README.md](docs/README.md) |
| Understand project | [README.md](README.md) |

---

## 🔄 Workflow Paths

### New User Setup Flow

```
1. README.md                          (5 min - understand project)
   ↓
2. docs/setup/QUICKSTART.md           (5 min - quick setup)
   ↓
3. Run: python hallucinationmonitor.py
   ↓
4. docs/setup/SETUP.md                (optional - deeper config)
```

### Developer Workflow

```
1. Clone repo
   ↓
2. docs/setup/SETUP.md                (complete setup)
   ↓
3. Install: pip install -r requirements-dev.txt
   ↓
4. Code in: hallucinationmonitor.py
   ↓
5. Test with: pytest test_*.py
   ↓
6. Configure: docs/guides/ALLURE.md   (optional)
```

### Interview Preparation Flow

```
1. career/INTERVIEW_PREP_README.md    (10 min - overview)
   ↓
2. Choose priority:
   ├─→ Interview tomorrow?
   │    └─→ career/interview/INTERVIEW_GUIDE.md
   │
   ├─→ Updating resume?
   │    └─→ career/resume/RESUME_SUMMARY.md
   │
   └─→ LinkedIn post?
        └─→ career/linkedin/LINKEDIN_SUMMARY.md
```

---

## 📊 File Statistics

### By Type

| Type | Count | Location |
|------|-------|----------|
| **Python Code** | 9 files | Root directory |
| **Tests** | 5 files | Root directory |
| **Documentation** | 7 files | docs/ subdirectories |
| **Career Materials** | 5 files | career/ (gitignored) |
| **Configuration** | 4 files | Root directory |
| **CI/CD** | 1 file | .github/workflows/ |

### By Audience

| Audience | Files | Primary Location |
|----------|-------|------------------|
| **End Users** | 4 files | docs/setup/ |
| **Developers** | 15+ files | Root + docs/ |
| **QA Engineers** | 6 files | Root (tests) + docs/guides/ |
| **Job Applicants** | 5 files | career/ (local only) |
| **Contributors** | All files | Entire repo |

---

## 🔒 Privacy & .gitignore

### Public (On GitHub)

✅ Root Python files  
✅ Test files  
✅ docs/ directory  
✅ .github/ workflows  
✅ Configuration templates  
✅ README.md  

### Private (Local Only)

🔒 career/ directory (entire folder)  
🔒 .env file (secrets)  
🔒 __pycache__/ (Python cache)  
🔒 allure-results/ (test artifacts)  

**Reason:** Career materials contain personal interview prep and shouldn't be public.

---

## 💡 Tips for Navigation

### Quick Access

**Most Common Files:**
1. `README.md` - Project overview
2. `docs/setup/QUICKSTART.md` - Fast setup
3. `hallucinationmonitor.py` - Main code
4. `career/INTERVIEW_PREP_README.md` - Interview prep
5. `docs/guides/ALLURE.md` - Test reports

**Use GitHub's File Finder:**
Press `t` on GitHub to quickly search for files.

### Documentation Hierarchy

```
README.md (high-level overview)
    ↓
docs/README.md (documentation index)
    ↓
docs/setup/QUICKSTART.md (get started)
    ↓
docs/setup/SETUP.md (detailed config)
```

---

## 🎯 Structure Benefits

### Why This Organization?

**Before (Flat Structure):**
❌ 23+ markdown files in root  
❌ No clear separation by purpose  
❌ Hard to find what you need  
❌ Interview materials mixed with docs  

**After (Organized Structure):**
✅ Clear separation by audience  
✅ Easy to find relevant files  
✅ Career materials private (gitignored)  
✅ Professional presentation  
✅ Scalable as project grows  

### Audience-Focused

Each directory serves a specific audience:
- **Root:** Developers (daily work)
- **docs/setup/:** New users (getting started)
- **docs/guides/:** Advanced users (features)
- **docs/reference/:** Contributors (reference)
- **career/:** Job applicants (private prep)

---

## 📞 Need Help?

**Can't find something?**
1. Check [docs/README.md](docs/README.md) - documentation index
2. Use the navigation tables above
3. Search with GitHub's file finder (press `t`)

**Contributing?**
1. Read [docs/setup/SETUP.md](docs/setup/SETUP.md) for local setup
2. Check [docs/reference/CHANGELOG.md](docs/reference/CHANGELOG.md) for recent changes
3. Keep structure organized when adding new files

---

**Last updated:** 2024-12-21  
**Structure version:** 2.0 (organized)
