---
id: 511
slug: checks-know-their-base
kind: spec
created: 2026-12-21
updated: 2026-12-21
---

# 511 — Acceptance checks compare against the change's own base, even when stacked in a train · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

R1. `sdlc.py accept NNN` runs every check with `SDLC_BASE` in its environment, set to the full sha of `git merge-base <trunk> HEAD` in the change's checkout. The trunk comes from `load_config()`'s `git.base` and is never written as `main`. This value replaces any `SDLC_BASE` the caller's environment already held. Accept's JSON carries the same value as `base`. A test in `tests/test_acceptance.py` gives a change two commits on its branch and a check that writes `"$SDLC_BASE"` to a file outside the checkout. The test runs accept with `SDLC_BASE=bogus` in the environment and asserts that the file and the JSON's `base` both hold the merge base, which is neither `HEAD~1` nor `bogus`. The test fails if the variable is unset, inherited, or taken from the branch's newest commit.

R2. When no base can be found (the trunk doesn't resolve, or it shares no merge base with `HEAD`), accept takes `SDLC_BASE` out of each check's environment, reports `"base": null`, and runs and judges the checks exactly as it does today. A test runs accept in a checkout whose trunk doesn't resolve, with `SDLC_BASE=bogus` inherited. It asserts that the check sees the variable unset (`${SDLC_BASE-unset}` prints `unset`), that `base` is null, and that a check of `true` passes.

R3. `sdlc.py accept NNN --base <commit>` gives the checks that commit as `SDLC_BASE`, resolved to its full sha, but only when it names a commit that is an ancestor of `HEAD`. Any other value is refused: exit 1, no check run, and a `problems` line naming the value and why. A test passes the commit below the branch's own commits and asserts that the check sees it. It then passes a commit that isn't an ancestor of `HEAD`, and a word that isn't a commit, and asserts the refusal and that the check's output file was never written.

R4. `factory.py accept` and `precheck` pass `--base <on>` to `sdlc.py accept` only when all of these hold: the change is live in a train (`train.train_names()`), its entry has `on` set, and its `stacking` is unset. Otherwise they pass no `--base`, and `sdlc.py` falls back to the merge base (R1). A unit test of the helper that decides this (`accept_base()` in `factory.py`, beside `_accept_attempt()`) covers five cases:
- no train: no `--base`
- a train begun, the change not yet committed (`on` None): no `--base`
- committed and not yet stacked: `on`, which is the merge base `train` found
- stacked: `on`, which is the commit of the change below
- mid-stack (`stacking` set): no `--base`

R5. End to end in a train fixture (`tests/test_train.py`, `_three(..., n=2)`, driven by `drive_train()`), change 2's `checks.md` holds `git diff --quiet "$SDLC_BASE" HEAD -- aa.txt`, where `aa.txt` is change 1's file. That check passes before the stack and again as stacked on change 1, and both changes land. The same fixture with the check written as `git diff --quiet "$(git merge-base HEAD main)" HEAD -- aa.txt` passes before the stack and fails as stacked, which ejects change 2 with `acceptance checks failed` in its reason. The test fails if the stacked accept is given the merge base rather than the train's `on`.

R6. `acceptance()` in `scripts/sdlc.py` returns a `warnings` list beside `problems`, with one line for each check whose command names `merge-base` as a word (`(?<![\w-])merge-base(?![\w-])`, held in one constant). Each line names the check, says that `git merge-base` takes in the changes below once a train stacks the change, and says to compare against `"$SDLC_BASE"`. A warning is never a problem. `sdlc.py checks` exits 0 on a file whose only finding is a warning. `accept` runs that check and judges it by its exit alone, and its JSON carries the `warnings`. `vet --strict` reports nothing for it, and `preflight`'s `checks` part carries the `warnings`. A test in `tests/test_acceptance.py` asserts all of this for a file holding one `merge-base` check and one plain check. It also asserts that a file with no such check has `warnings: []`.

R7. At the landing, `landing.land_parts()` gives each check a `warning`: the line R6 wrote for it, or None. The batch's details then show that warning after the check's command, under `Acceptance checks`. `land_signals()` adds each warning as one more line of the existing `checks` signal kind, never a new kind and never an exclusion. A test in `tests/test_land.py` runs `land-check` on a change whose `checks.md` names `merge-base` and asserts that the warning appears in the details and in the change's signals. On a change with no such check, the details and signals are those of today.

R8. The approve prompt (`factory.py agent --task approve`) gets one more part, built like `irreversible`, only when the change's checks carry warnings. It names each such check and `"$SDLC_BASE"`. The warnings are read through `sdlc.py checks` of the factory's own version (`_sdlc()`), so the factory never parses `checks.md` itself. A change with no `checks.md`, no warning, or a `checks` call that fails gets no part, and the call is never a refusal. A test asserts that the part appears for a change whose check names `merge-base`, and that every existing `tests/prompts/approve*.txt` still matches word for word.

R9. `plugins/factory/agents/builder.md`, in its prose on `checks.md` (outside the verbatim template block, which `tests/test_defaults.py` still pins to `templates/checks.md`), says five things:
- a check that compares with where the change began names `"$SDLC_BASE"`, quoted, and never `git merge-base`
- why: as stacked, `git merge-base` takes in the change below
- one example: `git diff --quiet "$SDLC_BASE" -- <file>`
- to try a check by hand, set the value first: `SDLC_BASE=$(git merge-base HEAD <base>) sh -c '…'`
- an unquoted, unset `$SDLC_BASE` would compare against the index and pass silently, so the quotes matter

Check: `checks.md` section *The builder names SDLC_BASE*.

R10. `docs/REFERENCE.md`'s acceptance checks paragraph states the contract. Every check `sdlc.py accept` runs is told `SDLC_BASE`: the commit the change's own work sits on, which is its merge base with the base branch, or the commit below its own while a landing train has it stacked. With no base found the variable is unset. A check naming `merge-base` is warned about and runs as before. The paragraph also says `accept` takes `--base`, which the factory passes. Check: `checks.md` section *The reference states SDLC_BASE*.

R11. `skills/ship/SKILL.md` Step 1 shows each line of the `checks` part's `warnings` with the check's name and command before it runs `accept`. No new command or `allowed-tools` rule is added. Check: `checks.md` section *Ship shows the warnings*.

R12. `./check.sh` exits 0.

## Design

**The value: `SDLC_BASE`, set by the script that runs the check.** `cmd_accept()` works out one base per run before its loop. With `--base` it resolves the value (`rev-parse --verify -q <value>^{commit}`) and checks ancestry (`merge-base --is-ancestor <sha> HEAD`), refusing before any check runs, as R3 says. Without `--base` it takes `_git(checkout, "merge-base", trunk, "HEAD")`, the same call `_hand_paths()` makes, with `trunk` from `load_config()`. The environment for each check is `host_env()` with `SDLC_BASE` set to that sha, or with `SDLC_BASE` removed when there is none. Either way the script's value always wins over an inherited one. Accept's JSON gains `base`. The variable reaches `sh -c` through the environment alone. That is the same on Windows' Git `sh`, so there is no placeholder and no shell construct.

**What each place gives it.** All of these call the same `sdlc.py accept`:
- **In the change's worktree** (ship by hand, the hand gate's checks, the build's `precheck`, the landing's `accept` before the commit): no `--base`, so the merge base. A change built by hand with several commits on its branch gets the commit all of them sit on, since `/sdlc:ship` runs `base` first.
- **In a train**, the train already records what the change's own commits sit on, as `on` in its entry in `TRAIN_STATE`:
  - At the reading that finds the landing commit, `on` is the merge base with the base branch (`train.py`, step 1 of `_train_reading()`).
  - `_stacked_now()` sets `on` to the commit it stacked onto, which is the commit of the change below, or `base_tip` for the first live change.
  - It is exactly the `<upstream>` that `resolve --onto` replays from.
  - `accept_base()`, new in `factory.py`, reads it through `train.train_names()`. `_accept_attempt()` passes it as `--base` (R4), so `factory.py accept` and `precheck` both carry it.
  - An ejected or stopped change is no longer live, so it gets the merge base again, which is right for its branch put back on its pre-train commit.

