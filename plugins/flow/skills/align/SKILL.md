---
name: align
description: Stage 1 of the flow. Interview the user about a feature or change until every open question is resolved, and record the shared terms and hard decisions as a glossary and ADRs.
disable-model-invocation: true
---

# Align

Goal: you and the user agree on what to build and why, in the same words, before anything is written down as a spec.

Paths below are relative to this skill's folder.

1. **Find the repo context.** Read `../../shared/repo-context.md` and follow it to find the issue tracker and the domain docs.
2. **Grill.** Read `../../vendor/mattpocock/skills/grill-with-docs/SKILL.md` and follow it. It runs the `grilling` and `domain-modeling` skills from this plugin. Ask one question at a time and give your recommended answer with each.
3. **Stop when nothing is open.** List the decisions made, the terms added to the glossary and the ADRs written. Ask the user to confirm the list is complete.

Next stage: `/flow:spec`.
