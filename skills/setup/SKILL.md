---
name: setup
description: Set a repo up for the sdlc plugin, or check that it still is, and after a plugin update refresh what the update changed under it — first asks whether it's a lightweight repo or a product, run by one person or a team, tracked on GitHub or locally (and on GitHub, whether changes land through pull requests), then gitignores the change worktrees, writes .sdlc/config.toml with the commands the repo's own task files suggest and the numbering the answers pick, scaffolds the process doc and the review passes from the plugin's defaults, generates an AGENTS.md (imported by a one-line CLAUDE.md) when the repo has neither, or proposes additions to the one there is, and allowlists the plugin's read-only commands; for a product it interviews for the product doc (users, outcomes, the evidence commands the retrospective reads), and for a team on GitHub it drafts the project doc (issue fields). Drafts everything, and after one approval writes it and commits what it wrote, never pushing the base branch (where git.land is pr, a refresh goes through a pull request of its own). Use before a repo's first /sdlc:intent, when /sdlc:status says the repo isn't set up, after `claude plugin update`, with `product` or `project` to add that doc to a repo already set up, with `tune` to propose settings, and seeds for the code they need, from what the repo's own history shows, with `register` to move the register from its file to GitHub issues, every entry kept under its own id, or with `reset` to put a doc or template override back to the plugin's default. Not for opening a change (/sdlc:intent), the repo's own drift scans (/sdlc:health), or taking the plugin back out (/sdlc:uninstall).
argument-hint: "[product | project — add that doc | tune — fit the settings to the history | register — move the register to GitHub issues | reset <doc | template | all>]"
allowed-tools:
  - AskUserQuestion
  - Read
  - Write
  - Edit
  - Grep
  - Glob
  - 'Bash(cd *)'
  - 'Bash(git rev-parse *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py readiness *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py config *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py vet *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py drift *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py record *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py setup-commit *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py reset *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py update *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py tune *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py next-entry *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py inbox-commit *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py register *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py pr-check --setup *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py allow-auto-merge *)'
disable-model-invocation: true
---

# Setup — make a repo ready for the change pipeline

Runs once per repo, and again after the plugin updates or to check it is still set up: then it
offers only what's missing and what the update changed. **It writes nothing until the human has
seen every file and every edit and said yes**, a yes that also commits the paths it wrote, only
those, on the base branch or through a pull request (`pull-request.md`).

## Step 0 — See what's there (mechanical, no confirmation needed)

```bash
cd "$(git rev-parse --show-toplevel)" && \
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py readiness && \
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py config && \
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py drift && \
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py update --installed
```

`readiness` lists each item with `ok`, `missing`, `warn` or `n/a`, and says `complete` when there is
nothing to draft: every item answered and nothing in `drift`'s `breaking`, `refresh` or `report`.
`commands.build` and `commands.scan` left unset (`unset`) and a repo tracked locally
(`archive.target` `none`) are answers, not gaps. It also gives the commands the repo's task files
suggest (`candidates`), the permission rules it proposes, the default docs to draft from
(`defaults`) and setup's own paths with uncommitted changes (`uncommitted`). `drift` is what the
plugin changed under the docs setup copied.
**With `proposal` not null, a refresh waits on its pull request: read `pull-request.md` first.**

**With `restart_first` true, say `restart first: this session runs <running>, <installed> is
installed` and stop.** A refresh drafted now would be the old version's: restart Claude Code, then
rerun `/sdlc:setup`. `null` can't tell, and doesn't stop setup.

**With `complete` true and no argument, say the repo is set up, list `unset` as the commands a repo
usually sets, and stop.** Nothing below applies but Step 6's refresh commit, for `uncommitted`.

**Otherwise**, `Read` `${CLAUDE_PLUGIN_ROOT}/skills/setup/drafts.md` now (not `complete`, or the
argument `product`, `project` or `reset`), or, complete or not, `tune.md` or `register.md` beside
it for the argument `tune` or `register` (with no `.sdlc/config.toml`, say to run `/sdlc:setup`
first and stop). `drafts.md` holds what `drift`'s lists mean, what each argument drafts, and Steps
1 to 3, which draft every file. Then come back for Step 4, which `register.md` words for its own.

