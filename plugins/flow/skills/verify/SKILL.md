---
name: verify
description: Stage 6 of the flow. Prove that a built branch does what its ticket and spec say, with evidence from runs against the real code, before review.
disable-model-invocation: true
---

# Verify

Goal: evidence, not claims, that the branch works. Each item in the report is backed by a command and its output.

Input: the current branch and its ticket. Paths below are relative to this skill's folder. Find the issue tracker and domain docs with `../../shared/repo-context.md`.

Run these checks one after another, and stop to fix anything that fails before you go on:

1. **Gates.** Run the full test suite, the type checker, the linter and the build. Apply the `verification-before-completion` skill.
2. **Real use.** If the repo has a project skill that runs the app and drives it as a user would (often named `verify-<app>`), run it on what this ticket changed. If it has none, drive the changed behaviour by hand (call the endpoint, run the command) and capture the output.
3. **Acceptance criteria.** Check each criterion in the ticket against a run. A criterion with no run behind it is not met.
4. **Against the spec.** For a change that implements a written spec or design, check the code against it. If the `spec-to-code-compliance` plugin is installed, run it with the spec issue or document. Otherwise compare each requirement by hand and quote it.
5. **Numbers.** For any performance or quality number you report, read `../../vendor/pstack/skills/benchmark-checklist/SKILL.md` and answer its questions before you trust the number.
6. **Repo checks.** Run any checks the repo documents, such as a verification ladder in `CLAUDE.md`, for the parts this change touches.

Report a table with one row per check: the check, the command, the result and where the evidence is. List anything you could not verify, and why.

Next stage: `/flow:review`.
