---
name: spec
description: Stage 2 of the flow. Turn the aligned conversation into a spec on the issue tracker, with the test seams agreed with the user.
disable-model-invocation: true
---

# Spec

Goal: one issue that says what to build, for whom, the decisions already made, and where it will be tested.

Paths below are relative to this skill's folder.

1. If `/flow:align` has not run in this conversation and the user has not pointed you to an existing spec or discussion, say so and suggest running it first. Continue only if the user says to.
2. Read `../../shared/repo-context.md` and follow it to find the issue tracker, triage labels and domain docs.
3. Read `../../vendor/mattpocock/skills/to-spec/SKILL.md` and follow it. It proposes the test seams and checks them with the user before it publishes.
4. Write the issue body with the `writing` skill.
5. Give the user the issue link.

Next stage: `/flow:design`.
