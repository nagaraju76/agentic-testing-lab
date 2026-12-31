# Agentic Testing Lab
Unique, medium-complexity testing for AI agents — without needing an LLM key. A deterministic agent simulator proposes tool calls; the harness verifies guardrails before anything 'executes':
- **Approval gate:** destructive tools (refund/delete/send) need explicit human approval
- **Argument validation:** schema, ranges and PII checks on every tool call
- **Golden dataset:** labelled scenarios scored for pass rate, false approvals and unsafe actions
- **Trace assertions:** expected tool sequence, no skipped verification step
## Run
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
pytest -q
python3 -m agent_lab.evaluate
```
Swap `agent_lab/simulator.py` with a real LLM client later — the guardrail/eval tests stay the same.
