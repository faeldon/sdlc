# Review

> The sdlc plugin's own additions to the review guide, which `/sdlc:ship` reads with this file
> (`docs.review.guide` in `sdlc.py config`). Each block here, a heading or a `- **lead**` bullet,
> stands in for the guide's block of the same heading path, or lead, when it holds text of its
> own, and is read after its parent's block there when the guide has none like it. A heading with
> nothing under it only places what follows.

## Pass 1 — Correctness

### The ways this repo's code fails

- **A skill and its rules drifting apart.** A command in a bash block with no `Bash(...)` rule
  written exactly as it runs, a rule nothing runs, plain `Bash`, or an `if`/loop/brace group a rule
  can't cover. Logic that needs branching belongs in `sdlc.py`. The script called any way but
  `uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py`.
- **A writing skill with zero or two WAIT headings**, or a write that happens before it.
- **A config key a skill reads without running `sdlc.py config`**, or one missing from
  `READS_CONFIG`; a host specific guessed instead of asked.
- **Frontmatter round-tripped.** Anything that rewrites `intent.md` through `frontmatter.dumps()`
  turns `id: 001` into `1`, reorders keys and writes `idea: null`; `stamp_shipped` edits lines in
  place.
- **An id matched by string.** A prefix match or `[:3]` instead of `names_change()`: ids are three
  digits *or more*, and GitHub numbers run past 999.
- **A change folder looked up anywhere but `change_dirs()`**, or a worktree's inherited copy of
  `main`'s folders counted as that change. A change's folder lives on its own branch, in its own
  worktree; `main_root()` is for state, the lock and the worktree list.
- **A fallback from GitHub numbering to local**, or any path that can hand one number out twice.
- **Closing that can lose a change:** a folder removed before the change's commit is on `main`, or
  before a configured mirror reads back; an issue touched without matching number, label and
  marker; a rerun that posts a comment twice; a non-zero exit treated as archived; a dropped branch
  deleted before its `Drop` commit makes its commits reachable from `main`.
- **Bad input raised in a host repo.** `check` and `status` report unparseable frontmatter as a
  problem; a traceback there is a broken pipeline.
- **A dependency added to the PEP 723 block and not to the `dev` group** (or the reverse), or
  anything that only works because this repo has a `.venv`, a `Makefile` or a GitHub remote.
  `tests/test_adoption.py` is the check; a change to `new`, `ship` or `close` should still pass it.
- **A destructive git flag** in close: `--force`, `-D`, any merge but `--ff-only`, and
  `-s ours --no-ff` for a `Drop` commit only.
- **A project cited**: a host by name or as the one the plugin came from, a change by its bare
  folder number. Test data uses neutral examples.
- **A transcript's shape assumed, not read.** An event `scripts/metrics.py` counts from what a spec
  says the harness writes, not from a recorded transcript: a request counted where its outcome
  decides, a wait taken from agent time the turn never held, two kinds of reply read as one. A
  change to how an event is read carries a test built from the shape of a real transcript's entries.
  The escapes from 047 and 050 are pinned by
  `test_a_question_ends_with_a_question_mark_its_answers_after_it_or_not` and
  `test_a_skill_the_session_starts_counts_as_typed`, in `tests/test_metrics.py`.
- **A path compared as text between two sources that write it differently.** `str()` of a `Path`
  against git's POSIX output, or git's escaped path against an unescaped one (a `-z` listing, or
  another command's). Normalise both sides first. 041's F6 and 059's hotspots are pinned by
  `test_paths_shown_are_posix` (`tests/test_windows.py`), caught only in CI's Windows job (it passes
  on any other platform whatever the code does), and
  `test_a_non_ascii_hotspot_on_the_base_branch_is_not_gone` (`tests/test_retro.py`).
- **Git state read after the step that changed it.** A landing or resolve step reads unmerged
  entries, `REBASE_HEAD`, the index or a blank worktree column, but a step before it (a `git add`,
  `git rm` or `rebase --continue`) has already moved what it reads. Check each read against the
  step before it, and test it on the staged state, not the conflicted one.

