# pskills

Agent skills for careful engineering, packaged as a Claude Code plugin marketplace. They cover a feature workflow you run one stage at a time, plain writing for every text outside chat, commits authored by you alone, and review and verification that rest on evidence.

Some skills here are my own. Most are written by other people and copied in with their licences, or installed straight from their authors' repositories. Credit for those belongs to their authors, listed under [Credits](#credits).

## Plugins

| Plugin | Install at | What it gives you |
| --- | --- | --- |
| `core` | user scope, so it is on in every repo | `writing` for all text outside chat, `commit`, `engineering`, `verification-before-completion`, `teach`, `how`, `why`, `humanizer`, `unslop`, `writing-for-agents` |
| `flow` | project scope, so the whole team gets it | The staged workflow below, with the skills each stage uses. Installing it also installs `core` and four Trail of Bits plugins. |
| `ops` | project scope, when a repo nears production | `constraint-driven-development`, `ci-cd-and-automation`, `observability-and-instrumentation`, `shipping-and-launch` |
| `modern-python` | user scope, if you write Python | Trail of Bits' guide to uv, ruff and ty |
| `insecure-defaults` | project scope, before a release | Trail of Bits' audit of a whole repo for insecure default configuration |

`property-based-testing`, `sharp-edges`, `differential-review` and `spec-to-code-compliance` are also listed. `flow` installs them for you.

## Install

For yourself, in every repo:

```
claude plugin install core --marketplace pxc0de/pskills --scope user
```

That adds the marketplace and installs the plugin in one step. Inside a session, the same command is `/plugin install core --marketplace pxc0de/pskills --scope user`.

For a team, commit this to the repo's `.claude/settings.json`. Anyone who opens the repo in Claude Code and trusts the folder is asked to install it. The same file is in [`templates/project-settings.json`](templates/project-settings.json).

```json
{
  "extraKnownMarketplaces": {
    "pskills": { "source": { "source": "github", "repo": "pxc0de/pskills" } }
  },
  "enabledPlugins": {
    "flow@pskills": true
  }
}
```

To try a skill you are changing without installing anything, run `claude --plugin-dir plugins/<plugin>` from this repo.

## The flow

Each stage is a skill you run yourself. Each planning stage ends by asking for your approval, so nothing moves on without you.

The stages find the repo's issue tracker, glossary and ADRs from the repo itself: its git remote, `GLOSSARY.md` and `docs/adr/`. A repo needs no agent config files. If one has an `## Agent skills` section or a `docs/agents/` folder, the stages follow that instead.

| Stage | Run | What happens | You |
| --- | --- | --- | --- |
| 1 | `/flow:align` | An interview until every open question is answered. Terms go into `GLOSSARY.md` and hard decisions into ADRs. | answer, then confirm nothing is open |
| 2 | `/flow:spec` | A spec issue: the problem, user stories, decisions and the seams the tests will use. | approve the test seams |
| 3 | `/flow:design` | Types, signatures and module boundaries, chosen from two shapes, then checked for depth, contract, misuse and doubt. | approve the shape |
| 4 | `/flow:tickets` | Vertical-slice tickets of about 400 changed lines or fewer, with blocking links. | approve the breakdown |
| 5 | `/flow:build <ticket>` | One ticket on its own branch, test-first, one committed slice at a time. | read it with `/core:teach` |
| 6 | `/flow:verify` | Tests, types, lint, the real app, acceptance criteria and the spec, each backed by a run. | read the evidence |
| 7 | `/flow:review` | Standards, spec, correctness and security reviews in parallel, plus an attack on high-risk changes. Fixes only what holds up, then opens the pull request. | merge |

After a merge, `/flow:retro` turns what went wrong into changes to the repo's checks, standards or skills. For work too large for one session, `/flow:wayfinder` plans it as a map of decision tickets first.

### Why the stages run skills one at a time

Skills come in three kinds, and each kind follows its own rule.

- **Procedures** own the steps of a stage, such as `to-spec` or `implement`. One runs per stage. They do not trigger by themselves, so two of them never compete.
- **Lenses** check or reshape the work, such as `codebase-design`, `sharp-edges` or `doubt-driven-development`. A stage runs them in a fixed order. A lens that changes the work runs alone. Lenses that only read, such as reviewers, run in parallel in separate subagents.
- **Gates** are always on, such as `verification-before-completion` and the `engineering` principles.

Where two upstream skills give different advice, the stage skill says which one wins. For example, `/flow:design` migrates callers and deletes an internal interface in one change, but deprecates a public interface with a migration path.

## Writing and commits

`core:writing` runs whenever an agent writes text that someone outside the chat will read: code comments, commit messages, tickets, pull requests, docs and READMEs. It works out the point first, writes plainly, removes the patterns that mark text as machine-written, and checks that nothing true was lost. Short texts get the `unslop` checklist. Longer texts get a `humanizer` rewrite and then `unslop`.

`core:commit` uses Ghostty's commit message format. Every commit is authored by the person whose name and email git is configured with. It adds no `Co-Authored-By` line for anyone, and no line crediting a tool, even when the agent's harness asks for one.

## Repository layout

```
.claude-plugin/marketplace.json   the marketplace: our plugins and linked Trail of Bits plugins
plugins/<plugin>/
  .claude-plugin/plugin.json      which skills the plugin loads
  skills/                         our own skills, MIT
  vendor/<upstream>/              copied skills, with the upstream LICENSE and a NOTICE.md
vendor.toml                       what is copied from where, at which commit, and any changes
scripts/sync_vendor.py            refreshes vendor/ from vendor.toml
templates/project-settings.json   the team install snippet
```

Never edit a file under `vendor/` by hand. To update an upstream, change its commit in `vendor.toml`, run `scripts/sync_vendor.py`, and review the diff. To change upstream text, add a `[[patch]]` to `vendor.toml` with the reason, so the change is recorded in that folder's `NOTICE.md` and reapplied on every update. CI fails if `vendor/` does not match `vendor.toml`.

## Credits

| Upstream | Author | Licence | Used in |
| --- | --- | --- | --- |
| [mattpocock/skills](https://github.com/mattpocock/skills) | Matt Pocock | MIT | `flow` workflow skills, `writing-for-agents` |
| [pstack](https://github.com/cursor/plugins/tree/main/pstack) | Lauren Tan (poteto) | MIT | principles, `unslop`, `teach`, `how`, `why`, `architect`, `benchmark-checklist` |
| [addyosmani/agent-skills](https://github.com/addyosmani/agent-skills) | Addy Osmani | MIT | design lenses, `incremental-implementation`, `ops` |
| [obra/superpowers](https://github.com/obra/superpowers) | Jesse Vincent | MIT | `verification-before-completion` |
| [blader/humanizer](https://github.com/blader/humanizer) | Siqi Chen | MIT | `humanizer` |
| [ghostty-org/ghostty](https://github.com/ghostty-org/ghostty) | Mitchell Hashimoto and the Ghostty contributors | MIT | the format in `commit` |
| [trailofbits/skills](https://github.com/trailofbits/skills) | Trail of Bits | CC-BY-SA-4.0 | installed from their repository, not copied |

The exact commit of every upstream, the files taken and any changes are in each `plugins/<plugin>/vendor/<upstream>/NOTICE.md`.

## Licence

My own work in this repository is under the [MIT licence](LICENSE). Files under `plugins/*/vendor/` keep their authors' licences, which sit beside them.
