---
name: release
description: Cut a release from the changes closed since the last one — list them from git history with the impact each recorded at ship, propose the version they add up to, and after one approval bump the version files, add the notes to the changelog if one is set, commit "Release X.Y.Z" and tag it, then push main and the tag when git.push names release. Use from the main checkout after a batch of /sdlc:close runs, when it's time for users to get them. Not for a single change still open (ship and close it first), and never for running the host's publish command, which is /sdlc:publish.
argument-hint: "[<unit>] [X.Y.Z — a unit to release alone, in a repo with units; a version only for one other than the computed one, e.g. 1.0.0]"
allowed-tools:
  - AskUserQuestion
  - Read
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py config *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py unreleased *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py release *)'
disable-model-invocation: true
---

# Release — turn a batch of closed changes into a version

The first half of the release loop. The change loop (intent → spec → plan → build → ship →
close) runs once per change and ends on `main`. Releasing runs after a batch of those, over
whatever has landed since the last release: it reads each change's `impact:` from its own commit
in history, takes the highest as the bump (a `breaking` one counts as `minor`), and makes one local
commit and one tag. When `config`'s `git.push` names `release` (a GitHub repo's default), the same
approval pushes `main` and the tag to `release.remote`, never forced; otherwise nothing leaves the
machine here, and `/sdlc:publish` pushes behind its own approval. Publish still runs the host's
publish command.

**A repo can land through pull requests instead.** With `[git] land = "pr"` on the base branch,
`main` moves only on GitHub: release pushes its commit to `sdlc-release` and opens a pull request,
and a later run, once GitHub has merged it, makes the tag. The JSON says so with `land: "pr"`, and
`pull-request.md`, beside this file, says what each step does then. The plugin never merges or
approves one.

**History is the source.** Close removes each change's folder from `main`, but the change's own
commit still holds its intent, and the `Close NNN-slug` commit after it names the change. The
boundary is the tag for the version the files hold now, so a release is always "everything since
the version we're on".

## Step 0 — What's landed (mechanical, no confirmation needed)

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py config && \
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py unreleased
```

`config`'s `release` section says where the version lives (`release.version_files`), what the tag
is called (`release.tag`, `v{version}` by default), whether the notes also go to a file
(`release.changelog`), and the command, if any, that runs after the bump (`release.after_bump`:
a lock file regenerated from the new version, say), and the command, if any, that builds what
`/sdlc:publish` will upload (`release.prepare`). `unreleased` lists each change since the tag
(`changes`: id, title, impact, and `closed: false` for one whose close stopped after its merge),
the ones still open in worktrees (`open`, not in this release), and the proposed `next` version
with its `bump`.
`config`'s `git.base` is the branch changes land on and the release is cut from, `main` unless
the repo's is another; where this skill says `main`, it means that branch.

**Release units.** When `config`'s `release.unit` lists units (`[[release.unit]]`), the repo
releases each on its own version, and `unreleased` adds `units`: per unit its `name`, `version`,
`tag`, `since`, `missing`, `problems`, `changes`, `bump`, `next` and `due`, each read as below for
that unit alone, and `untouched`, the landed changes whose diff touches no unit's `paths`, which
release nothing and block nothing. Each change lists its `units`. The top-level `problems` hold
every unit; a unit's own hold that unit alone, and the others still release. With an argument
naming a unit, `<unit>`, that unit is the release.

When `in_flight` is set, a release is waiting on its pull request: read `pull-request.md` and go on
to Step 1. Otherwise, with `config`'s `git.land` at `pr`, read it before Step 1 all the same.

Three answers mean there is nothing to approve yet. Say which and stop:

- **`configure` is set:** the repo hasn't said where its version lives. Name the key and suggest
  the files that hold a `version` line (a manifest, `pyproject.toml`, `package.json`). Adding it is
  a change to `.sdlc/config.toml`, made like any other.
- **`missing` is set:** the current version has no tag, so there is no boundary. Show its `hint`,
  the command that tags the commit that released it. Tagging is the human's call; it's local.
- **`problems` is non-empty:** a change has no valid `impact:`, or the version files disagree.
  Each one names what to fix.

## Step 1 — The plan

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py release --check
```

