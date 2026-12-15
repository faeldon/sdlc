# 393 — notes

## Replay

The selector replayed over the last 20 changes closed on the base branch (R14): for each, its
landed commit (the `Close` commit's first parent) checked out in a scratch worktree under the git
common dir, and the base branch's selector ("before") and this change's ("after") run on that tree,
told the landed diff against the landed commit's parent as `SDLC_CHANGED` and that parent as
`SDLC_FORK`. The paths are the ones a round's gate is told (`factory.py`'s `_changed_with_fork()`):
`--no-renames`, the change folders under `.sdlc/work/` left out. With the folder in, its `.md`
files' text readers picked nearly every test on both sides, which no round sees. Seconds are from
one `--durations=0` run of the full suite on this checkout (`-n 1`, 3805 s summed over 76 timed
files): a file's time is the sum of its tests' setup, call and teardown, and `tests/` (every test)
counts the whole suite, 76 files.

| Change | Files before | Files after | Seconds before | Seconds after |
|---|---:|---:|---:|---:|
| 392-guard-command-position | 56 | 52 | 3627 | 3582 |
| 388-memo-reach | 76 | 75 | 3805 | 3805 |
| 387-xdist-worksteal | 76 | 76 | 3805 | 3805 |
| 385-git-reads-memo | 76 | 76 | 3805 | 3805 |
| 378-mid-run-findings | 74 | 74 | 3801 | 3801 |
| 377-user-only-writes-ask | 76 | 76 | 3801 | 3801 |
| 376-bash-rules-keep-holds | 53 | 53 | 3588 | 3588 |
| 375-checks-count-and-quiet-history | 53 | 53 | 3614 | 3614 |
| 374-machine-holds-by-default | 76 | 76 | 3805 | 3805 |
| 373-round-gate-narrows | 76 | 76 | 3805 | 3805 |
| 372-record-the-machine | 67 | 67 | 3754 | 3754 |
| 371-undone-notes-as-nits | 66 | 66 | 3739 | 3739 |
| 370-gates-share-the-turn | 56 | 56 | 3673 | 3673 |
| 368-undone-wrapped-lines | 25 | 25 | 2438 | 2438 |
| 367-base-from-main-checkout | 46 | 46 | 3447 | 3447 |
| 366-admit-by-measured-fit | 76 | 76 | 3805 | 3805 |
| 365-land-probe | 69 | 69 | 3794 | 3794 |
| 364-ci-machine-free-tests | 8 | 8 | 83 | 83 |
| 363-agent-command-slots | 76 | 76 | 3805 | 3805 |
| 362-revert-only-to-checks | 66 | 66 | 3674 | 3674 |

**Totals:** 1247 files picked before, 1242 after; 69671 summed seconds before, 69626 after: 45 s
saved over 20 changes, 0.1%. The landed diff is a superset of any round's, so a round's own diff
can narrow more than its row, never less.

What the numbers say, read from the selections:

- **The rules this change narrows are rarely what's wide.** Five of the 20 (363, 366, 373, 374,
  387) run `tests/` on both sides for a reason this change keeps on purpose: `pyproject.toml`,
  `uv.lock`, `check.sh`, `.sdlc/round-tests.py` itself, `tests/conftest.py`. 385 and 388 ran
  `tests/` before for a tests' helper (`tests/in_process.py`, `tests/factory_helpers.py`) and now
  pick by rule, 76 and 75 files: the helpers' importers (31 files on this checkout for
  `in_process.py` alone, `test_a_helper_change_on_this_repo_is_bounded`), and what their changes
  to `factory.py` and `landing.py` reach by name.
- **What's left on a script change is the name graph, by name.** On 392, guard's changed
  definitions reach guard's `main()` alone, and the only test picked for starting a script is
  `tests/test_adoption.py`, whose start it can't place. The other 37 of its 50 script picks read a
  reached name: `main`, which every script defines, read in process as `sdlc.main(...)` or
  `factory.main(...)`, and names two scripts define (`SEPARATORS`, `_program`, `RUN_RE`), which
  the spec keeps resolving to every definer (R2).
- **Seconds follow three files.** `tests/test_train.py` is 1334 s of the 3805, `test_retro.py`
  450 and `test_land.py` 358; a round that picks those three costs 56% of the suite whatever else
  it skips, and almost every row picks them.

Produced by, from the clone (`<path-to-clone>`), with this change's worktree at
`<path-to-clone>/.claude/worktrees/393-round-selector-precision`:

```sh
uv run --group dev pytest -q -n 1 --durations=0 -o console_output_style=classic > /tmp/393-durations.txt 2>&1
/tmp/393-replay/replay.sh <path-to-clone> <path-to-clone>/.claude/worktrees/393-round-selector-precision /tmp/393-replay/out
python3 /tmp/393-replay/table.py /tmp/393-durations.txt /tmp/393-replay/out
```

`replay.sh`, a scratch script outside the repo:

```sh
#!/usr/bin/env bash
set -euo pipefail
clone=$1; mine=$2; out=$3
mkdir -p "$out"
common=$(git -C "$clone" rev-parse --git-common-dir)
case $common in /*) ;; *) common="$clone/$common";; esac
git -C "$clone" show main:.sdlc/round-tests.py > "$out/before.py"
cp "$mine/.sdlc/round-tests.py" "$out/after.py"
scratch="$common/sdlc-393-replay"
git -C "$clone" log --first-parent --format='%H %s' main | awk '$2 == "Close" && n < 20 { print; n++ }' |
while read -r close _ name; do
  landed=$(git -C "$clone" rev-parse "$close^1")
  fork=$(git -C "$clone" rev-parse "$landed^1")
  changed=$(git -C "$clone" diff --name-only --no-renames "$fork" "$landed" | { grep -v '^\.sdlc/work/' || true; })
  git -C "$clone" worktree add -q --detach "$scratch" "$landed"
  for side in before after; do
    (cd "$scratch" && SDLC_CHANGED="$changed" SDLC_FORK="$fork" uv run --quiet --script "$out/$side.py") > "$out/$name.$side"
  done
  git -C "$clone" worktree remove --force "$scratch"
done
```

`table.py` sums each picked file's `setup`, `call` and `teardown` lines from the durations output
(`tests/` as the sum of every file's) and prints the rows above and the totals.

## Left for later

- [ ] Place an in-process `main` by the module it's read through: `sdlc.main(...)`, where `sdlc`
  is bound by loading `scripts/sdlc.py`, reads `sdlc.py`'s `main`, never guard's. On 392's diff
  that is most of what's left (37 of 52).
- [ ] Split or narrow `tests/test_train.py` (35% of the suite's seconds), the one file whose skip
  moves a round's time; every replayed change but two picks it.
- [ ] The full suite run from inside a factory builder session fails 11 tests that read the
  session's markers (`SDLC_FACTORY_AGENT_SESSION` refuses `factory.py tell`, and
  `SDLC_MACHINE_HELD` in `tests/test_machine.py`'s timeout hook); `child_env()` strips them for a
  gate, so only a builder's own run sees it. A fixture clearing them would keep a builder's run
  honest.
