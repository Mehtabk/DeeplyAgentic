# Human-gate demo (ADR-006)

Model resistance to injection is luck; the gate is security.

A scripted "weak model" (no LLM, no network, stdlib only) obeys an instruction
injected into a tool result and calls a write tool.

- BEFORE (no gate): tickets created 0 -> 1.
- AFTER (code-level approval gate, default deny, audit log): same model, tickets created stays 0, and the audit log records the denied attempt.

Run:

    python3 -m unittest -v
    python3 human_gate_demo.py

Scope: a toy that shows where control lives. It says nothing about how any real
model behaves. See `agent-decisions/006-grounding-is-tool-design-safety-is-a-gate.md`.
