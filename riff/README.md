# Riff

![An illustrated index of Riff’s 25 ways to rethink a project. The words are Serendipity, Idiosyncratic, Remarkable, Neologistic, Palimpsest, Exaptation, Ludic, Defamiliarization, Polyphony, Distinctive, Exploratory, Generative constraint, Aleatory, Counterfactual, Improvisation, Negative space, Open form, Unprecedented, Mixed initiative, Combinational, Productive ambiguity, Abduction, Direct manipulation, Transformational and Provocation. They form 300 possible pairs.](https://raw.githubusercontent.com/muratcankoylan/prompts-and-skills/b17e95e486dedd2272619d472210c0876f80648b/assets/riff/word-index.webp)

Riff is a skill for brainstorming with AI. It turns “make it unique” into a specific change you can try on a rough draft.

Asked for something “unique,” a model has nothing to work with. Riff replaces the adjective with one of 25 words borrowed from fields like computational creativity, literary theory, design and human-computer interaction, each translated into a specific creative move.

| Word | The move |
| --- | --- |
| Defamiliarization | Make something familiar strange enough to notice again. |
| Exaptation | Give something a job it was never designed for. |
| Idiosyncratic | Find a habit of yours that a stranger would edit out, and build the piece around it. |

## How a session goes

1. **Bring something unfinished.** A half-baked idea is enough. So is raw material, like every version of your résumé.
2. **Get a rough cut.** Riff names a word, shows what it changes, and writes a small fragment you can edit on the spot. It doesn't pitch a finished proposal.
3. **Change it.** Keep one detail, cut a line, or turn down every option. Riff carries your edit forward and shows what follows from it.

If you'd rather make the first move, say so. Riff gives you one constraint and no sample answer. When you know what you want, ask it to finish, and it stops offering choices.

### An example

This fictional exchange comes from [SKILL.md](SKILL.md). The user rejects both ideas and keeps one detail.

**User** — I saved every version of my résumé. What could I make with AI?

**Riff** — Try **negative space**. Have the model assemble a résumé from the claims you cut. Or try **polyphony**. Let two drafts apply for the same job and disagree about what mattered. Imagine these lines side by side.

> 2018 — I make posters for bands.
>
> 2024 — I manage cross-functional launches.

**User** — Neither. I miss the bands. Keep the bands, lose the dates.

**Riff** — **Bands**

> I make posters for bands.

What if the section headings were the people you made things for? The model can pull names from the old drafts. You decide who gets a section.

## The 25 words

| Group | Words |
| --- | --- |
| What kind of difference? | Idiosyncratic, distinctive, remarkable, neologistic, unprecedented |
| Change what I notice | Defamiliarization, negative space, palimpsest, polyphony, counterfactual |
| Change the rules | Combinational, exploratory, transformational, exaptation, generative constraint |
| Put it in my hands | Direct manipulation, improvisation, open form, mixed initiative, ludic |
| Leave room for discovery | Serendipity, aleatory, abduction, productive ambiguity, provocation |

[The vocabulary](references/words.md) gives each word a meaning, a request to make, and a sketch that applies it to the same brief, so you can compare the moves side by side. The requests are plain sentences you can paste into any chat, with or without the skill.

Any two of the 25 can be put to the same material, which makes 300 possible pairings. Here are three.

<p align="center">
  <img src="https://raw.githubusercontent.com/muratcankoylan/prompts-and-skills/b17e95e486dedd2272619d472210c0876f80648b/assets/riff/serendipity-idiosyncratic.webp" width="32%" alt="A moth with human eyes on its wings sits between two ways to rethink a project. Serendipity asks you to follow the near miss that caught your eye. Idiosyncratic asks you to build the piece around a quirk you usually hide. At the bottom, Riff asks, “Which beautiful accident would you make twice?”">
  <img src="https://raw.githubusercontent.com/muratcankoylan/prompts-and-skills/b17e95e486dedd2272619d472210c0876f80648b/assets/riff/exaptation-serendipity.webp" width="32%" alt="A gramophone blooms into a flower between two suggestions. Give a discarded detail a different job. Follow the near miss that caught your eye. A tiny experiment follows. “Run a finger along a torn ticket stub. Each nick lets a little music through.”">
  <img src="https://raw.githubusercontent.com/muratcankoylan/prompts-and-skills/b17e95e486dedd2272619d472210c0876f80648b/assets/riff/remarkable-idiosyncratic.webp" width="32%" alt="A swallow carries a key between two ideas. Stage a moment worth retelling in one breath. Build the piece around a quirk you usually hide. The page ends with “Leave the best part out. What will people remember?”">
</p>

## Try it

With Riff installed, start with one of these.

```text
I saved every draft of one essay. Show me two different things
“unique” could mean for it and give me a rough cut I can change.
```

```text
I saved every draft of one essay. Use negative space to give me
one constraint. I want to write the opening myself.
```

Once a session is going, phrases like these keep it moving. There are more at the end of [the vocabulary](references/words.md#phrases-for-the-next-turn).

- “Both sketches assume the same thing. What would the opposite assumption let me do?”
- “That mistake is the interesting part. Make it the rule and replay just this moment.”
- “I know what I want now. Finish this version and preserve the part I changed.”

## Install

With the [skills CLI](https://github.com/vercel-labs/skills):

```bash
npx skills add muratcankoylan/prompts-and-skills --skill riff
```

Or clone the repository and copy the folder into your agent's skills directory.

```bash
git clone https://github.com/muratcankoylan/prompts-and-skills.git
cp -R prompts-and-skills/skills/riff ~/.claude/skills/
```

The [repository README](https://github.com/muratcankoylan/prompts-and-skills/blob/b17e95e486dedd2272619d472210c0876f80648b/README.md#install) lists the skills directories for Claude Code, Codex and Cursor. Your agent loads Riff when a request matches its description, or when you ask for it by name.

## What it won't do

- Call your idea a world first. It names the closest precedent and leaves the claim open until someone checks.
- Invent a personal history for you to make an idea feel specific.
- Hold back something you asked for to keep the conversation going.
- Run you through stages or scorecards, keep a profile, or collect data.

Riff is for ideation and reframing. It isn't meant for routine execution, thesaurus lookups, or checking whether something has been done before.

## What's in this folder

| File | What it is |
| --- | --- |
| [SKILL.md](SKILL.md) | The instructions your agent loads. |
| [references/words.md](references/words.md) | The 25 words, with a request and a sketch for each, and phrases for your next turn. |
| [references/agency.md](references/agency.md) | A research note on whether the process can be part of the reward. It covers what to measure, a first experiment, and what six studies do and don't show. |
| [agents/openai.yaml](agents/openai.yaml) | The display name and default prompt for Codex. |

## Status

Draft, not benchmarked. If Riff fails to trigger, triggers on the wrong task, or gives bad output, [open an issue](https://github.com/muratcankoylan/prompts-and-skills/issues) with the prompt you used and what the agent did.

Shared under the [MIT license](LICENSE).
