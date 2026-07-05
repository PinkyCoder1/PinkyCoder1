# Simple Agent

A minimal Python agent to verify your environment is set up correctly before you build something bigger.

No API keys required — it uses built-in tools and simple routing logic.

## Quick start

```bash
# Install test dependencies
pip install -r requirements.txt

# Health check (should print "pong — agent is healthy")
python3 main.py --check

# Try the built-in tools
python3 main.py ping
python3 main.py time
python3 main.py "calc 10 / 2"
python3 main.py "echo hello"
```

## Run tests

```bash
pytest -q
```

## What the agent can do

| Command | Example | What happens |
|---------|---------|--------------|
| Health check | `ping` | Confirms the agent is running |
| Time | `time` | Returns the current UTC time |
| Calculator | `calc 2 + 3 * 4` | Evaluates basic math safely |
| Echo | `echo hello` | Repeats your text back |

## Project layout

```
agent/
  simple_agent.py   # Core agent logic and tools
main.py             # CLI entry point
tests/
  test_agent.py     # Smoke tests
```

## Next steps

Once this passes locally and in CI, you have a working baseline. You can extend `SimpleAgent` with new tools, plug in an LLM, or swap the router for something more capable.

---

*Originally a GitHub profile README — now also a starter coding project.*
