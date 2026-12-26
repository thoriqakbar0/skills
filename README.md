# thoriq's codex skills and prompts

[![skills.sh](https://skills.sh/b/thoriqakbar0/skills)](https://skills.sh/thoriqakbar0/skills)

Reusable skills and one Codex plugin.

use a skill for repeatable behavior across tasks. use a prompt for one focused workflow.

## choose the right format

| format | use it when | invoke it with |
| --- | --- | --- |
| skill | you need repeatable behavior across tasks | `$skill-name` |
| prompt | you need one focused workflow | `/prompts:prompt-name` |

## install the skills

install from the [`skills.sh` package page](https://skills.sh/thoriqakbar0/skills):

```sh
npx skills add thoriqakbar0/skills
```

select the skills and agents that you need. restart the agent after installation.

install one skill globally for Codex without prompts:

```sh
npx skills add thoriqakbar0/skills --skill coding-standards --agent codex --global --yes
```

invoke an installed skill by name:

```text
$coding-standards review this TypeScript change and fix the verified defects
```

## Interfaces skills

This collection includes the 17 public skills from [Jakub Krehel’s Interfaces catalog](https://interfaces.dev/magazine/skills), pinned to [f8457b0](https://github.com/jakubkrehel/skills/tree/f8457b0f6c786ae1342d20ecd85ef8e332d652a2/skills). Each directory includes the upstream MIT license. The two reader-only design system skills are excluded.

Start with `better-interface` for a screen or flow and `interface-review` for a diff. Install the seven specialists alongside them so both reviews can follow their references.

```sh
npx skills add thoriqakbar0/skills --global --agent codex --skill better-interface interface-review better-accessibility better-colors better-layout better-motion better-typography better-ui better-writing
```

For implementation and testing, use `build-design`, `state-machine`, `variant`, `break`, `explain-interface` and `viewport-audit`. The collection also includes `afk` and `upskill` for project work and skill creation.

## choose a skill

| skill | use it for |
| --- | --- |
| [`behavior`](#behavior) | feature-by-feature specifications grounded in code, tests, and the running product |
| [`cargo-gc`](./cargo-gc/) | Rust builds, tests, and build artifact collection |
| [`cheap-ui-audit`](./cheap-ui-audit/) | prioritized CSS and Tailwind fixes for visual polish and edge-case states |
| [`coding-standards`](#coding-standards) | TypeScript design, implementation, review, and tests |
| [`comms`](./comms/) | write agent updates and draft messages suited to the reader |
| [`distilled-sdk`](./distilled-sdk/) | generate and maintain typed Effect SDKs from API specifications |
| [`harden`](./harden/) | stabilize Alchemy provider integration suites and verify resource cleanup |
| [`hillclimb`](./hillclimb/SKILL.md) | improve a measurable outcome through repeated experiments within a fixed budget |
| [`effect-ts`](./effect-ts/) | set up a repository to use Effect TypeScript |
| [`hook`](./hook/) | rework prose around its strongest opening, sustain attention, and deliver the payoff |
| [`make-me-care`](./make-me-care/SKILL.md) | find the buried lead in nonfiction |
| [`open-sourcing`](#open-sourcing) | public-release preparation, licensing, secrets hygiene, CI, and packaging |
| [`orchestrate`](#orchestrate) | substantial tasks with independent work for multiple agents |
| [`pbt`](#pbt) | property-based testing that targets and proves plausible defects |
| [`pr-screen`](./pr-screen/SKILL.md) | rank bug-fix PRs by repair difficulty and test whether solvers need the media |
| [`riff`](./riff/) | brainstorm original side projects by changing a small rough version together |
| [`spec-step`](./spec-step/SKILL.md) | decide one spec question at a time and track choices in the roadmap and AEL |
| [`self-improve`](#self-improve) | improvements supported by evidence from previous Codex sessions |
| [`technical-documentation`](#technical-documentation) | documentation that people and agents can use without hidden context |
| [`tigerstyle`](./tigerstyle/) | bounded, predictable code guided by TigerBeetle’s TigerStyle |
| [`writing-fragments`](./writing-fragments/) | collect ideas and examples before outlining a piece |
| [`writing-beats`](./writing-beats/) | arrange material in the order a reader needs it |
| [`writing-shape`](./writing-shape/) | shape an article paragraph by paragraph |
| [`writing-for-agents`](./writing-for-agents/) | write skills, instructions, and reference material for agents |
| [`visual-pr`](#visual-pr) | concise pull request descriptions with visual outlines for reviewers |
| [`write-discoverable-code`](#write-discoverable-code) | code names and messages that plain-text search can find |

## what you get

- **one workflow per skill:** install only the behavior that you need.
- **required evidence:** Codex must run checks that match the risk.
- **clear boundaries:** each skill states its limits and approval points.
- **plain-text instructions:** inspect every instruction, script, and reference.
- **standard format:** each skill uses `SKILL.md`.

## behavior

[`behavior`](./behavior/) describes what users can do, feature by feature. It drafts specifications from code and tests, verifies them against the running product, and records suspected defects for triage.

Invoke it with `$behavior`.

## coding-standards

[`coding-standards`](./coding-standards/) applies strict engineering rules to TypeScript changes.

use it for implementation, architecture, code review, refactoring, or test design. it checks the complete path from unknown input to observable behavior.

it guides Codex to:

- parse external data at system boundaries.
- make invalid states difficult to represent.
- model expected failures as typed values.
- keep domain logic separate from adapters and runtime code.
- give every side effect, promise, and resource a clear owner.
- make repeated write operations safe.
- prevent secrets from entering logs and errors.
- test behavior through real system boundaries.
- preserve strict TypeScript checks.

Codex must provide current evidence for each applicable rule. it must report any result that it cannot verify.

invoke it with `$coding-standards`.

## open-sourcing

[`open-sourcing`](./open-sourcing/) prepares a private or existing public repository for a formal open-source release.

use it to:

- audit the complete Git history and related GitHub content for secrets.
- choose and apply a license consistently.
- close documentation, contributor, CI, and repository-setting gaps.
- set up versioning, release automation, and language-specific packaging.
- verify the repository from a new contributor's perspective before publication.

source: [Trail of Bits' `open-sourcing` skill](https://github.com/trailofbits/skills/tree/main/plugins/open-sourcing/skills/open-sourcing), licensed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). see [`NOTICE.md`](./open-sourcing/NOTICE.md) for attribution and modification details.

invoke it with `$open-sourcing`.

## orchestrate

[`orchestrate`](./orchestrate/) divides substantial work across agents while you keep control.

use it when a task splits into large, independent pieces of research or implementation. skip it when one agent can complete the task directly.

it guides Codex to:

- divide work into narrow assignments.
- prevent agents from editing the same scope.
- select a suitable reasoning level for each assignment.
- keep the main agent available to you.
- combine agent results into one verified outcome.
- keep approvals and important decisions with you.

invoke it with `$orchestrate`.

## pbt

[`pbt`](./pbt/) builds property-based tests around likely defects and independent checks.

use it to design, implement, clean, migrate, refactor, or debug generated tests.

it guides Codex to:

- research risky behavior before proposing a property.
- define the test argument and ask only about unresolved differences in expected behavior.
- route Python to Hypothesis, supported languages to Hegel, browsers to Bombadil, and system faults to Antithesis.
- generate structured inputs that reach distinct states.
- prove each claimed defect with a regression or disposable mutation.
- clean related tests and make small testability refactors.
- preserve minimized failures and improve the generator around each bug family.

invoke it with `$pbt`.

## self-improve

[`self-improve`](./self-improve/) turns repeated corrections into evidence-backed instruction improvements.

use it when the same correction or workflow problem appears across multiple sessions.

it can:

- list local Codex sessions.
- render a session as a readable transcript.
- find repeated corrections across sessions.
- audit installed skills for missing guidance.
- separate proposals for skills, project instructions, and global instructions.
- cite the sessions that support each proposal.

the skill proposes changes first. it does not edit instruction files without your explicit approval.

this skill requires the local Codex session database and rollout files. it does not work unchanged in other agent systems.

invoke it with `$self-improve`.

## technical-documentation

[`technical-documentation`](./technical-documentation/) builds documentation that readers can follow and maintain.

use it for readmes, product documentation, contributor guides, agent instructions, or a full documentation review.

it guides Codex to:

- inventory documentation before writing.
- define the audience and reader outcome.
- preserve the current structure in an existing project.
- prefer durable wording for evergreen documentation.
- check commands, links, navigation, and referenced files.
- align `AGENTS.md`, `CONTRIBUTING.md`, and compatible instruction files.
- check multilingual parity when multiple languages exist.
- report validation results and remaining gaps.

this skill uses the `AGPL-3.0-only` license. see its [`SKILL.md`](./technical-documentation/SKILL.md) for source metadata.

invoke it with `$technical-documentation`.

## visual-pr

[`visual-pr`](./visual-pr/) creates or updates a pull request with a concise visual outline that helps reviewers understand why the change exists and how it is shaped.

use it for pull requests that need a compact view of changed data structures, file responsibilities, component trees, control flow, or data flow.

invoke it with `$visual-pr`.

source: [HumanLayer's `visual-pr` skill](https://github.com/humanlayer/skills/tree/4e39d8fe020f17e5810b450e2646a7c4a7aa7a74/plugins/visual-pr/skills/visual-pr), licensed under the [MIT License](./visual-pr/LICENSE). see [`NOTICE.md`](./visual-pr/NOTICE.md) for attribution and modification details.

## Codex plugin

The [`pstack` plugin](./plugins/pstack) packages Cursor pstack 0.15.46 through the pstack-claude Codex port at 0.9.146.

Add this repository as a Codex marketplace:

```sh
codex plugin marketplace add thoriqakbar0/skills
codex plugin add pstack@thoriq-skills
```

Start a new task after installation, then invoke `$pstack`. Run `$setup-pstack` once to write the recommended Codex model and runtime policy.

## write-discoverable-code

[`write-discoverable-code`](./write-discoverable-code/) makes code easier for coding agents and humans to find with plain-text search.

read the source article: [How coding agents read your code](https://modem.dev/blog/how-coding-agents-read-your-code).

use it when writing or renaming functions, types, constants, files, error messages, or documentation comments.

it guides Codex to:

- use domain-specific names that produce unique search results.
- keep one spelling and one definition for each concept.
- put important constraints beside exported definitions.
- preserve complete event names, flags, and error prefixes as searchable literals.
- keep each file focused on one searchable concept.
- colocate tests with the behavior that they specify.

invoke it with `$write-discoverable-code`.

## manual installation

use manual installation when you do not want the skills CLI.

```sh
git clone https://github.com/thoriqakbar0/skills.git
cd skills
mkdir -p "$HOME/.codex/skills/technical-documentation"
rsync -a technical-documentation/ "$HOME/.codex/skills/technical-documentation/"
```

replace `technical-documentation` with the skill name that you want. copy the complete directory because a skill can use bundled resources.

## update a manual installation

pull the current repository version:

```sh
git pull --ff-only
```

run the applicable `rsync` command again. this updates matching files but does not remove obsolete files.

## shared agent instructions

[`AGENTS.md`](./AGENTS.md) contains Thoriq's shared agent policy and response style.

treat this file as personal configuration. review and merge its rules with your project instructions.

## repository map

```text
.
├── AGENTS.md                 shared agent instructions
├── README.md                 repository guide
├── coding-standards/         TypeScript engineering skill
├── hillclimb/                optimization workflow and experiment ledger
├── make-me-care/             nonfiction openings and editorial review
├── open-sourcing/            public-release readiness skill and references
├── orchestrate/              multi-agent coordination skill
├── pbt/                      property-based testing skill
├── riff/                     side project brainstorming skill and vocabulary
├── self-improve/             session review skill and script
├── technical-documentation/  documentation skill and references
└── write-discoverable-code/  code discoverability skill
```

review each skill before use. a skill can direct an agent to run tools with your permissions.
