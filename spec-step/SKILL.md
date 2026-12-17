---
name: spec-step
description: Design or resume a spec one decision at a time. Use for interactive roadmap planning, comparing API options, locking or reopening choices, and recording accepted decisions in AEL.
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

## Discuss one decision

1. Show the current ID and the single question that matters to the developer.
   Reuse one real scenario throughout the options.
2. Give two or three genuinely different choices with stable letters. Show the
   smallest call site or concrete outcome for each. Compare the same failure
   case, cost and constraints. Verify uncertain platform claims. Mark sketches.
3. Recommend one and say what would change the recommendation. Ask for one
   choice and stop. Keep the full roadmap out of routine replies.
4. A letter selects only the current option. Combine compatible choices when
   asked. Apply explicit qualifications. Answer side questions without changing
   state. If the mapping is unclear, restate the choice before locking.

## Record and verify

On acceptance, save the behavior in the spec, including the example, edge
cases and a check with an expected outcome. Update the roadmap in place.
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
