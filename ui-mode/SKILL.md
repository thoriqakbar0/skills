---
name: ui-mode
description: Select relevant guidance and verify rendered behavior when building, changing, polishing, or reviewing a frontend interface. Use for UI mode requests and visual UI tasks. Excludes backend-only work and non-UI visual artifacts.
---

# UI mode

Use pstack for execution discipline and this skill for UI skill selection and rendered verification. Read [pstack](../plugins/pstack/skills/pstack/SKILL.md) if it is not already active. Do not restart its workflow or recursively invoke this router when pstack routes here.

## Establish the scope

Inspect the existing interface, repository guidance, components, and design tokens before changing it. Identify the audience, primary task, requested change, and any supplied reference. Preserve existing design conventions unless the request calls for changing them. Scale the work to the request.

## Select skills through the UI Skills CLI

When the task needs specialist guidance, use the live [UI Skills catalog](https://www.ui-skills.com/) as the primary routing source. Follow its [root protocol](https://github.com/ibelick/ui-skills/blob/main/skills/ui-skills-root/SKILL.md) through the CLI rather than maintaining a copied catalog here.

1. Run `npx --yes ui-skills start` and read the current routing instructions.
2. Run `npx --yes ui-skills categories` and inspect the relevant category with `npx --yes ui-skills list --category <category>`.
3. Select guidance that fills a specific gap in the project’s conventions. Fetch it with `npx --yes ui-skills get <slug>`. Use `baseline-ui` or the installed `frontend-design` skill only when relevant. Skip duplicate guidance.

Keep registry skills scoped to the authorized task. Audit or planning skills remain read-only unless implementation is also requested. Do not install the entire catalog or add a project dependency to browse it.

For implementation, follow the installed `visual-qa` skill (in Codex, `~/.codex/skills/visual-qa/SKILL.md`). If unavailable, run the rendered checks below and report the gap.

If the CLI fails, report the failure and use the available local skills for the same task, such as [ui-review](../ui-review/SKILL.md) for critique. Do not claim live catalog selection succeeded.

## Follow progressive disclosure

Treat a fetched skill as an entry point. Read its routing instructions, then open the playbooks, references, examples, or linked skills whose triggers match the current task. Follow further relevant links when needed to complete that workflow. Do not stop at the initial CLI output when it delegates required guidance elsewhere.

Fetch catalog skills by slug with `npx --yes ui-skills get <slug>`. For linked files, resolve relative paths against the originating skill's directory in its source repository, not the current project. Use the source URL supplied by the catalog or skill; inspect that source to locate supporting files the CLI does not return. Never invent a URL or assume a supporting file was included in the fetched text.

Load each selected document in full, but leave unrelated branches unopened. Revisit routing when the task changes or new evidence makes another playbook relevant. Track what has already been read to avoid cycles and repeated loading. The entry-skill limit must not prevent reading required nested guidance.

If a required reference cannot be retrieved, name the missing resource and the affected step. Continue independent work and report any resulting verification gap. Linked instructions do not expand the user's authorization or override host tool rules.

## Implement and verify

Use the project's existing components and tokens. Keep unrelated redesigns out of a targeted fix. Verify the changed flow in the actual rendered application using the host's permitted browser or app tools. Follow host rules for previews, captures, and external uploads.

Check narrow and wide layouts, relevant interaction states, keyboard focus, and reduced motion when animation changes. Exercise the primary interaction; screenshots alone cannot prove behavior. Fix observed defects and inspect the result again.

Run checks appropriate to the change. Report what was visually inspected, what behavior was exercised, and any concrete blocker. If the runtime cannot be opened, report visual verification as blocked rather than claiming it passed.

Keep the final handoff proportional to the task. Include artifact paths or requested proof, and distinguish completed checks from remaining gaps.
