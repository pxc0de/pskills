# pskills

A Claude Code plugin marketplace of agent skills. Read `README.md` for the layout.

- Never edit files under `plugins/*/vendor/` by hand. Change `vendor.toml` and run `python3 -I scripts/sync_vendor.py`. Record any change to upstream text as a `[[patch]]` with its reason.
- Our own skills live in `plugins/<plugin>/skills/`. Write them with the `writing-for-agents` and `writing` skills.
- A skill that reads another skill's file uses a path relative to its own folder, and both must be in the same plugin. Installed plugins are copied separately, so a path into another plugin breaks.
- After any change, run `claude plugin validate .` and `claude plugin validate plugins/<plugin>` for each plugin touched, and `python3 -I scripts/sync_vendor.py --check`.
- Nothing here may name a company, a product under development or private data. These skills are public and generic.
- Commit with the `commit` skill: the repository owner is the only author, with no co-author lines.