`sdlc.py` never reads the train's state. It is told the commit and checks only that the commit is an ancestor of `HEAD`.

**The warning.** `acceptance()` already parses every check, and every reader goes through it: `checks`, `preflight`, `accept`, and the landing's `_checks_now()` and `land_parts()` through `preflight`. So the `merge-base` test lives there, as `warnings` beside `problems`, and reaches each reader unchanged:
- ship's Step 1 shows the warnings (R11)
- `accept`'s JSON carries them
- the landing's details show each warning after its command, and `land_signals()` adds it to the `checks` kind (R7)
- the approve prompt names the checks (R8)

`vet` reads only `problems` and is left alone. A `git merge-base` check already fails the read-only list (`$` or `(` outside single quotes), so `precheck` holds it and the `checks` signal is raised today whenever it hasn't passed. The added signal line therefore changes a batch's self-approval only when someone ran `factory.py accept` on the change before `land-check`. The test is a word match, so `git merge-base --is-ancestor`, a correct use, is warned about too. It is only a warning, and it says why.

**What doesn't change.** The read-only list (`landing.read_only_command()`) is unchanged, and so is autopilot's use of it. A check naming `"$SDLC_BASE"` holds a `$` outside single quotes, so like today's `merge-base` checks, `precheck` and autopilot hold it and the landing's `accept` runs it under the person's prompt. `accept` stays out of `ALLOW_RULES` and every `allowed-tools`. `templates/checks.md`, which `builder.md` embeds verbatim, is untouched, so `tests/test_defaults.py`'s pin holds and nothing irreversible is edited. The accept record (`build/land-accept.md`) keeps its shape.

**Boundaries.**
- *Always:* the script sets or clears `SDLC_BASE` for every check it runs, and a host's existing `checks.md` runs and is judged as today.
- *Ask first:* any change to the read-only list, to what a warning blocks, or to `templates/checks.md`.
- *Never:* refusing or skipping a check for naming `merge-base`, editing another change's `checks.md`, or reading `TRAIN_STATE` in `sdlc.py`.

