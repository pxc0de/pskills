---
name: tickets
description: Stage 4 of the flow. Break an approved spec and design into small vertical-slice tickets, each one reviewable by a person in one sitting, with their blocking links.
disable-model-invocation: true
---

# Tickets

Goal: a set of tickets that each deliver one working, testable slice, small enough that a person can review and fully understand it in one sitting.

Input: the spec issue and its approved design comment. Paths below are relative to this skill's folder. Find the issue tracker and domain docs with `../../shared/repo-context.md`.

1. If the spec has no approved design comment, say so and suggest `/flow:design`. Continue only if the user says to.
2. Read `../../vendor/mattpocock/skills/to-tickets/SKILL.md` and follow it, with these additions:
   - **Size.** Aim for each ticket to change at most about 400 lines, tests included. Split any ticket you expect to be bigger before you show the breakdown.
   - **Design.** Each ticket names the part of the approved design it builds. A ticket must not change that design. If one has to, stop and go back to `/flow:design`.
   - **Tests.** Each ticket's acceptance criteria name the seam it is tested at, and any property that should hold over all inputs, such as a roundtrip, an invariant or agreement with a reference implementation.
   - **Ops.** If a slice adds something that runs in production, one acceptance criterion covers its logs or metrics.
3. Write the ticket bodies with the `writing` skill.
4. Wait for the user to approve the breakdown before you publish.

Next stage: `/flow:build <ticket>` for a ticket with no open blockers.