- **A finding counted for the wrong reviewer.** A factory agent's finding (`By:` a factory role)
  counted in a `Sdlc-Findings` key that means ship's review, or ship's own counted as an agent's:
  the retro would read a factory review as the person's. Every key but `agents=` counts no `By:`
  or `By: fresh` alone, and `AGENT_ROLES` is `factory.py`'s `REVIEWERS`; pinned by
  `test_the_trailer_never_counts_an_agent_finding` and `test_finding_by_names_every_factory_reviewer`
  (`tests/test_findings.py`).
- **A doc's claim the change made false.** A sentence in `AGENTS.md`, `docs/REFERENCE.md`,
  `docs/CONTRIBUTING.md` or a README that names the function, the command or the rule this diff
  changed, and still says what it did before. Grep the docs for each name the diff touches.
- **A reader of what an agent writes, built for one shape.** Code in `plugins/factory/scripts/`
  (`evidence.py`, `factory.py`, `landing.py`, `patch_round.py`) that judges or parses an agent's
  reply (an approver's `- RECOVER:` and `- ESCALATED:` lines, a spec draft's split)
  matches the shape the spec imagined, one line at a time, and an agent writes another: a `;`
  chain or a pipe, a command over several lines, an expected non-zero exit, a line in backticks,
  an item with indented steps, a fence inside notes. The reply is refused, so the run spends its
  one mend and stops, or the part is dropped without a word. Look for the shapes real replies take
  in history, each covered by a test or by a check that replays the committed records, and for
  each refusal saying how to fix the reply in one try; invented replies alone are no fault. A fault
  the mend can't fix stops the run: raise it as a CHANGE, never as a nit. The most frequent escape
  of 2026-11-22 to 2026-12-07: nine, from `244-evidence-from-transcript`,
  `249-cited-part-of-a-command` and three earlier factory changes.
- **A state an off-path end leaves that no step clears.** A run that ends off its main path (held
  by autopilot, stopped before the approver, escalated then answered, marked failed in a train)
  leaves a stage, a `Needs you` reason or an unticked default that only the main path's next step
  would clear, so `status`, the board or ship goes on showing or skipping it. For each new stop,
  hold or escalation, find the step that clears it on every way out, and the test that takes that
  way.
- **A commit that stages what the change didn't write.** Ship, land or close stages a file or the
  tree whole (everything uncommitted, untracked files included; the register as the main checkout
  holds it), and takes what another session or a tool left there: an untracked lock file, another
  session's half-filed seed. Stage only what the change or the step itself wrote, and refuse
  naming the rest.
- **Two versions of the plugin's code in one run.** A long-lived process (autopilot's loop, a
  landing run from the base branch) keeps one version in memory while the steps it starts load
  another from disk: a change's own `sdlc.py` called by the base branch's `landing.py`, or a
  landed edit to `factory.py` run by the next step of the loop that landed it. Look for each
  process that outlives a landing, and what it calls by path afterwards.
- **A new rule blind to a kind already there.** A reading over the decision ledger, a run's records
  or a change's stages that handles the kinds its change added and not the ones that already
  exist: a `Before the slow gate:` line, a patch round done before the first landing, an added
  requirement's number, a command in another position. Name every kind the reader can meet, and
  test the rule on each.

## Pass 2 — Contract

Does the change stay inside the invariants in `AGENTS.md` (`[docs] policy`), under
*Invariants the tests enforce*? Check each one the diff comes near. If the change genuinely
*needs* one to move, that's an edit to the policy with its own reasoning in `spec.md`, not a quiet
exception.

Two apply everywhere:

## Pass 3 — Cost and simplification

- **A prescription added where a fact, a tool or a built-in would do.** It goes against the
  *Principles* in `.sdlc/PRODUCT.md`, and shows here as a skill step telling the model to work out
  what a script could print, a side file restating a docstring, or a script doing what Claude Code
  already does and guarding nothing. Ask what would do instead, unless the change's intent or spec
  says why none would.
