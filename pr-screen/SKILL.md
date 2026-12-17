---
name: pr-screen
description: >-
  Screen bug-fix pull requests for multimodal coding tasks. Judge repair difficulty
  and whether a solver needs the screenshot or recording.
  Use for pr-screen, ranking PRs with the difficulty rubric, or comparing solver trials
  with and without media.
---

# Screen a bug fix for a multimodal coding task

**If the solver already knew the affected component, what could they still get wrong?**

Separate finding the code, diagnosing the fault and repairing it. For a shortlist or rubric,
rank leads from the available evidence and recommend the cheapest next check. Run solver
trials when the user requests screening checks or a comparison.

## Establish the baseline

- Start with a merged bug fix or a supplied task seed. Record the source, full base
  commit and reference repair. Check for follow-up fixes, duplicate tasks and permission
  to redistribute the code and media. Flag any missing evidence.
- Reproduce the reported symptom at the base commit. Use a disposable checkout and
  follow any project-specific eligibility and media rules.
- Give solvers only the prompt, pinned repo and, in the media condition, the supplied
  screenshot or recording. Keep the reference fix, grading tests, history and research
  notes outside their workspace. Check filenames and metadata for accidental hints.
- Keep screening separate from publishing a task or launching a hosted evaluation.
  Follow the project's approval rules for external actions.

## Rank candidates before full trials

Describe one ordinary interaction. Point to the decisive frame, region or change between
frames. State what must remain true after each relevant action. Predict the simplest plausible
repair and the next user action that might expose a flaw. Do this before reading the
upstream diff when possible. Vary an input or interaction history within the same defect.

Give one observation or test result per rating. Mark missing evidence **Unknown**.
Keep predictions separate from measured outcomes. Do not sum the ratings.

| Dimension | 0 · Weak | 1 · Promising | 2 · Strong |
| --- | --- | --- | --- |
| Diagnosis | Cause is obvious | Several causes fit | Evidence separates competing causes |
| State dependency | Input alone suffices | One state triggers it | Prior actions change the right outcome |
| Repair complexity | One obvious edit works | Behaviors interact | Competing requirements must hold |
| Partial fixes | Simple fix passes all | Predicted flaw untested | Fix clears symptom but fails next action |
| Media necessity | Text and repo suffice | Identifies component | Reveals decisive state or timing |
| Generalization | One example suffices | Nearby inputs matter | Different cases require a shared rule |
| Testability | Internal details | Public check | Partial fixes fail, valid alternatives pass |

Prioritize strong media evidence and testability plus a strong signal in diagnosis, state
dependency or repair complexity. Rank by the hardest remaining decision. Rate partial fixes
against the predicted repair. If it passes every relevant case, lower the priority.
Patch length, file count and failed mutations alone cannot establish difficulty.

Investigate unknowns with a targeted check. Prefer a screenshot when one frame shows
the whole bug. Use video when order or timing reveals the failure. Move on if the media
adds nothing. Keep prompts natural and media legible. Avoid bundling unrelated defects.

## Verify the grader separately

Replay the same action through the real entry point on the starter and reference.
Confirm the starter fails and the reference passes. Map each assertion to a visible
clue or public contract. Check the symptom, a nearby case and behavior to preserve.

Try a symptom-only repair or remove a meaningful part of the reference fix. Identify
the observable failure that remains. Try a simpler or structurally different correct
implementation when available. If a valid repair fails or a broken one passes, compare
the harness with the real app, correct the grader and replay affected patches without
weakening coverage. Exclude grader errors from difficulty judgments.

For example, a patch that always retains a selection can preserve the highlight during
a redraw while copying the wrong text after a window switch. Check what each window
copies. Accept any implementation that preserves the required behavior.

## Run the comparison

Use the project's configured solver and runner. Check setup and credentials with one
pilot. Count it toward its condition if the inputs and settings match. Keep the solver,
effort and time budget consistent. Separate cached runs by solver and task revision.

Freeze the prompt, media and verifier. Run four independent trials with media and two
without on clean copies of the same base. Only media references may differ between
prompts. Apply the same behavior checks to every patch. Track infrastructure failures
separately and replace invalid trials before interpreting counts.

## Interpret the evidence

Use the project's thresholds when available. For a small exploratory screen, aim for
**1–2 solves out of 4 with media and 0 out of 2 without**. Treat this as a preliminary signal.

- Inspect any text-only solve for clues that gave the bug away. Verify successful media
  trials used the decisive observation.
- With 3–4 media solves, deprioritize the lead. With 0, investigate visibility, scope,
  setup and grader fairness before drawing a conclusion.
- Within the target range, recommend advancing when the media mattered and at least
  one failure reflects a missed clue, wrong diagnosis or incomplete repair of the shown
  behavior. Separate unrelated mistakes, hidden requirements and infrastructure failures.

Lead with the decision and strongest evidence. Give the pinned commit, prompt and media
revision, ratings, simplest repair, any counterexample and next action. Report valid
counts and explain each failure. Mark unrun checks explicitly.