Add `--unit <unit>` when the human named a unit, and `--version X.Y.Z` only when the human named
a version (with units, only beside `--unit`): a major version, 1.0.0 included, is only ever one
they name, never added up from the changes. The script refuses a version that isn't greater than the
current one.

Show the human: the current version and the next, with `next_major` beside them when it is set (what
the direction doc, at its `path`, plans for the next major release, its `text` as written: a fact
for them to weigh, never advice of yours), the bump and the changes that decide it (one
line each, with impact), the changes still open and left out, the files that will change, the
notes exactly as they will read, and the tag. When `after_bump` is in the output, show it too:
it runs after the version files are set, every tracked file it changes goes into the release
commit with them, and anything new it leaves untracked is listed, never committed. When
`prepare` is in the output, show it too: it runs after `after_bump`, builds into untracked or
ignored paths only (a tracked file it changes is put back and refused), and the end of what it
prints is kept on the tag, for `/sdlc:publish` to show at its approval. When `push.on` is true,
say `main` and the tag will be pushed to `push.remote`, with the commits in `push.unpushed.ahead`
that go with them; when it is false, `push.off_because` says why nothing is pushed. When the JSON
has `pull`, show what the release found of `pull.remote`'s `main`: its `state`, its `commits` and
its `why`. With `units`
in the output, show each unit's own plan the same way (its version and `next`, its bump, its
changes, its `notes`, its `tag` and its `files`), then `held` (the units left out, and why) and
`untouched` (the changes that release nothing). If `refusals` is non-empty, show them and stop:
each says what it needs (the main checkout, on `main`, committed; a tag that doesn't exist yet;
something with an impact other than `none`).

When `leftover` is in the output, an earlier release's pull request ended without merging and left
its branch, `sdlc-release`, on the remote. Show `leftover.deletes`, what this release will also
delete, or, when that is null, `leftover.why` the branch stays and the `leftover.command` that
removes it, which the human runs.

