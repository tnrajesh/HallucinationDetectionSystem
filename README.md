# HallucinationDetectionSystem
Automatically detect when AI agent fabricates financial data instead of using real tool outputs. This system scans Langfuse traces every day to detect hallucination patterns and create Github issues when hallucinations are found.

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         PRODUCTION AI AGENT                                 │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │  User Query: "What's AAPL price and P/E ratio?"                     │   │
│  └────────────────────────────┬────────────────────────────────────────┘   │
│                                │                                             │
│  ┌─────────────────────────────▼────────────────────────────────────────┐   │
│  │  Agent Reasoning (LangGraph ReAct Loop)                             │   │
│  │  - Decide which tools to call                                       │   │
│  │  - Execute tool calls                                               │   │
│  │  - Generate final answer                                            │   │
│  └────────────────────────────┬────────────────────────────────────────┘   │
│                                │                                             │
│  ┌─────────────────────────────▼────────────────────────────────────────┐   │
│  │  @observe Decorators (LangFuse SDK)                                 │   │
│  │  - Capture every LLM call                                           │   │
│  │  - Log every tool call + output                                     │   │
│  │  - Record latency, tokens, errors                                   │   │
│  └────────────────────────────┬────────────────────────────────────────┘   │
└─────────────────────────────────┼───────────────────────────────────────────┘
                                  │
                                  │ Traces sent to LangFuse Cloud
                                  │
┌─────────────────────────────────▼───────────────────────────────────────────┐
│                         LANGFUSE CLOUD                                      │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │  Trace Storage                                                       │   │
│  │  ┌────────────────┬────────────────┬────────────────┐              │   │
│  │  │ Trace ID       │ trace-abc123   │                │              │   │
│  │  │ Timestamp      │ 2024-01-16     │                │              │   │
│  │  │ Input          │ "What's AAPL.."│                │              │   │
│  │  │ Output         │ "AAPL is $175."│                │              │   │
│  │  │ Observations   │ [tool calls]   │                │              │   │
│  │  │ Latency        │ 2.3s           │                │              │   │
│  │  └────────────────┴────────────────┴────────────────┘              │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
│                                                                             │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │  API Endpoints                                                       │   │
│  │  - GET /traces (fetch recent traces)                                │   │
│  │  - GET /trace/{id} (fetch specific trace)                           │   │
│  │  - POST /scores (submit evaluation scores)                          │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
└─────────────────────────────────┬───────────────────────────────────────────┘
                                  │
                                  │ Fetched every 6 hours by monitor
                                  │
┌─────────────────────────────────▼───────────────────────────────────────────┐
│                    HALLUCINATION MONITOR (GitHub Actions)                   │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │  Trigger: Scheduled (cron: 0 */6 * * *)                            │   │
│  │  - 00:00 UTC                                                        │   │
│  │  - 06:00 UTC                                                        │   │
│  │  - 12:00 UTC                                                        │   │
│  │  - 18:00 UTC                                                        │   │
│  └─────────────────────────────┬────────────────────────────────────────┘   │
│                                │                                             │
│  ┌─────────────────────────────▼────────────────────────────────────────┐   │
│  │  Step 1: Fetch Traces                                               │   │
│  │  - Connect to LangFuse API                                          │   │
│  │  - Fetch all traces from last 6 hours                               │   │
│  │  - Parse trace JSON → Python objects                                │   │
│  └────────────────────────────┬────────────────────────────────────────┘   │
│                                │                                             │
│  ┌─────────────────────────────▼────────────────────────────────────────┐   │
│  │  Step 2: Extract Data                                               │   │
│  │  FOR each trace:                                                    │   │
│  │    - final_answer = last generation output                          │   │
│  │    - tool_calls = all SPAN observations                             │   │
│  │    - tickers_in_answer = regex extract                              │   │
│  │    - tickers_in_tools = from tool inputs/outputs                    │   │
│  └────────────────────────────┬────────────────────────────────────────┘   │
│                                │                                             │
│  ┌─────────────────────────────▼────────────────────────────────────────┐   │
│  │  Step 3: Pattern Detection                                          │   │
│  │  FOR each trace:                                                    │   │
│  │    has_financial_data = regex check for:                            │   │
│  │      - Prices: $175.50                                              │   │
│  │      - Percentages: 28.5%                                           │   │
│  │      - P/E ratios: P/E: 28.5                                        │   │
│  │      - Revenue: revenue $391B                                       │   │
│  │      - Market cap: market cap $3.2T                                 │   │
│  │                                                                      │   │
│  │    IF has_financial_data AND len(tool_calls) == 0:                 │   │
│  │      → HALLUCINATION DETECTED (Pattern 1)                           │   │
│  │                                                                      │   │
│  │    IF tickers_in_answer != tickers_in_tools:                       │   │
│  │      → HALLUCINATION DETECTED (Pattern 2)                           │   │
│  └────────────────────────────┬────────────────────────────────────────┘   │
│                                │                                             │
│  ┌─────────────────────────────▼────────────────────────────────────────┐   │
│  │  Step 4: Generate Report                                            │   │
│  │  - Total traces analyzed: 15                                        │   │
│  │  - Hallucinations detected: 2                                       │   │
│  │  - Hallucination rate: 13.33%                                       │   │
│  │  - Details for each issue:                                          │   │
│  │    * Trace ID + LangFuse link                                       │   │
│  │    * Final answer (truncated)                                       │   │
│  │    * Tool calls made                                                │   │
│  │    * Tickers comparison                                             │   │
│  │    * Specific issues detected                                       │   │
│  └────────────────────────────┬────────────────────────────────────────┘   │
│                                │                                             │
│  ┌─────────────────────────────▼────────────────────────────────────────┐   │
│  │  Step 5: Alert Pipeline                                             │   │
│  │  IF hallucinations detected:                                        │   │
│  │    - Upload report as artifact                                      │   │
│  │    - Create GitHub issue with:                                      │   │
│  │      * Title: "⚠️ Hallucination Detected: 2 traces"                │   │
│  │      * Body: Full report + LangFuse links                           │   │
│  │      * Labels: ['hallucination', 'urgent', 'ai-quality']           │   │
│  │    - Exit code 1 (fail CI/CD)                                       │   │
│  │  ELSE:                                                              │   │
│  │    - Upload report (no issues)                                      │   │
│  │    - Exit code 0 (pass)                                             │   │
│  └────────────────────────────────────────────────────────────────────┘   │
└─────────────────────────────────┬───────────────────────────────────────────┘
                                  │
                                  │ Issue created
                                  │
