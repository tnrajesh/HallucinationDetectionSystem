# Hallucination Detection System

Catches AI agents making up financial data instead of using real tools.

## The Problem

Our Langfuse-instrumented financial agent was giving confident answers like "AAPL is trading at $175.50" without calling any price APIs. It was hallucinating from training data. This system detects that.

## How It Works

5 detection layers (like security cameras checking each other):

1. **Tool Check**: "Did you cite numbers without calling tools?"
2. **Data Match**: "Do your numbers appear in the tool outputs?"
3. **Semantic Check**: "Does your answer match what the tools said?"
4. **LLM Judge** (optional): GPT-4 reads everything and gives a verdict
5. **Fact Check**: "Are your prices within 1% of tool data?"

## Quick Start

```bash
pip install -r requirements.txt
cp .env.example .env  # add your keys
python hallucinationmonitor.py
```

Analyzes last 24 hours by default.

## Real Output

```
Total Traces: 61
Hallucinations Detected: 3 (4.92%)
  CRITICAL: 1  ← Four layers flagged this
  HIGH: 1      ← Three layers flagged
  LOW: 1       ← One layer flagged
```

## GitHub Actions

Runs daily at 9 AM UTC. Add these secrets:
- `LANGFUSE_PUBLIC_KEY`
- `LANGFUSE_SECRET_KEY`  
- `LANGFUSE_HOST` (e.g., `https://cloud.langfuse.com` or just `cloud.langfuse.com`)
- `OPENAI_API_KEY` (optional, for Layer 4)

**Note**: The script automatically adds `https://` to `LANGFUSE_HOST` if it's missing, so you can set it as either `cloud.langfuse.com` or `https://cloud.langfuse.com`.

## Known Issues

- Layer 3 semantic similarity is finicky (tweaking threshold)
- LLM judge costs ~$0.02/trace (why it's optional)
- **Multi-turn limitation**: Layer 1 checks if ANY tools were called in the entire conversation. If turn 1 uses tools but turn 2 hallucinates, Layer 1 won't flag it (but Layer 2 data matching will). Could be more precise by analyzing per-turn.
- v2 API migration was painful (Langfuse deprecated v3 in Nov 2026)

## Troubleshooting

### "Request URL is missing an 'http://' or 'https://' protocol"

This happens when `LANGFUSE_HOST` environment variable is set without a protocol prefix. The script now automatically adds `https://` if missing, but you can also fix it by setting the full URL:

```bash
# In GitHub Secrets or .env
LANGFUSE_HOST=https://cloud.langfuse.com  # ✓ Correct
# or
LANGFUSE_HOST=cloud.langfuse.com          # ✓ Also works now (auto-fixed)
```

### "Authentication error: Langfuse client initialized without valid credentials"

Make sure all three environment variables are set:
- `LANGFUSE_PUBLIC_KEY`
- `LANGFUSE_SECRET_KEY`
- `LANGFUSE_HOST`

### No traces found

- Check the `--hours` parameter (default: 24)
- Verify traces exist in Langfuse dashboard
- Ensure your agent is properly instrumented with Langfuse

## Why These Layers?

Tried using just LLM-as-judge initially but it was:
1. Expensive ($20/day for 1000 traces)
2. Sometimes wrong (GPT-4 isn't perfect)
3. Slow (30s for 100 traces)

Cheap layers (1-3, 5) catch 90% of hallucinations. LLM judge is a tiebreaker.

## TODO

- [ ] Add trace caching (processing same trace multiple times)
- [ ] Support for conversation threads (not just single Q&A)
- [ ] Better Layer 2 fuzzy number matching
- [ ] Webhook notifications for CRITICAL hallucinations
- [ ] Cost tracking dashboard

## Development

```bash
pip install -r requirements-dev.txt
pytest  # (tests coming soon)
```

Built for a production trading system. We catch ~5-10 hallucinations per day across 1000+ traces.

## License

MIT
