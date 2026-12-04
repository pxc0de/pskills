# Repo context

How the flow skills find a repo's issue tracker, triage labels and domain docs. Work them out from the repo at the start of each session, so the repo needs no agent config of its own. Paths below are relative to this file's folder.

## Issue tracker

Take the first case that applies:

1. **Already named.** An `## Agent skills` section in `CLAUDE.md` or `AGENTS.md`, a `docs/agents/issue-tracker.md`, or any loaded `CLAUDE.md` says where issues live. Follow it.
2. **GitHub.** `git remote -v` points at github.com. Issues live in that repo's GitHub Issues. Follow `../vendor/mattpocock/skills/setup-matt-pocock-skills/issue-tracker-github.md`.
3. **GitLab.** `git remote -v` points at gitlab.com or a self-hosted GitLab. Follow `../vendor/mattpocock/skills/setup-matt-pocock-skills/issue-tracker-gitlab.md`.
4. **Anything else.** Ask the user once where issues live. If they keep none, offer local markdown and follow `../vendor/mattpocock/skills/setup-matt-pocock-skills/issue-tracker-local.md`.

Done when `gh repo view --json nameWithOwner` or `glab repo view` prints the repo from inside it, or the user has named the tracker. State the tracker in one line before its first use.

## Triage labels

Some skills apply a triage role, such as `ready-for-agent`. Use the label string the repo's docs map that role to, and otherwise the role's own name. Check the tracker's labels first (`gh label list` or `glab label list`) and apply the label only when it exists. When it does not, publish without it and tell the user which label was missing. Create a label only when the user asks. On a local-markdown tracker, write the role on the issue's `Status:` line.

## Domain docs

Follow `../vendor/mattpocock/skills/setup-matt-pocock-skills/domain.md`: read `GLOSSARY.md` (or `GLOSSARY-MAP.md`) and the ADRs in `docs/adr/` that touch the work, use the glossary's terms, and flag any conflict with an ADR.

## Setup is optional

When a skill says the issue tracker "should have been provided", this file provides it. Run `setup-matt-pocock-skills` only when the user asks to write the tracker and label config into the repo.
