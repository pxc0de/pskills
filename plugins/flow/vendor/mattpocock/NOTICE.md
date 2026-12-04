# mattpocock

The files in this folder are copied from [mattpocock/skills](https://github.com/mattpocock/skills) by Matt Pocock,
at commit [`fe3b143`](https://github.com/mattpocock/skills/tree/fe3b143d813e0d9f0b22531e4e4c5f239745d643). They are licensed under
MIT, and the full licence is in `LICENSE` in this folder. All credit for
them goes to their authors. This repository's own MIT licence does not cover them.

| Upstream path | Path here |
| --- | --- |
| `skills/engineering/setup-matt-pocock-skills` | `skills/setup-matt-pocock-skills` |
| `skills/engineering/grill-with-docs` | `skills/grill-with-docs` |
| `skills/productivity/grilling` | `skills/grilling` |
| `skills/engineering/domain-modeling` | `skills/domain-modeling` |
| `skills/engineering/to-spec` | `skills/to-spec` |
| `skills/engineering/to-tickets` | `skills/to-tickets` |
| `skills/engineering/wayfinder` | `skills/wayfinder` |
| `skills/engineering/codebase-design` | `skills/codebase-design` |
| `skills/engineering/implement` | `skills/implement` |
| `skills/engineering/tdd` | `skills/tdd` |
| `skills/engineering/code-review` | `skills/code-review` |
| `skills/engineering/pr` | `skills/pr` |
| `skills/engineering/retro` | `skills/retro` |

## Changes from upstream

- `skills/to-spec/SKILL.md`: flow works out the tracker and labels from the repo at run time, so a repo needs no docs/agents/ config and the per-repo setup skill becomes optional.
- `skills/to-tickets/SKILL.md`: flow works out the tracker and labels from the repo at run time, so a repo needs no docs/agents/ config and the per-repo setup skill becomes optional.
- `skills/code-review/SKILL.md`: flow works out the tracker from the repo at run time, so a repo needs no docs/agents/ config and the per-repo setup skill becomes optional.
- `skills/wayfinder/SKILL.md`: flow works out the tracker from the repo at run time, so a repo needs no docs/agents/ config. The upstream fallback to local markdown would put a GitHub repo's map in .scratch/, so repo-context.md asks the user instead.

Run `scripts/sync_vendor.py` to refresh these files. Do not edit them by hand.