## Contracts touched

- **The host-facing `checks.md` contract (REFERENCE.md):** a check is one `sh` block that exits 0 while the outcome holds and leaves the tree unchanged. This stays exactly true. The change only adds a variable a check may read, and a warning that never refuses (R2, R6).
- **Acceptance checks run only through `accept`, which is never pre-approved (`acceptance()`, `test_checks_is_allowed_and_accept_never_is`):** no new place runs a check. `--base` is a flag on the same command, and the approve prompt reads `checks`, which runs nothing.
- **`git.base`, never `main` in a git call (`test_no_git_call_names_main_itself`):** the default base is computed from `trunk`. Only the test fixtures and the builder's example of what *not* to write say `main`.
- **`factory.py` never imports `sdlc.py`; a run's records are read in `run_records.py` alone:** the factory passes a commit to `sdlc.py` of its own version through `_sdlc()`/`sdlc_path()`, so the flag always exists where it is passed. It reads warnings from `checks`'s JSON, with no copy of the parser. The train's state is read through `train.train_names()`, as the landing already does.
- **`tests/test_modules.py`'s placement rule:** `accept_base()` is called only from `factory.py`'s `_accept_attempt()`, so it lives in `factory.py`. `train.py` is not edited. If the test places it elsewhere, the plan follows the test.
- **The scripts run on Windows:** the value travels in the environment dict, the existing `subprocess.Popen` call keeps `encoding="utf-8"`/`errors="replace"`, and there is no `shell=True`. The new tests in `tests/test_acceptance.py` are marked `portable` where their neighbours are.
- **`[review] sensitive`:** `plugins/factory/scripts/landing.py` is edited (R7), so ship's review runs at full depth.
- **Skills (`tests/test_skills.py`):** ship's `SKILL.md` gains prose only, with no command, rule or WAIT change.
- **Nothing about a project (`tests/test_nothing_local.py`):** the example and the tests use neutral files (`aa.txt`, `<file>`). The other repo the intent mentions is never named.

No invariant needs to change.

## Alternatives rejected

- **A placeholder in the command (`{base}`), substituted before it runs.** The command the person approves would then differ from the one that runs, a check copied into a shell would break, and `{`/`}` are refused by the read-only list anyway.
- **A file the script writes holding the base.** Inside the tree it trips accept's own `left` rule. Outside it, the check must name an absolute path, which the read-only list refuses, and a stale file from a run before the stack is silently wrong.
- **A per-worktree ref (`refs/worktree/sdlc-base`) that checks name bare.** It would pass the read-only list, but it is a lasting write to git state at every accept. A ref left from an earlier run gives a by-hand run a stale base and a wrong pass with no error, which an unset variable never does.
- **Running the checks only before the stack (the subtraction the intent weighed).** The stacked rerun is what catches a change that breaks once it sits on another, so it stays.
- **Guidance alone.** There is no command a check could run to find "the stacked commit's parent" in every place it runs. Only the script that runs the check knows which place it is.
- **`sdlc.py` reading `TRAIN_STATE` itself.** This would give core a second reason to read the factory's train, for a value the factory already has in hand. `--base` keeps core unaware of trains and works for any caller.
- **Deriving the change's own commits from history** (the first commit that touches its folder, or commits by message). A change built by hand has no marked first commit, and an interactive rebase breaks any rule of that kind.
- **Reusing `SDLC_FORK`.** It is the round check's merge base, stripped by `child_env()` from every other child, and the merge base is exactly the value that is wrong as stacked. One name per meaning.
- **Refusing a `merge-base` check, or reporting it from `vet`.** The intent's constraint forbids refusing, and `vet --strict` refuses on anything it reports.
- **Rewriting the open changes' `checks.md` here.** Each folder lives on its own branch. Those changes see the warning when their checks are listed, and stay correct while they land alone or first.

## Verification

- `uv run --group dev pytest tests/test_acceptance.py -q`: green, including the R1–R3 and R6 tests.
- `uv run --group dev pytest tests/test_train.py -q -k "SDLC_BASE or sdlc_base or merge_base"`: R5's two runs. One lands both changes; the other ejects change 2 with `acceptance checks failed`.
- `uv run --group dev pytest tests/test_land.py tests/test_factory_loop.py -q`: R7 and R8, with every `tests/prompts/approve*.txt` unchanged.
- `uv run --group dev pytest -q -m portable`: what CI's Windows job runs, green.
- `./check.sh`: ruff, the format check, the suite and `claude plugin validate --strict`, all green (R12).
- `uv run --quiet --script scripts/sdlc.py accept NNN` from the change's worktree: the JSON's `base` is `git merge-base main HEAD`'s sha, and `warnings` is `[]` for this change's own checks.
- The person's, optional: in a real batch of two where the second change's check names `"$SDLC_BASE"`, watch the train's stacked `accept` pass, and see that the landing question's details for a change whose check names `merge-base` show the warning beside its command.