## Step 4 — WAIT for explicit approval

First ask the script what the commit would be, naming every path the question lists:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py setup-commit --check <paths>
```

It writes nothing. `<commit>` is `commit them as "<subject>"`, or, with `refusals`, `leave them
uncommitted (<refusal>)`, the first; with `land` `pr`, the JSON's `commits`, word for word, as
`pull-request.md` says, with Steps 5 and 6. Add each `dirty` path's diff to the yes options'
`preview`, labelled as uncommitted edits already there, which the commit carries too. With seeds
(`tune`), add `and file <ids> as "File <ids>"` to `<commit>`, and the register to the paths, never
the script's; with no config edit, skip the script, use that clause alone. Ask, every path listed:

> `Write these files and edits, then <commit>: <paths>? (yes / change one / leave one out)`

Ask it with `AskUserQuestion`: the text before its parentheses as the question, each answer in them
an option in that order, labelled as written, `header` the skill's name, and each path with its
edit's diff, and each seed exactly as it will be appended, as the `preview` of each yes option. A
preview past 40 lines keeps its approving part and ends "… <k> more lines in <path>", or "… <k>
more lines, shown above" when no file holds them yet. Only a chosen `yes` (or `yes, …`), or a yes
typed in Other, approves; dismissed, empty, timed out or refused is a no. If the tool is unavailable
or refused, ask the same text, answers in parentheses, right after what the preview holds, and stop.

**Write nothing until the human says yes.** "Change one" redrafts that one, "leave one out" drops it
from the list, and either asks again. Approval is for this list only.

## Step 5 — Write and prove it

With seeds, do `tune.md`'s *After the yes* first: they are committed before the config is written.
Write each file, `Edit` each existing one exactly as approved: a `refresh` doc as its approved
`proposed` text, a `factory` entry's `proposed` being `.sdlc/factory.toml`'s new text, its key's one
line gone. The script deletes a template override being reset, by its file name in
`.sdlc/templates/`, and refuses one with uncommitted edits:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py reset <name>
```

Then record what setup offered, so the next `drift` compares against it (`--created`: each file
this run created, none on a refresh; `--gitignore-line` when it added the `.claude/worktrees/` line). Then commit what was
written, `.sdlc/setup.json` added for you, unless Step 4's `--check` refused (that yes approved no
commit: leave `setup-commit` out), and prove it, then `allow-auto-merge` as `drafts.md` says:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py record --created <paths created> && \
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py setup-commit <paths written>; \
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py readiness && \
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py vet
```

Every item written should now be `ok`, `drift` included unless the human left a `refresh` out: say
which isn't, rather than reporting success. If a gate command was set, run it once and say whether
it passed; a gate that fails on a clean tree isn't one yet.

## Step 6 — Report and stop

Start with the three profile answers and what each decided: which optional docs were drafted or left
out, and how changes are numbered and archived. Then the attribution and landing answers, when Step
2 asked them, and what each wrote, and who may land directly. Then each item and what became of it,
what was left at its default and why, and anything the human still has to do (a `<` line left in a
doc, `gh auth login`); after a refresh or a reset, what was taken and what was left in `report` and
why. End with each commit's subject and short `sha`. When `setup-commit` refused (say why), print
the commit for the human to run, naming exactly the paths written, `.sdlc/setup.json` among them:
the first line below, or the second for a refresh's, or for `uncommitted` paths an earlier run left:

```
git add <the paths> && git commit -m "Set the repo up for the sdlc plugin"
git add <uncommitted> && git commit -m "Refresh the sdlc setup for <plugin version>"
```

Then the next step: `/sdlc:intent` for the first change.

## Out of scope

- Pushing the base branch, opening an issue (`/sdlc:intent` opens the first), or committing what an earlier run left.
- Rewriting an existing `CLAUDE.md`, `AGENTS.md`, review or process doc. Additions are proposed as diffs.
- Writing templates in `.sdlc/templates/`. The plugin's are generic; a repo adds its own later.
- Allowing anything that writes. `new`, `ship`, `close` and `archive` keep asking.
- Recording the profile. The answers steer the drafts; no config key keeps them.
