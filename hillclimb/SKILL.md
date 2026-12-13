---
name: hillclimb
description: Iteratively optimize a measurable outcome under a budget. Use for repeated experiments on software, prompts, agents, retrieval, designs, workflows or skills with numeric, rubric or pairwise feedback. Skip one-off fixes and open-ended brainstorming.
---

# Hillclimb

Find the best verified candidate within the user's constraints. Keep the original recoverable. A run can legitimately end with no improvement.

## Set up

1. Inspect the actual workload, current artifact, existing evaluations and local rules. Identify one primary metric, direction, target if given, hard constraints, allowed changes and budget. Resolve consequential ambiguity before optimizing. If the user gives no budget, start with up to five cheap local attempts. Respect time, cost and evaluation caps even when the target is unmet. Reserve enough for final verification.
2. Read [Evaluation](references/evaluation.md) for the selected method. Check that the evaluator distinguishes a known good case from a degraded one. Count completed work and errors. Establish repeatability and a minimum meaningful gain above noise. Freeze inputs, evaluator, scoring, environment, regression gates and stop conditions before searching. If the baseline fails a required gate, resolve that within scope or report the blocker.
3. Save a reproducible baseline and a private run directory outside the project. Follow [Ledger](references/ledger.md) to initialize the log. Keep patches or artifact snapshots by ID, with commands, evidence and the frozen settings. Preserve unrelated edits. Never weaken tests, expose private data or change the grading rules to count a win.

## Search

- Read the ledger before each attempt. Pick a mechanism supported by evidence. Predict what should change and what could regress. Start from the best confirmed artifact, isolate one change, and run the cheapest discriminating check.
- When full evaluations dominate cost, consider a tailored proxy per hypothesis family. Follow the fidelity checks in Evaluation. Screen cheaply, then spend full evaluations on promising variants and occasional counterexamples. A proxy cannot establish a win.
- Record every attempt, including failures. Promote only after a meaningful gain on the frozen real evaluation and all gates pass. Retain the previous winner on ties, uncertainty or failure. Discard only your own unsuccessful changes. If the evaluator breaks, pause and rebaseline under a new run before comparing again.
- After two unproductive attempts, inspect failure cases and try a different mechanism. Stop on the agreed target and minimum attempts, a budget limit, or when remaining hypotheses cannot justify their cost. Avoid a new attempt if it would consume the verification reserve.

## Parallel work

Only when authorized, give workers separate writable copies and distinct hypotheses with the same frozen contract. Follow local worktree rules. Share verified results and failed ideas. One coordinator owns the ledger and total budget. Serialize measurements that contend for resources. Re-evaluate stale candidates against the current winner before promotion. Test combined changes as fresh candidates.

## Finish

Reproduce the winner at the real entry point against the baseline. Use untouched confirmation data where applicable. If confirmation fails, report the discrepancy and keep the last independently verified version or baseline. Report baseline, final score, uncertainty, constraints, kept and rejected changes, provisional attempts, budget used, stop reason, reproduction command, ledger path and any verification gaps. Keep work local unless separately authorized.
