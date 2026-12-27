# Thoriq’s Codex skills

Give Codex a set of instructions you can reuse. Pick a skill for the job, then call it by name when you want Codex to follow it.

[![skills.sh](https://skills.sh/b/thoriqakbar0/skills)](https://skills.sh/thoriqakbar0/skills)

## Try one skill in a project

Say you want a second look at a TypeScript change. [Read the instructions for `coding-standards`](./coding-standards/SKILL.md) first. A skill can tell Codex to run tools with your permissions.

You’ll need Git, Node.js with `npx`, and Codex. From the project directory, run the following command. It skips the selection prompts and installs just this skill in the project.

```sh
npx skills add thoriqakbar0/skills --skill coding-standards --agent codex --yes
```

Look for `Installed 1 skill` and `coding-standards`. Check the file Codex reads from the same directory.

```sh
head -n 2 .agents/skills/coding-standards/SKILL.md
```

The first two lines identify the skill.

```text
---
name: coding-standards
```

Start a new Codex session in that project. If you want Codex to edit the code, give it a TypeScript change to review.

```text
$coding-standards review this TypeScript change and fix the verified defects
```

For a review without edits, use `$coding-standards review this TypeScript change and report defects without editing files`.

## Install the skills

To choose from the [skills catalog](https://skills.sh/thoriqakbar0/skills), run this in an interactive terminal and select the skills and agents you use.

```sh
npx skills add thoriqakbar0/skills
```

To make one skill available across projects, add `--global`. Check for an existing copy first because `--yes` skips confirmation.

```sh
npx skills add thoriqakbar0/skills --skill coding-standards --agent codex --global --yes
```

Restart your agent after installing. You can also [copy a skill by hand](#manual-installation) or [install the pstack plugin](#codex-plugin).

## Choose a skill

Replace `coding-standards` in the first example with the skill name. For a screen or a design review, start with the [Interfaces skills](#interfaces-skills).

| Skill | Use it to |
| --- | --- |
| [`behavior`](#behavior) | Write feature specs from code, tests and the running product. |
| [`cargo-gc`](./cargo-gc/) | Run Rust builds and tests and reclaim space from build artifacts. |
| [`cheap-ui-audit`](./cheap-ui-audit/) | Prioritize CSS and Tailwind fixes. |
| [`codehygiene`](./codehygiene/) | Find code that’s hard to read or hides errors. |
| [`coding-standards`](#coding-standards) | Design, implement, review and test TypeScript changes. |
| [`comms`](./comms/) | Write updates for the people who need to act on them. |
| [`distilled-sdk`](./distilled-sdk/) | Generate and maintain typed Effect SDKs from API specs. |
| [`effect-ts`](./effect-ts/) | Set up a project to use Effect in TypeScript. |
| [`harden`](./harden/) | Stabilize Alchemy integration tests and check that they clean up resources. |
| [`hillclimb`](./hillclimb/SKILL.md) | Improve a measurable result through experiments within a fixed budget. |
| [`hook`](./hook/) | Rework an opening and follow through on what it promises. |
| [`make-me-care`](./make-me-care/SKILL.md) | Find the strongest opening in a nonfiction draft. |
| [`open-sourcing`](#open-sourcing) | Prepare a repository for public release. |
| [`orchestrate`](#orchestrate) | Split independent tasks among agents. |
| [`pbt`](#pbt) | Write property-based tests that catch likely defects. |
| [`pr-screen`](./pr-screen/SKILL.md) | Rank bug fixes by difficulty and check whether solving them requires the attached media. |
| [`riff`](./riff/) | Explore side projects by changing a small prototype together. |
| [`self-improve`](#self-improve) | Find repeated corrections in earlier Codex sessions. |
| [`spec-step`](./spec-step/SKILL.md) | Settle one spec question at a time and record the decision. |
| [`technical-documentation`](#technical-documentation) | Write instructions a new reader can follow. |
| [`tigerstyle`](./tigerstyle/) | Apply TigerBeetle’s TigerStyle to code. |
| [`ui-mode`](./ui-mode/) | Choose guidance for a frontend task and check the rendered result. |
| [`visual-pr`](#visual-pr) | Explain a pull request with a visual outline. |
| [`write-discoverable-code`](#write-discoverable-code) | Choose names and messages people can find with plain-text search. |
| [`writing-fragments`](./writing-fragments/) | Collect ideas and examples before outlining. |
| [`writing-beats`](./writing-beats/) | Put ideas in the order the reader needs them. |
| [`writing-shape`](./writing-shape/) | Shape an article paragraph by paragraph. |
| [`writing-for-agents`](./writing-for-agents/) | Write skills, instructions and references for agents. |

The last four writing skills come from Matt Pocock. The [design.md collection](./design.md/) has six more skills in nested directories. To install one by hand, copy its own directory, such as [`design-brief`](./design.md/design-brief/).

## Interfaces skills

Use `better-interface` for a screen or flow and `interface-review` for a diff. Both refer to seven specialist skills. This command installs all nine for Codex across your projects.

```sh
npx skills add thoriqakbar0/skills --global --agent codex --skill better-interface interface-review better-accessibility better-colors better-layout better-motion better-typography better-ui better-writing
```

For implementation and testing, see `build-design`, `state-machine`, `variant`, `break`, `explain-interface` and `viewport-audit`. Use `afk` for project work and `upskill` to create a skill.

These are the 17 public skills from [Jakub Krehel’s Interfaces catalog](https://interfaces.dev/magazine/skills), pinned to [f8457b0](https://github.com/jakubkrehel/skills/tree/f8457b0f6c786ae1342d20ecd85ef8e332d652a2/skills). Each directory includes the upstream MIT license. The two reader-only design system skills are excluded.

## Behavior

[`$behavior`](./behavior/) drafts a feature spec from the code and tests, checks it against the running product and records suspected defects for triage.

## `coding-standards`

[`$coding-standards`](./coding-standards/) follows a TypeScript change from incoming data to the behavior a user sees. It checks how the code handles invalid input, expected failures, repeated writes and cleanup. It also looks for secrets in logs and errors. Ask for the test results behind each finding and any checks Codex couldn’t run.

## `open-sourcing`

[`$open-sourcing`](./open-sourcing/) checks Git history and related GitHub content for secrets, reviews licensing and packaging, and tests the setup from a new contributor’s perspective. Use it before a first release or to check an existing public repository.

Adapted from [Trail of Bits’ `open-sourcing` skill](https://github.com/trailofbits/skills/tree/main/plugins/open-sourcing/skills/open-sourcing) under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). See [NOTICE.md](./open-sourcing/NOTICE.md) for attribution and changes.

## Orchestrate

[`$orchestrate`](./orchestrate/) divides a large task into independent assignments, keeps agents from editing the same files and checks their combined result. You keep control of approvals.

## PBT

[`$pbt`](./pbt/) turns a likely defect into a property the code should satisfy. It generates inputs, checks the result independently and keeps the smallest failing case it finds. Use it to show that a test catches the bug before relying on it.

## `self-improve`

[`$self-improve`](./self-improve/) needs the local Codex session database and rollout files. It looks for repeated corrections and proposes changes to skills, project instructions or global instructions. It asks before editing instruction files.

## `technical-documentation`

[`$technical-documentation`](./technical-documentation/) checks what a reader needs, updates the relevant files and reports what it could verify. For multilingual docs it also checks that the versions agree. See [SKILL.md](./technical-documentation/SKILL.md) for the source and AGPL-3.0-only license.

## `visual-pr`

[`$visual-pr`](./visual-pr/) creates or updates a pull request description with a diagram of the change. It’s useful when a reviewer needs to follow data through several components or trace control flow.

Adapted from [HumanLayer’s `visual-pr` skill](https://github.com/humanlayer/skills/tree/4e39d8fe020f17e5810b450e2646a7c4a7aa7a74/plugins/visual-pr/skills/visual-pr) under the [MIT License](./visual-pr/LICENSE). See [NOTICE.md](./visual-pr/NOTICE.md) for attribution and changes.

## `write-discoverable-code`

[`$write-discoverable-code`](./write-discoverable-code/) helps people find a feature with a text search. It keeps names consistent and preserves searchable event names, flags and error prefixes. See [How coding agents read your code](https://modem.dev/blog/how-coding-agents-read-your-code).

## Codex plugin

The [pstack plugin](./plugins/pstack/) packages Cursor pstack 0.15.46 through [Michael Denyer’s Codex port](./plugins/pstack/README.md) at 0.9.146. It includes a session-start hook. Review the plugin before installing it.

```sh
codex plugin marketplace add thoriqakbar0/skills
codex plugin add pstack@thoriq-skills
```

Start a new Codex task and invoke `$pstack`. If you want to configure which models the plugin uses, review [`$setup-pstack`](./plugins/pstack/skills/setup-pstack/SKILL.md) before running it. It writes configuration files.

## Manual installation

If you prefer to copy the files yourself, you’ll need Git and `rsync`. This example uses the default Codex home. Back up local edits first because `rsync` replaces matching files.

```sh
git clone https://github.com/thoriqakbar0/skills.git
cd skills
mkdir -p "$HOME/.codex/skills/technical-documentation"
rsync -a technical-documentation/ "$HOME/.codex/skills/technical-documentation/"
```

For another skill, replace `technical-documentation` with its directory name. Copy the whole directory so the skill can find its scripts and references.

## Update a manual installation

Run these commands from the cloned repository.

```sh
git pull --ff-only
rsync -a technical-documentation/ "$HOME/.codex/skills/technical-documentation/"
```

This leaves obsolete files in place. Check the destination for files the upstream skill has removed.

## Shared agent instructions

[`AGENTS.md`](./AGENTS.md) contains my personal instructions for agents. Read them before adopting any rules in your own project.
