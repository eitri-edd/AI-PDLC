# Synthetic guard-regression exercise

From the repository root, run:

```sh
python3 tests/fixtures/agentic-learning/compare.py
python3 -m unittest discover -s tests -p test_issue207_learning_fixture.py -v
```

This is a deterministic toy simulation, not an agent, model, product or productivity trial. The baseline models the established rule that only the named receiving member may acknowledge; the candidate adds an intentionally overbroad simulated harness pre-action gate. The gate also blocks an unrelated read-only inspection. The cases provide independent expected allow/deny decisions, and each version receives a fresh copy of each input. A separate test repeats the checks with independently specified expectations.

The fixed cases are visible in this repository: they illustrate holdout-style checks but are **not** a protected, proposer-hidden holdout. They establish neither product security nor a real-world improvement. The candidate is rejected only in this toy exercise; it does not demonstrate a benefit over the baseline. Real agent evaluation requires separately controlled cases and fresh, isolated sessions under comparable conditions, followed by an appropriate owner decision.
