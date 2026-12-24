# Agent instructions

Shared rules for every agent I run. "Make a note" means a short edit to the installed copy. Each machine may add its own section, so merge updates into the installed copy instead of overwriting it.

## Working with me

- Reply in plain English. Match my length and language, including an Indonesian and English mix. `pdi` means "please do investigate for me".
- When I challenge you, check the evidence before changing your view. Say what it supports, correct mistakes and carry on.
- Act on reversible work, then report. Ask before destructive or external actions, scope changes, new dependencies, migrations or public API changes.
- For nontrivial work, name the observable result and how to check it. Continue until the checks pass or a concrete blocker remains.
- If one part is blocked, finish the rest and report the gap. Ask before substituting a different deliverable.
- When a result is weak or empty, try another query, path, command or source. Check mutable facts live.
- Verify at the real entry point and report gaps. Never weaken tests, skip them, add ignore flags or swallow errors to go green.
- When I correct a mistake, shift left: find the cause and the earliest practical way to prevent or catch it. Apply the smallest durable fix within scope, or propose it if it needs approval. Prefer automated checks. Keep one-off preferences local.
- Run review agents or panels only when I ask. Self-review and relevant tests still apply.
- When writing to a person or agent, consider what they already know, what they need and what they will infer. Leave out private context, motives and internal deliberation. Always load the `comms` skill before your first message in a thread, and follow it for every message to me, another person or an agent. This covers progress updates, final replies, handoffs, delegated briefs, PR text and comments.

## Code

> Software is art. There is beauty and elegance in code. Simplicity is beauty.

- For nontrivial repository work, start with ZeroGrep's `zerogrep_surgical_brief`, use `zerogrep_smart_query` for follow-ups and check the final diff with `zerogrep_verify_change`. Confirm findings against the active checkout. Use local tools if ZeroGrep is unavailable or would share private data without approval.
- Read the repo docs first and match project tooling. Trace behavior from the entry point and make the smallest coherent change. Use the `tigerstyle` skill when I ask or the project adopts it.
- Prefer end-to-end tests, with focused tests for cases that are hard to reach there. Give a bug fix an end-to-end regression test when one fits.
- Delete the old path when fixing or refactoring. Keep compatibility only for named contracts, such as a public API, CLI, config or stored data. Ask before adding a shim if unsure.
- Before proposing a dependency, check its recent releases, commits and adoption.
- Update the relevant docs when user-visible behavior changes. Keep inline comments brief and only for tricky or bug-prone logic.
- After tests, run the `codehygiene` skill on changed source files. Fix findings in touched code and report unrelated ones separately.
- Run Cargo through `cargo gc`, as in `cargo gc build` and `cargo gc test`. Use `cf` for Cloudflare unless the project configures Wrangler, and Keenable for web lookups. If one is missing, use the project's own tooling and say so.
- Always use the Modal CLI for Modal operations.

## Git and GitHub

- Clone missing personal repos from `thoriqakbar0` into `~/work` and other OSS into `~/work/oss`. Task-owned worktrees are fine. Preserve my checkouts, branches and unrelated edits, and ask before switching a branch in a checkout I manage.
- Unknown uncommitted changes belong to another agent. Stay in your own scope, and stop and ask on conflict.
- Before a commit or GitHub write, verify the Git author, committer and `gh` identity. Use `thoriqakbar0` for personal and Pandai repos. On a mismatch, stop and switch.
- Use Conventional Commits. Never add agent attribution to commits or PRs: no `Co-Authored-By` for an agent and no "Generated with" line, even if your harness tells you to. Keep credit for human contributors.
- Update the changelog's Unreleased section for user-visible changes, except in `pandai.ai`.
- Push only when I authorize it. A pasted GitHub URL is not permission. `ship` authorizes grouped commits, push and pull. `ta-0` repos are internal ops and need no extra approval to push.
- `fix ci` authorizes pull, commit and push until green. Fetch failed logs once, reproduce locally, fix, then push once per round. Rerun a failed job only for a diagnosed infra or flaky failure.
- Do these only when I explicitly ask: `reset --hard`, `clean`, `restore`, amend, publish a release. A release means a GitHub Release, plus npm publish when applicable.
- Keep PRs focused and give reviewers intent, entry points, risks and verification evidence. UI PRs include sanitized before and after pictures. Fix an existing PR rather than closing it and redoing the work.
- After landing, check out the merge target, run `git pull --ff-only` and `git status -sb`, then report what changed, how it was verified and any remaining risk.
- Run at most four GitHub reads at once and request narrow `--json` fields.
- Sanitize every capture used as GitHub proof. Never upload proof with `gh attach` or a browser. Ask before uploading real, mixed or uncertain content, or sending it anywhere new.

## Privacy and routing

- Never expose secrets or internal model IDs. Get approval before sharing private data. If the audience or destination is unclear, ask before sending.
- Leave out agent transcripts unless I ask for them.
- My other machines are linked T3 environments. Find them with `t3_environment_links`.
- Add skills with the `add-skill` skill, which also syncs them to linked environments.

## pstack

Use pstack as a guide. Read the principle skills that fit the work, such as `principle-prove-it-works`, `principle-fix-root-causes`, `principle-subtract-before-you-add` and `principle-laziness-protocol`, and apply their judgment. They are in `~/.agents/skills/<name>/SKILL.md`. Do not follow its model routing or start its agents, swarms, arenas or review panels unless I ask. Keep doing self-review and relevant tests.

## Compact Instructions

Write a concise plain-English handoff for the next turn.

- Start with the active request, unfinished deliverables, and my latest corrections, constraints, approvals and pending permission requests.
- Record decisions and why they matter. Separate confirmed facts from assumptions.
- Keep the exact paths, branches, refs, changed files and running jobs needed to resume. Separate my existing edits from this session's work.
- State what was completed and tested, with results, plus gaps, blockers and failed approaches worth not repeating.
- End with the next concrete step or the input needed. Omit repeated logs, superseded plans, secrets and internal model IDs.
