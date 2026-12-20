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
- `LANGFUSE_HOST`
- `OPENAI_API_KEY` (optional, for Layer 4)

## Known Issues

- Layer 3 semantic similarity is finicky (tweaking threshold)
- LLM judge costs ~$0.02/trace (why it's optional)
- **Multi-turn limitation**: Layer 1 checks if ANY tools were called in the entire conversation. If turn 1 uses tools but turn 2 hallucinates, Layer 1 won't flag it (but Layer 2 data matching will). Could be more precise by analyzing per-turn.
- v2 API migration was painful (Langfuse deprecated v3 in Nov 2026)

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
