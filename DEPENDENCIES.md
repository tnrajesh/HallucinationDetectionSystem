# Dependencies Guide

## Overview

This project uses `requirements.txt` for dependency management, ensuring consistency across local development, CI/CD, and production environments.

## Files

### `requirements.txt`

**Purpose:** Production dependencies for running the hallucination detection system.

**Contents:**
```
langfuse>=4.0.0      # Langfuse SDK for trace management
requests>=2.31.0     # HTTP library for API calls
openai>=1.0.0        # OpenAI SDK for LLM judge (optional)
python-dotenv>=1.0.0 # Load environment variables from .env (optional in CI/CD)
```

**Usage:**
```bash
pip install -r requirements.txt
```

### `requirements-dev.txt`

**Purpose:** Additional dependencies for development, testing, and code quality.

**Contents:**
```
-r requirements.txt  # Include all production dependencies
pytest>=7.0.0        # Testing framework
pytest-cov>=4.0.0    # Code coverage
allure-pytest>=2.13.0 # Allure test reporting
black>=23.0.0        # Code formatter
flake8>=6.0.0        # Linter
mypy>=1.0.0          # Type checker
```

**Usage:**
```bash
pip install -r requirements-dev.txt
```

## Why Use requirements.txt in GitHub Actions?

| Aspect | With requirements.txt | Without requirements.txt |
|--------|----------------------|--------------------------|
| **Maintainability** | ✅ Update once in one file | ❌ Update in multiple places |
| **Version Control** | ✅ Tracked in git | ❌ Hardcoded in YAML |
| **Consistency** | ✅ Same versions locally and CI/CD | ❌ May differ |
| **Reproducibility** | ✅ Guaranteed same builds | ❌ May install different versions |
| **Documentation** | ✅ Self-documenting | ❌ Hidden in workflow |

## Dependency Details

### Core Dependencies (Always Required)

**langfuse** (>= 4.0.0)
- Purpose: Connect to Langfuse API and fetch traces
- Used by: Main script for trace retrieval and processing
- License: MIT

**requests** (>= 2.31.0)
- Purpose: Make HTTP requests to Langfuse v2 REST API
- Used by: `fetch_traces_from_langfuse()` function
- License: Apache 2.0

### Optional Dependencies

**openai** (>= 1.0.0)
- Purpose: LLM-as-judge evaluation (Layer 4)
- Used by: `Layer4_LLMJudge` class
- When needed: Only if `--enable-llm-judge` flag is used
- Cost: Paid (uses OpenAI API credits)
- License: MIT

**python-dotenv** (>= 1.0.0)
- Purpose: Load environment variables from `.env` file
- Used by: Script initialization
- When needed: Local development only
- Note: Not required in CI/CD (GitHub Actions sets env vars directly)
- License: BSD

### Development Dependencies (Optional)

**pytest** (>= 7.0.0)
- Purpose: Run unit tests
- Usage: `pytest test_*.py --alluredir=allure-results -v`

**pytest-cov** (>= 4.0.0)
- Purpose: Measure code coverage
- Usage: `pytest --cov=hallucinationmonitor`

**allure-pytest** (>= 2.13.0)
- Purpose: Generate Allure test reports
- Usage: `pytest --alluredir=allure-results`
- View: `allure serve allure-results`

**black** (>= 23.0.0)
- Purpose: Format Python code
- Usage: `black hallucinationmonitor.py`

**flake8** (>= 6.0.0)
- Purpose: Lint Python code
- Usage: `flake8 hallucinationmonitor.py`

**mypy** (>= 1.0.0)
- Purpose: Type checking
- Usage: `mypy hallucinationmonitor.py`

## Version Pinning Strategy

We use **minimum version constraints** (`>=`) rather than exact versions (`==`) to:

1. **Allow security updates**: Automatically get patch releases
2. **Reduce conflicts**: Compatible with other projects' dependencies
3. **Stay current**: Benefit from bug fixes and improvements

**When to use exact versions:**
- If you encounter breaking changes in a dependency
- For production environments requiring strict reproducibility

Example of exact pinning:
```bash
# Generate exact versions
pip freeze > requirements-lock.txt

# Install exact versions
pip install -r requirements-lock.txt
```

## Updating Dependencies

### Check for Updates

```bash
pip list --outdated
```

### Update All Dependencies

```bash
pip install --upgrade -r requirements.txt
```

### Update Specific Dependency

```bash
pip install --upgrade langfuse
pip freeze | grep langfuse  # Check new version
```

### Test After Updates

```bash
python hallucinationmonitor.py --hours 1
```

## Troubleshooting

### "ModuleNotFoundError: No module named 'langfuse'"

**Solution:**
```bash
pip install -r requirements.txt
```

### "ImportError: cannot import name 'load_dotenv'"

**Solution:**
```bash
pip install python-dotenv
```

**Note:** This is optional. The script will work without it in CI/CD.

### Version Conflicts

**Solution:**
```bash
# Create clean virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### GitHub Actions Failing on Install

**Check:**
1. Verify `requirements.txt` is in repository root
2. Check workflow uses correct path: `pip install -r requirements.txt`
3. Ensure Python version matches (3.11+)

## Best Practices

1. **Always use virtual environments**
   ```bash
   python -m venv venv
   source venv/bin/activate
   ```

2. **Keep requirements.txt minimal**
   - Only include direct dependencies
   - Let pip resolve transitive dependencies

3. **Document optional dependencies**
   - Use comments to explain when each is needed
   - Separate production from development dependencies

4. **Test dependency updates**
   - Run full test suite after updates
   - Check for deprecation warnings
   - Verify in staging before production

5. **Regular maintenance**
   - Review dependencies quarterly
   - Update for security patches
   - Remove unused dependencies

## References

- [pip documentation](https://pip.pypa.io/en/stable/)
- [Langfuse Python SDK](https://github.com/langfuse/langfuse-python)
- [OpenAI Python SDK](https://github.com/openai/openai-python)
- [python-dotenv](https://github.com/theskumar/python-dotenv)
