# Changelog

## [2.0.0] - 2024-12-15

### Added
- **Allure Test Reports**: Professional HTML reports with charts, trends, and analytics
- **Email Notifications**: Automated stakeholder notifications after each test run
- **GitHub Pages Deployment**: Reports automatically published to permanent URLs
- **Historical Tracking**: Trend analysis across last 20 test runs
- **Comprehensive Test Suite**: Layer-specific tests with pytest markers
- **Multi-turn Trace Support**: Proper handling of conversational traces

### Fixed
- **GitHub Actions Protocol Error**: Fixed `httpx.UnsupportedProtocol` error
  - Added automatic protocol prefix handling (`https://`)
  - Accepts both `cloud.langfuse.com` and `https://cloud.langfuse.com`
  
- **Tool Detection Coverage**: Fixed missing tool detection
  - Added all 11+ agent tools (`backtest`, `screen`, `forex`, `options`, `futures`, `ensemble`, `general`)
  - Handles both simple (`backtest`) and prefixed (`tool:backtest`) variants
  - Checks both SPAN and TOOL type observations
  
- **Layer 2 Data Matching**: Enhanced number extraction and validation
  - 8 extraction patterns for financial data
  - Fuzzy matching with 1% tolerance
  - Significance filtering to avoid false positives

### Changed
- **GitHub Workflow**: Renamed to `hallucination-detection.yml` (from `hallucination-monitor.yml`)
- **Documentation**: Consolidated into focused guides (README.md, SETUP.md, ALLURE.md)
- **Dependencies**: Added development tools (pytest, allure-pytest, coverage)

---

## [1.0.0] - Initial Release


