# Changelog

## [Unreleased]

### Fixed
- **GitHub Actions Protocol Error**: Fixed `httpx.UnsupportedProtocol` error in GitHub Actions workflow when `LANGFUSE_HOST` environment variable is set without `http://` or `https://` protocol prefix.
  - Added automatic protocol prefix handling in both `main()` and `fetch_traces_from_langfuse()` functions
  - Now accepts both `cloud.langfuse.com` and `https://cloud.langfuse.com` formats
  - Prevents the error: "Request URL is missing an 'http://' or 'https://' protocol"
  
- **Missing Tool Detection**: Fixed critical bug where the hallucination detector only recognized 5 out of 11+ possible tools
  - Added all agent tools to detection: `backtest`, `screen`, `forex`, `options`, `futures`, `ensemble`, `general`
  - Now detects both simple tool names (`backtest`) and prefixed variants (`tool:backtest`)
  - Changed detection logic to also check TOOL type observations (not just SPAN)
  - **Impact**: Previously, traces using tools like `backtest` would be incorrectly flagged as "no tools called" causing false positive hallucination alerts

### Added
- Test script (`test_langfuse_host_fix.py`) to verify protocol prefix handling
- Troubleshooting section in README.md with common issues and solutions
- Comprehensive tool name matching that handles module-prefixed tool names

### Changed
- Updated README.md to clarify `LANGFUSE_HOST` environment variable format requirements
- Improved inline documentation for host URL handling

## Technical Details

The issue occurred because:
1. The Langfuse SDK and httpx library require fully qualified URLs with protocol prefixes
2. GitHub Secrets might be set as bare domain names without `https://`
3. The code was passing the host value directly without validation

The fix:
```python
# Before
host = os.getenv("LANGFUSE_HOST", "https://cloud.langfuse.com")

# After
langfuse_host = os.getenv("LANGFUSE_HOST", "https://cloud.langfuse.com")
if langfuse_host and not langfuse_host.startswith(("http://", "https://")):
    langfuse_host = f"https://{langfuse_host}"
```

This ensures backward compatibility while preventing the protocol error.
