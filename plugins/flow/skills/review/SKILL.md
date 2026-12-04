---
name: review
description: Stage 7 of the flow. Review a verified branch from several independent angles, fix only the findings that hold up, and open the pull request for the user to merge.
disable-model-invocation: true
---

# Review

Goal: a branch that has passed independent reviews for standards, spec, correctness and security, and a pull request the user can merge with confidence.

Input: the current branch, its ticket and its spec. Paths below are relative to this skill's folder. Find the issue tracker and domain docs with `../../shared/repo-context.md`.

## 1. Run the reviewers in parallel

Each reviewer only reads the code, so they can run at the same time in separate subagents with fresh context. Give each the diff from the merge base with the default branch, the ticket and the spec.

- **Standards and spec:** this plugin's `code-review` skill.
- **Correctness:** the harness's built-in bug-finding review, if it has one, such as Claude Code's `/code-review` at medium effort. It is a different skill from this plugin's `code-review`.
- **Security:** the `differential-review` skill, if its plugin is installed. For a small change, the harness's `/security-review` is enough instead.

## 2. Attack high-risk changes

When the diff touches concurrency, persistence, a security boundary, numerical code or a public interface, start one more subagent with fresh context and this brief:

> Break this change. Prove each finding by running something against the real code: a failing test, a repro script, or command output that shows the wrong behaviour. Report each finding with the exact command, its output and the output the spec requires. Leave out anything you did not run, including style and naming.

Rerun each command it reports yourself. Keep a finding only if the output shows the failure. This step adapts the idea of pstack's `interrogate` skill to one model.

## 3. Weigh every finding before you act

- Check each finding against the code before you change anything. Reviewers are wrong sometimes.
- Fix what holds up, one finding at a time, in new commits made with the `commit` skill, and rerun the tests after each one.
- For a finding you reject, write down why, citing the code or a run.
- If a finding needs a design change, stop and ask the user.

## 4. Open the pull request

1. Write the body with this plugin's `pr` skill and the `writing` skill. It must link the ticket, show the before and after evidence from `/flow:verify`, and state whether the change can be undone and what it affects.
2. Push the branch and open the pull request with `gh pr create`, or tell the user to run `/ship` if their harness has it.
3. Never merge. Merging is the user's decision.

After merge, `/flow:retro` captures what this round taught.
