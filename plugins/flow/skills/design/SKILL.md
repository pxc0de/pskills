---
name: design
description: Stage 3 of the flow. Settle the shape of a spec before any code or tickets exist (types, signatures, module boundaries and public contracts), then attack the chosen shape and get the user's approval.
disable-model-invocation: true
---

# Design

Goal: an approved shape for the spec's code, chosen from at least two alternatives and checked by several lenses, while changing it is still cheap.

Input: the spec issue. Fetch it with its comments. Paths below are relative to this skill's folder. Find the issue tracker and domain docs with `../../shared/repo-context.md`.

## Run the lenses one at a time, in this order

Each lens reads the current shape and changes it or reports findings. Finish one before you start the next, so each sees the result of the last.

1. **Shape.** Read `../../vendor/pstack/skills/architect/SKILL.md` and follow it: trace what the change touches, sketch two different shapes, and pick one. Its pointer to the `arena` skill does not apply here, because arena is not part of this plugin. Name the data shapes first, using the `engineering` skill's principles.
2. **Depth.** Run the `codebase-design` skill on the chosen shape. Check that each module is deep (a lot of behaviour behind a small interface) and that the seams match the test seams in the spec.
3. **Contract.** Only when the change adds or changes an interface that other code, services or users call: run the `api-and-interface-design` skill. When it replaces an existing interface, also run `deprecation-and-migration`, under the precedence rule below.
4. **Misuse.** If the `sharp-edges` plugin is installed, run its skill on the proposed interfaces and configuration: where would a caller get it wrong, and what does the default do? If it is not installed, say so in your summary.
5. **Doubt.** Run the `doubt-driven-development` skill on the chosen shape and the decisions behind it. Fold accepted findings back into the shape.

## When lenses disagree

- An internal interface (only this codebase calls it): migrate every caller and delete the old interface in the same change, with no compatibility layer.
- A public interface (other services, users or clients call it): add the new form beside the old one, deprecate the old form with a migration path, and remove it only when no caller is left. Every behaviour a client can observe counts as part of the contract.
- The repository's own standards win over every lens.
- If two lenses still disagree, put both options in front of the user with your recommendation. Do not pick silently.

## Hand off

1. Post the design as a comment on the spec issue, written with the `writing` skill. Include the chosen shape (types, signatures, module boundaries), the alternative you rejected and why, and each lens's findings with what changed because of them.
2. Record any decision that is hard to reverse as an ADR, using the `domain-modeling` skill.
3. Ask the user to approve the shape. Do not continue until they do.

Next stage: `/flow:tickets`.
