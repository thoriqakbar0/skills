---
name: spec-step
description: Plan a spec one decision at a time. Track the roadmap and AEL locks.
---

# Spec step

## Resume from the project

Read the active branch, worktree changes, project instructions, spec and roadmap.
If the project uses AEL, run `ael map`, inspect relevant decisions and run
`ael contract <file>` before editing each tracked artifact. Follow the local
AEL skill and use `ael doc Decision` for the installed schema.

Find the last accepted decision and the next unresolved dependency. Distinguish
an explicit user choice from an assistant recommendation. Surface any conflict
between the repository and the conversation before relying on it.

Keep one roadmap in the existing spec or project roadmap. If neither exists,
start a small section in SPEC.md. Preserve numbering across sessions. For each
item track a stable ID, the question, state, dependencies and the observable
check that would prove it. Use open, proposed, locked, reopened or deferred.
Track implementation evidence separately. Include testing and migration where
the design changes behavior or stored data.

## Set criteria before options

Start with the decision ID, one question and a real scenario. Read the user's
priorities and locked constraints first. State the must-haves and the main
tradeoff in plain language. Reuse agreed criteria across related decisions.

For developer tools and APIs, include **agent experience**. Give each option
the same task and assume the coding agent has no chat history. Can it find
the contract, infer correct usage, recover from a diagnostic and verify the
change? Cite the types, examples or checks that help. Flag any hidden steps.

For developer tools and APIs, include **convention over configuration**.
Show what each option derives from existing declarations, what the developer
must specify and how to inspect or override a default. Check one exception.
Favor predictable defaults that remove repeated setup. Keep permissions,
external effects and ambiguous business choices explicit.

| Situation | Check before proceeding |
| --- | --- |
| Priorities are clear | State the criteria and continue in the same reply. |
| A missing priority could change the winner | Ask one question and wait. |
| The user asks to set criteria first | Agree on criteria before proposing. |
| Criteria change | Reassess every option against the revised criteria. |

Ask about a concrete outcome. For example, "Must a retry return the original
result even if the record has changed?" Skip questions answered by the spec.

## Discuss one decision

1. Give two or three genuinely different choices with stable letters. Use
   the same scenario and show the smallest call site or outcome for each.
2. Check every choice against the same criteria. Show a short comparison.
   Mark unmet requirements and unknowns. Verify uncertain platform claims.
   Separate native behavior from proposed SDK conveniences.
3. Recommend only an option that meets the must-haves. Explain the deciding
   tradeoff and what would change the choice. If none qualify, revise the
   options or propose the smallest check that resolves the uncertainty.
   Ask for one choice and stop. Keep the full roadmap out of routine replies.
4. A letter selects only the current option. Combine compatible choices when
   asked. Apply explicit qualifications. Answer side questions without changing
   state. If the mapping is unclear, restate the choice before locking.

## Record and verify

On acceptance, record the deciding criterion, behavior, example, edge cases
and a check with an expected outcome. Update the roadmap in place.
Keep tentative names, unchosen defaults and future steps open. Repeating a
lock must update the same entry. When asked to reopen, mark the decision and
affected dependents for review and preserve the history of the prior choice.

For AEL projects or an explicit AEL request, also record accepted architectural
choices in the project's KCL sources. Match the existing ID style. Reuse a
stable decision slug, link the roadmap ID, include rationale and valid governs
references, and mention only alternatives actually rejected. Inspect existing
bindings before changing a decision. A reopened proposal must not become a new
active AEL decision. Keep the last in-force contract until explicitly replaced
or withdrawn. For new AEL setup follow the project's onboarding instructions.

Run `ael check`, inspect the decision by ID, run `ael lock`, review the diff,
then run `ael check` again. Lockfiles can stay unchanged for design-only edits.
Never bypass acceptance or supply `--yes`. Report pending acceptance, missing
tools or failures accurately. Run relevant project checks, verify examples and
read back the saved state. Do not claim implementation from a design check.

Confirm the saved decision briefly, then present the next open question unless
the user asked to pause or save first. At a milestone recap locked choices,
remaining risks and the next step. On catch-up show the roadmap and resume
point. Keep commits, pushes, publication and diagram edits separately scoped.
