# Experiment ledger

Use Python 3.9+ and [climb.py](../scripts/climb.py) from the installed skill. One coordinator writes each JSONL file. Example commands assume the skill directory as working directory. Replace the illustrative values with real measurements.

```sh
run=$(mktemp -d "$HOME/hillclimb.XXXXXXXX")
log="$run/decision.jsonl"
python3 scripts/climb.py "$log" init min --limit 12 --noise 2 --score 110 --passed --note "p95 ms, evidence base.txt"
python3 scripts/climb.py "$log" add cache --parent base --proxy 12 --version loop1 --score 98 --passed --note "Reuse parsed records, cache.txt"
python3 scripts/climb.py "$log" status
```

- Use min or max for absolute scores and pair for signed margins with baseline zero. The pair status score is the winning margin in its last match. Noise is an absolute threshold in score units.
- Supply --passed only when applicable checks passed. Omit it on failure. Omit --score when no full evaluation ran. A passing screen without a full score stays provisional. To confirm later, log a new ID referencing the screen in --note. Both entries consume attempts. Reserve capacity accordingly.
- Include hypothesis, change, evidence path and reason in --note. Keep sensitive inputs out of logs. Record elapsed time, full evaluation count and spend alongside the log. The helper enforces the attempt cap and compares supplied scores. The agent runs tests, verifies evidence, manages other budgets and saves artifacts.
- On resume, verify the frozen settings and best artifact still match. Read the JSONL and status before continuing. Never overwrite an existing run. If Python is unavailable, maintain the same fields manually and use direct evaluation.