When `cases` is in the output (only in this plugin's own repo), show when the skills' cases last
ran in full (`last_full`: its run, whether it `passed`, any `failed`, and the Claude Code version
it ran on, beside `claude`, the one installed now), or that they never have. With two or more runs
in `full_history` (every full run, oldest first), set the last one's cases beside the run's before
it: each case's score and verdict in both, and the date, Claude Code version and cost of each, so a
case that fell shows as one. It is advice, never a
refusal: offer the full run before asking, at most $20, and run it only on a yes, as
`sdlc.py run-cases --full`, named here with no rule so the person answers its prompt. Then run
Step 1 again, so the question carries the new run.

## Step 2 — WAIT for explicit approval

Ask literally:

> `Release <next>: set it in <files>, commit "Release <next>" with these notes, and tag it <tag>? Nothing is pushed. (yes / release as another version / no)`

With `units`, ask instead, one unit after another in the output's order:

> `Release <unit> <next> (tag <tag>), <unit> <next> (tag <tag>): set them in <files>, commit "<subject>" with these notes, and tag each? Nothing is pushed. (yes / release one unit alone / no)`

where `<subject>` is `Release <unit> <next>, <unit> <next>`. With one unit in it, the answers are
`(yes / release as another version / no)`. `release one unit alone` is a new plan: ask which unit,
then run Step 1 again with `--unit` and ask again.

With `after_bump` set, say it after the files: `…set it in <files>, run <after_bump> and commit
what it changes, commit "Release <next>"…`. With `prepare` set, say it after that: `…, run
<prepare> to build what publish will upload, commit "Release <next>"…`. With `push.on`, end
with `…and tag it <tag>, then push <git.base> and <tag> to <remote>?` in place of `Nothing is
pushed.`, with units `…and tag each, then push <git.base> and each tag to <remote>?`: a pushed
release reaches whoever installs from the remote. With `leftover.deletes` set, end it with `…, and
<leftover.deletes>?`, the script's words as they are, and put them in each yes option's `preview`
too: the branch is deleted only on a yes that named it. With `cases`, say where the
skills' cases stand before the options: `…with the skills' cases last run in full <date>, <passed
or the cases that failed>` or `…with the skills' cases never run in full`.

When the JSON's `land` is `pr`, ask its `question` instead, word for word, with its `preview` as the
`preview` of each yes option: the script words it from what that run and the ones after it do. Only
when its `asks` is `false` is there nothing to ask, since an earlier yes covers the run: say so, and
go on to Step 3.

When `pull.state` is `behind`, `main` lacks commits `pull.remote` holds, and a release made now
would leave them out. Ask instead:

> `Bring <git.base> up to <remote>'s and stop, releasing nothing, so /sdlc:release plans again with what it brings in? (yes / no)`

`<remote>` being `pull.remote`, with `pull` as each yes option's `preview`. On a yes, Step 3's run
brings it up and stops, exit 1 with `pull.state` `pulled` and nothing released: then run Step 1
again and ask again.

Ask it with `AskUserQuestion`: the text before its parentheses as the question, each answer in them
an option in that order, labelled as written, `header` the skill's name, and the notes exactly as
they will read, the files it changes and the tag (with units, each unit's notes, files and tag) as
the `preview` of each yes option. A preview past 40 lines keeps its approving part and ends "… <k>
more lines in <path>", or "… <k> more lines, shown above" when no file holds them yet. Only a
chosen `yes` (or `yes, …`), or a yes typed in Other, approves; dismissed, empty, timed out or
refused is a no. If the tool is unavailable or refused, ask the same text, answers in parentheses,
right after what the preview holds, and stop.

**Do nothing more until the human says yes.** Approval is for this release only. Another version
is a new plan: run Step 1 again with `--version` and ask again.

## Step 3 — Make it

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py release
```

With `--unit <unit>` and `--version X.Y.Z` exactly as approved, if either was, and
`--approved <leftover.approves>` only after a yes to a question that named `leftover.deletes`:
without it the release is made and the branch stays. Exit 0 is `done`:
the version files, the changelog when configured, the `after_bump` command when configured, the
`prepare` command when configured, the commit, the tag (one per unit, with units), the `note` of
what was prepared, and `push` when it pushed. A failed push never fails the release:
`push_failed` says why, and the release stays made and local for `/sdlc:publish` to push. Exit 1
reports the step that failed and what it said, in `refusals`; the files are put back (every
unit's, with units) when an `after_bump` or `prepare` command or the commit fails, so a rerun
finds `main` as it was, apart from any `untracked` file the command left, which the output lists.

## Step 4 — Report and stop

Report the version, the commit and tag, the notes, and what was prepared (`prepared`, and
`note_error` if the note couldn't be kept, in which case publish will show nothing prepared).

- **Pushed** (`push` in `done`): say `main` and the tag are on the remote now and can't be taken
  back. End with **`/sdlc:publish`** only when `release.publish` is set, to run it.
- **Not pushed** (push off, or `push_failed` with why): give the `undo` the output gives. Until
  it is pushed, `git tag -d <tag> && git reset --keep HEAD~1` takes the release back, a command
  the human runs, not this skill. Say plainly that nothing was pushed, and end with
  **`/sdlc:publish`**, now or once the release has been looked at.

With `delete branch` in `done`, say the branch a closed pull request left is gone from the remote.
With `branch_left`, say it as printed: why the branch is still there, and the one command that
removes it, the human's to run. The release is made either way.

If the output's `retro_due.due` is true, add one line after it: a retrospective is due, its `why`,
and **`/sdlc:retro`** once this release is published. Don't run it: that's the human's call.

## Out of scope

- Running the publish command, a GitHub release, or a push `git.push` doesn't name. That's
  `/sdlc:publish`, behind its own approval. Never `--force`.
- Editing a version file by hand, or picking the bump from commit messages: the impacts were
  settled at ship, with the diff in front of someone.
- Running the `undo`. The human's command.
