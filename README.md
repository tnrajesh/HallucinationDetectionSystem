# Hallucination Detection System
Automatically detect when AI agent fabricates financial data instead of using real tool outputs. This system scans Langfuse traces every 6 hours to detect hallucination patterns and create Github issues when hallucinations are found.

## Architecture:
The system has three layers:

1. Instrumentation: LangFuse SDK decorators capture every agent interaction - inputs, tool calls, outputs, latency
2. Detection: A Python script runs every 6 hours via GitHub Actions, fetches recent traces from LangFuse API, and uses pattern matching to detect hallucinations
3. Alerting: When hallucinations are detected, the system creates a GitHub issue with trace links, full report, and action checklist

## Detection Logic: 
There are two defined key patterns:
  Pattern 1: If the agent output contains financial data (prices, P/E ratios) but made zero tool calls, it's fabricated
  Pattern 2: If the agent mentions tickers that weren't queried via tools, those data points are fabricated

## Impact:
We reduced hallucination rate from 15% in initial deployment to under 2% in production. The 6-hour detection window means we catch issues fast - average time from detection to fix is under 24 hours.

## Technical Stack: 
LangFuse for observability, Python with regex for pattern matching, GitHub Actions for CI/CD automation, and GitHub Issues for alert management.