┌─────────────────────────────────▼───────────────────────────────────────────┐
│                         GITHUB ISSUE                                        │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │  Title: ⚠️ Hallucination Detected: 2 traces in last 6 hours         │   │
│  │  Labels: hallucination, urgent, ai-quality                          │   │
│  │  Assigned: @team-ai-quality                                         │   │
│  │                                                                      │   │
│  │  Body:                                                              │   │
│  │  - Detection time                                                   │   │
│  │  - Hallucination count                                              │   │
│  │  - Quick links to each trace in LangFuse                            │   │
│  │  - Full report with details                                         │   │
│  │  - Action required checklist                                        │   │
│  └─────────────────────────────┬────────────────────────────────────────┘   │
└─────────────────────────────────┼───────────────────────────────────────────┘
                                  │
                                  │ Engineer responds
                                  │
┌─────────────────────────────────▼───────────────────────────────────────────┐
│                         FIX PIPELINE                                        │
│  ┌─────────────────────────────────────────────────────────────────────┐   │
│  │  1. Review Traces (2 min)                                           │   │
│  │     - Click LangFuse links                                          │   │
│  │     - Check: tool called? output present? prompt clear?             │   │
│  └────────────────────────────┬────────────────────────────────────────┘   │
│                                │                                             │
│  ┌─────────────────────────────▼────────────────────────────────────────┐   │
│  │  2. Root Cause Analysis (5 min)                                     │   │
│  │     - No tool calls → routing issue                                 │   │
│  │     - Tool ignored → prompt issue                                   │   │
│  │     - Wrong tool → description issue                                │   │
│  │     - Partial data → validation issue                               │   │
│  └────────────────────────────┬────────────────────────────────────────┘   │
│                                │                                             │
│  ┌─────────────────────────────▼────────────────────────────────────────┐   │
│  │  3. Implement Fix (10-30 min)                                       │   │
│  │     ┌──────────────────────────────────────────────────┐           │   │
│  │     │ Prompt Engineering Fix:                          │           │   │
│  │     │ "CRITICAL: NEVER provide prices from memory.     │           │   │
│  │     │  ALWAYS call price() tool for specific data."    │           │   │
│  │     └──────────────────────────────────────────────────┘           │   │
│  │     ┌──────────────────────────────────────────────────┐           │   │
│  │     │ Code Validation Fix:                             │           │   │
│  │     │ if has_data and not tool_calls:                  │           │   │
│  │     │   raise ValidationError("Use tools!")            │           │   │
│  │     └──────────────────────────────────────────────────┘           │   │
│  │     ┌──────────────────────────────────────────────────┐           │   │
│  │     │ Routing Fix:                                     │           │   │
│  │     │ if "price" in query.lower():                     │           │   │
│  │     │   force_call_price_tool()                        │           │   │
│  │     └──────────────────────────────────────────────────┘           │   │
│  └────────────────────────────┬────────────────────────────────────────┘   │
│                                │                                             │
│  ┌─────────────────────────────▼────────────────────────────────────────┐   │
│  │  4. Add Regression Test (5 min)                                     │   │
│  │     def test_no_price_hallucination():                              │   │
│  │       response = agent.run("What's AAPL price?")                    │   │
│  │       assert "price" in response.tool_calls                         │   │
│  │       assert response.tool_output in response.answer                │   │
│  └────────────────────────────┬────────────────────────────────────────┘   │
│                                │                                             │
│  ┌─────────────────────────────▼────────────────────────────────────────┐   │
│  │  5. Verify Fix (2 min)                                              │   │
│  │     - Re-run monitor on affected trace ID                           │   │
│  │     - Run regression test suite                                     │   │
│  │     - Deploy to staging → production                                │   │
│  └────────────────────────────┬────────────────────────────────────────┘   │
│                                │                                             │
│  ┌─────────────────────────────▼────────────────────────────────────────┐   │
│  │  6. Close Issue                                                     │   │
│  │     Comment: "Fixed in commit abc123"                               │   │
│  │     - Root cause: LLM not calling tools                             │   │
│  │     - Fix: Updated prompt + validation                              │   │
│  │     - Verification: Monitor pass ✅, Tests pass ✅                  │   │
│  └─────────────────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────────────────┘
```

---

