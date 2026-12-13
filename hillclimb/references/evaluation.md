# Evaluation

Choose the cheapest method that represents the user's actual goal. If no trustworthy evaluator exists, establish one with the user before searching.

## Numeric

For latency, cost, recall or similar measurements, keep units and workload fixed. Interleave comparable trials, control warmup and concurrency, and repeat until variation is understood. Use the requested statistic. For example, measure end-to-end p95 on the same trace, enforce identical result hashes and count dropped requests. Faster by skipping work fails the gate. For multiple goals, constrain secondary metrics or agree on a tradeoff first.

## Rubric

For prompts, skills or generated artifacts, fix representative cases, scoring anchors, weights and mandatory criteria. Split development, repeatable validation and untouched confirmation cases before edits. Keep grading keys and confirmation examples away from the optimizer. Blind labels and use consistent graders. Check agreement on examples. For instance, score support replies for factual accuracy and completeness with a mandatory privacy gate. Record a fixed aggregate in max mode. Recheck per-category regressions. Never tune on the final holdout.

## Pairwise

For designs or writing, compare the contender against the current winner on matched cases with anonymous labels and balanced ordering. Decide the minimum evidence and margin before seeing results. Obtain authorized independent judgments or user preferences. Never invent votes. Score (wins - losses) / total including ties. Mark inconclusive comparisons as failed gates. Margins against different opponents cannot be ranked globally. Confirm the finalist directly against the original on fresh cases.

## Cheap proxies

Adapted from [DuoDiscover](https://arxiv.org/html/2610.17184v1). Skip setup if the full check is cheap or too few trials remain. Examples include a hot loop for end-to-end latency or a stratified development subset for retrieval quality.

1. Give each proxy definition a unique version. Orient scores in the same direction as the real metric. Measure both on distinct candidate states, including losing ones. Include the baseline when possible. Keep the workload constant within a version.
2. The ledger reports provisional until six passing paired observations. It compares all pairs separated by more than the real noise floor. Concordant pairs count +1, reversed pairs -1, proxy ties zero. Divide by the number of resolved pairs. Require at least 0.5 and diverse evidence before relying on the ordering. Avoid repeated states or a single outlier dominating the evidence.
3. Check after each full measurement. Sample occasional predicted losers to detect bias. Retire an invalid version immediately, even if it later appears to recover. Investigate what it missed, rebuild under a new version or switch to direct evaluation. Never pool versions. Pairwise comparisons use direct judgments.
