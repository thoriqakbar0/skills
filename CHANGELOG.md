# Changelog

## Unreleased
- Restored the shared agent instructions for communication, coding, Git and privacy. They no longer require the Theory of Mind skill.
- Added Matt Pocock’s `writing-fragments`, `writing-beats`, `writing-shape`, and `writing-for-agents` skills.
- Added a line on beauty and simplicity in code to the shared `AGENTS.md`.
- Added the upstream `riff` skill for brainstorming original side projects. Thanks @muratcankoylan.
- Added a rule to `comms` to keep answers to simple questions short.
- Made the `comms` skill mandatory in the shared `AGENTS.md` for every message to a person or agent.
- Rewrote the shared `AGENTS.md` as shorter rules. pstack is now a guide only, with no model routing, and review agents run only on request.
- Changed `technical-documentation` to treat `AGENTS.md` as the main instruction file unless a project already uses another.
- Changed `distilled-sdk` and `harden` to commit locally and ask once before pushing or opening a pull request.
- Changed `orchestrate` to delegate only large, independent pieces and work directly otherwise.
- Added guidance to prevent repeat mistakes after a correction.
- Added `make-me-care` to review nonfiction openings. Thanks @thoriqakbar0.
- Added guidance on audience, privacy and fresh-agent reviews for drafts intended for others.
- Added convention over configuration to `spec-step` API comparisons.
- Added agent experience to `spec-step` comparisons for APIs and developer tools.
- Updated `spec-step` to establish criteria before comparing choices.
- Added `spec-step` for interactive specs, roadmaps and AEL decisions. Thanks @thoriqakbar0.
- Added `pr-screen` to rank multimodal bug-fix tasks and compare solver trials with and without media. Thanks @thoriqakbar0.
- Renamed the Codex plugin and its main skill to `pstack`. Install `pstack@thoriq-skills` and invoke `$pstack`.
- Added `hillclimb` to track experiments, check proxy scores against real measurements and keep verified improvements. Thanks @thoriqakbar0.
- Added the 17 public [Interfaces skills](https://github.com/jakubkrehel/skills) by Jakub Krehel, including writing and viewport audits.
- Removed `copywrite` and `unslop` from the skill collection and dropped the bundled `unslop` skill from pstack.
- Removed routine approval pauses from property testing and disagreement handling. Made communication and UI guidance conditional and clarified how to verify changes.
- Documented how Antigravity can delegate to Codex subagents in T3 Code. Thanks @thoriqakbar0.

- Added the upstream `harden` skill for stabilizing Alchemy provider integration suites. Thanks @alchemy-run.

- Added the upstream `distilled-sdk` skill for generating and maintaining typed SDKs. Thanks @alchemy-run.

- Added a cargo-gc skill for Rust builds, tests, and build artifact collection. Thanks @thoriqakbar0.

- Added the TigerStyle skill for projects that use it. Thanks @thoriqakbar0.

- Removed the standalone prompt collection and its installation instructions. Thanks @thoriqakbar0.

- Clarified when to use the `comms` skill for user messages and agent transcripts. Thanks @thoriqakbar0.

- Added the upstream `effect-ts` skill for setting up Effect TypeScript repositories. Thanks @Effect-TS.

- Added the `cheap-ui-audit` skill for finding visual polish issues and proposing concrete fixes. Thanks @indrazm.

- Restored four communication frameworks in the `comms` skill. Thanks @thoriqakbar0.

- Focused the `comms` skill on bottom-up explanations in plain English. Thanks @thoriqakbar0.

- Shortened the `comms` skill with structured reporting and four frameworks for updates, decisions, handoffs, and feedback. Thanks @thoriqakbar0.

- Added the standalone `comms` skill for agent replies and ready-to-send drafts. Thanks @thoriqakbar0.

- Expanded `/hook` to compare openings, repair slow passages, and make the ending deliver on the lead. Thanks @thoriqakbar0.

- Added the standalone `/hook` skill to sharpen prose for sustained reader attention. Thanks @thoriqakbar0.

- Added the `copywrite` skill for drafting, auditing, and testing conversion copy with MECLABS principles. Thanks @thoriqakbar0.

- Removed the Box task prompt.

- Added the `behavior` skill for writing and verifying feature-by-feature product specifications.

- Updated the pstack Codex plugin to Cursor pstack 0.15.46 using the pstack-claude 0.9.146 port.
