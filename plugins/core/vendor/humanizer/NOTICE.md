# humanizer

The files in this folder are copied from [blader/humanizer](https://github.com/blader/humanizer) by Siqi Chen,
at commit [`a32f244`](https://github.com/blader/humanizer/tree/a32f24407364c74c812b43c15926d638bee1e072). They are licensed under
MIT, and the full licence is in `LICENSE` in this folder. All credit for
them goes to their authors. This repository's own MIT licence does not cover them.

| Upstream path | Path here |
| --- | --- |
| `SKILL.md` | `skills/humanizer/SKILL.md` |

## Changes from upstream

- `skills/humanizer/SKILL.md`: The core `writing` skill is the one entry point for prose and reads this file itself. Without the flag, humanizer and writing would both trigger on the same request.

Run `scripts/sync_vendor.py` to refresh these files. Do not edit them by hand.
