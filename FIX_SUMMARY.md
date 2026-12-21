# Fix Summary: Tool Detection Bug

## Problem Identified

The hallucination detection system was **failing to detect traces that used certain tools**, specifically:
- `backtest` - backtesting tool
- `screen` - stock screening tool  
- `forex` - forex analysis tool
- `options` - options analysis tool
- `futures` - futures analysis tool
- `ensemble` - portfolio ensemble tool
- `general` - general knowledge tool

Additionally, it wasn't detecting **module-prefixed tool calls** like:
- `tool:backtest`
- `backtester:parse_strategy`
- `yfinance:download_ohlcv`
- `vectorbt:run_backtest`

## Root Cause

In `_extract_tool_calls()` method (line 513), the code only recognized 5 tools:

```python
TOOL_NAMES = {'price', 'fundamentals', 'history', 'analyze', 'indicators'}
```

This caused traces like the one you provided (which used `tool:backtest`) to be incorrectly classified as **"no tools called"**, triggering false positive hallucination alerts.

## Impact

**Before the fix:**
- Legitimate backtest traces → flagged as hallucinations (Layer 1 failure)
- Screen/forex/options queries → flagged as hallucinations
- Any trace with module-prefixed tools → misclassified

**Example from your trace (Dec 14, 2026):**
- User asked for a backtest of an EMA strategy
- Agent correctly called `tool:backtest` 
- System said: "Financial data present but NO tools called" ❌

## Solution Implemented

### Changes Made

1. **Expanded tool keywords** to include all 11+ agent tools:
   ```python
   TOOL_KEYWORDS = {
       'price', 'indicators', 'analyze', 'fundamentals', 'history',
       'backtest', 'screen', 'forex', 'options', 'futures', 'ensemble', 'general',
       'yfinance', 'vectorbt', 'backtester'
   }
   ```

2. **Keyword-based matching** instead of exact name matching:
   - Now detects `tool:backtest`, `backtester:parse_strategy`, etc.
   - Uses substring matching for flexibility

3. **Added `is_tool_call()` helper function** for cleaner logic:
   - Checks observation type (TOOL or SPAN)
   - Matches any keyword in the observation name
   - Excludes GENERATION and CHAIN types

4. **Comprehensive test suite** (`test_tool_detection.py`):
   - Verifies all 6 tool types from your sample trace
   - Tests exclusion of non-tool observations
   - Confirms module-prefixed tools are detected

## Verification

```bash
$ python test_tool_detection.py
✅ All tests passed!

Tool names detected:
- tool:backtest ✓
- backtester:parse_strategy ✓
- yfinance:download_ohlcv ✓
- price ✓
- indicators ✓
- analyze ✓

Correctly excluded:
- gemini-generate (GENERATION type) ✓
- generate-response (CHAIN type) ✓
```

## Files Changed

1. **hallucinationmonitor.py** - Fixed tool detection logic
2. **CHANGELOG.md** - Documented the bug and fix
3. **test_tool_detection.py** - Added test suite (new file)

## Commits

```
7fbd615 - Improve: Use keyword-based tool detection with module prefixes
9e715eb - Fix: Expand tool detection to include all agent tools
```

## Expected Outcome

After this fix:
- ✅ Backtest traces will be correctly recognized as using tools
- ✅ Screen/forex/options/futures traces will be properly classified
- ✅ Module-prefixed tools (backtester:*, yfinance:*, etc.) will be detected
- ✅ False positive rate should decrease significantly
- ✅ Your December 14 trace example would now pass Layer 1 detection

## Next Steps

1. **Run the detection again** on the last 10 days with the fix deployed
2. **Compare results** - You should see fewer "no tools called" false positives
3. **Monitor** for any new tool types that might need to be added to TOOL_KEYWORDS
4. **Consider** adding tool name validation in your agent's instrumentation to ensure consistency

---

**Date:** December 21, 2026  
**Reporter:** User (tnrajesh)  
**Fixed by:** Kiro AI Assistant
