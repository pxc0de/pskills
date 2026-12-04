---
name: build
description: Stage 5 of the flow. Build one ticket on its own branch in thin, test-first slices, committing each slice, and stop with a diff small enough for a person to review.
disable-model-invocation: true
argument-hint: "<ticket number or URL>"
---

# Build

Goal: one ticket, built test-first in slices, on its own branch, with every slice committed and green.

Input: a ticket reference. Fetch the ticket, its parent spec and the spec's design comment, and state the ticket's title. Paths below are relative to this skill's folder. Find the issue tracker and domain docs with `../../shared/repo-context.md`.

## Before you start

- Check that every ticket blocking this one is closed. If one is open, stop and say which.
- Create a branch from the up-to-date default branch, named `<ticket number>-<short-slug>`. Never build on the default branch.
- Running this skill is the user's permission to commit on that branch. It is not permission to push.

## Build

Read `../../vendor/mattpocock/skills/implement/SKILL.md` and follow it, with these rules:

- **Slices.** Follow the `incremental-implementation` skill: one thin slice, its tests, run them, commit, then the next slice. Never write the whole ticket and test at the end.
- **Tests.** Follow the `tdd` skill at the seams the ticket names. Where the code has an algebraic shape (encode and decode, an invariant, agreement with a reference implementation), also write a property test with the `property-based-testing` skill if its plugin is installed.
- **Bar.** Apply the `engineering` skill throughout.
- **Commits.** Use the `commit` skill for every commit.
- **Review.** Skip the implement skill's last step, the call to `code-review`. `/flow:review` runs it together with the other reviews.
- **Design changes.** If the ticket cannot be built without changing the approved design, stop and tell the user. Do not change the design yourself.

## Finish

1. Run the full test suite, the type checker and the linter. Apply the `verification-before-completion` skill: report what each command printed, not what you expect.
2. Report the diff size with `git diff --stat <default branch>...HEAD`. If it is over about 400 lines, propose how to split the branch before going further.
3. Tell the user to read the change with `/core:teach` on this branch before review, so they understand it well enough to defend it.

Next stage: `/flow:verify`.
