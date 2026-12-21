---
name: orchestrate
description: Coordinate several agents on one task. Use when the work splits into sizeable, independent pieces, such as unrelated modules or a wide multi-file investigation.
---

# Orchestrate

Do the work yourself unless a piece is large, independent of the others and worth the cost of an agent re-reading what it needs. Do not delegate work you could finish in a handful of tool calls, or a re-check of your own work.

Name the pieces up front, use the fewest agents that cover them and start independent ones together. Give each agent distinct ownership and a precise brief, and instruct leaf workers not to delegate. Do not redo an agent's work once it reports. Remain available to the user, integrate the results and keep approvals with the user.

Where the harness sets effort per agent, use low for narrow, read-only scouts, medium for routine implementation and high for difficult work. In Codex, start scouts with `fork_turns: "none"`.
