---
name: engineering
description: The engineering bar for writing, changing, testing or reviewing code in any language. Use whenever you design types or modules, write or refactor code, add validation or error handling, write tests, debug, or are about to say a task is done.
---

# Engineering

Hold every code change to the bar of a careful staff engineer: the smallest change that solves the problem, the right data shapes, errors handled at the boundary, behaviour proven by running it.

Each principle below is a short skill vendored from [pstack](https://github.com/cursor/plugins/tree/main/pstack) by Lauren Tan. When its trigger matches what you are doing, read the file in full from this skill's folder and apply it. Read only the ones that apply.

| When you are | Read |
| --- | --- |
| Choosing core types and data structures, or sequencing scaffold against feature work | `../../vendor/pstack/skills/principle-foundational-thinking/SKILL.md` |
| Designing types or a signature in a typed language | `../../vendor/pstack/skills/principle-type-system-discipline/SKILL.md` |
| Wiring validation, error handling or adapters to the outside world | `../../vendor/pstack/skills/principle-boundary-discipline/SKILL.md` |
| Designing a command, lifecycle step or loop that can crash and retry | `../../vendor/pstack/skills/principle-make-operations-idempotent/SKILL.md` |
| Sizing a diff, refactoring, or tempted to add an abstraction or layer | `../../vendor/pstack/skills/principle-laziness-protocol/SKILL.md` |
| Writing, changing or keeping a test | `../../vendor/pstack/skills/principle-test-behavior-not-implementation/SKILL.md` |
| Debugging | `../../vendor/pstack/skills/principle-fix-root-causes/SKILL.md` |
| About to say a task is done | `../../vendor/pstack/skills/principle-prove-it-works/SKILL.md`, then the `verification-before-completion` skill |

## Rules that hold everywhere

- A repository's own standards (`CLAUDE.md`, `AGENTS.md`, `CODING_STANDARDS.md`, `CONSTRAINTS.md`) override this skill where they disagree.
- No silent fallbacks, bare `except`, or default values that hide an error. An error says what failed, where, and in what context.
- Write a comment only for why: a constraint, an invariant, the source of a number. Follow the `writing` skill for its wording.
- Separate what you verified by running it, what you took from a cited source, and what you assume. Say which, and say plainly when something is untested.
- For Python projects, follow the `modern-python` skill for tooling. It is a separate plugin, so it may not be installed. If it is not, say so once and give the install command, `claude plugin install modern-python --marketplace pxc0de/pskills --scope user`, then follow the tools' own documentation. Where the repository's standards choose differently from that skill, such as pyright instead of ty, the repository wins.
