---
id: 565
slug: remote-round-gate
kind: spec
created: 2026-12-25
updated: 2026-12-25
---

# 565 — Run the build-round gate on GitHub Actions, off this machine · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Nits taken in: 2026-12-24-13

The new tests go in `tests/test_remote_gate.py` unless another file is named. Every test is
offline. The mirror is a local bare repo reached through git's own `url.<base>.insteadOf`, with a
`pre-receive` hook that logs each ref pushed to it, and `gh` is a stand-in on `PATH` that answers
from a script and logs its arguments. No test reaches GitHub.

R1. `./check.sh` takes one new argument form, `--round --remote`. `--remote` alone, `--remote
--round`, `--rest --remote` and any other mix exit 2 with the usage line before any step runs.
Plain, `--round` and `--rest` run exactly the steps they run today. Checked by
`test_check_refuses_an_unknown_argument`, extended with those forms, and by
`test_check_runs_every_step_in_order`, `test_check_round_reaches_pytest_alone` and
`test_check_rest_runs_pytest_alone` in `tests/test_round_gate.py`, which stay as they are.

R2. `./check.sh --round --remote` runs `uv run --quiet --group dev python tests/remote_gate.py run`
first, and then does one of three things:
- The helper exits 0: only the two `claude plugin validate --strict` steps run, in order, and no
  ruff or pytest step.
- The helper exits 1 (the remote run was red): the gate exits non-zero and nothing else runs.
- The helper exits 75 (the remote couldn't run): the five steps of `./check.sh --round` run in
  order, `--round` on pytest, `SDLC_CPUS` honoured as today.

Checked by `test_check_remote_*` in `tests/test_round_gate.py`. They use the stand-in `uv`,
extended with a `STUB_EXIT` code for the helper's step.

R3. The mirror is named only by the clone's `git config gate.mirror`, as `<owner>/<name>`. If it
is unset, empty or not of that shape, `run` exits 75 with one line saying no gate mirror is set and
naming the key. It makes no `gh` call and no git write first. Checked by
`test_no_mirror_falls_back_before_anything_runs`, where the stand-in `gh` logs nothing and the bare
mirror receives nothing.

R4. `run` leaves the checkout as it found it, whatever its outcome (pass, red, fallback, budget
spent). `git status --porcelain=v1 -uall`, the real index file's bytes, `HEAD` and every local ref
(`git for-each-ref`) are identical before and after. The scratch commit's tree holds the staged
edits, the unstaged ones and the untracked files, and leaves out the ignored ones. Its one parent
is `HEAD`. Checked by `test_the_scratch_commit_is_the_worktree_and_moves_nothing`, which reads the
commit the bare mirror received. Checking what the mirror received keeps the expected value out of
the helper's own code.

R5. `run` pushes only to the mirror's URL, `https://github.com/<owner>/<name>.git`, and only refs
under `refs/gates/<login>/`. It never pushes to a remote named in the clone's config, `origin`
included, and never to `refs/heads/` or `refs/tags/`. When `run` ends, the ref it pushed has been
deleted again. Checked by `test_only_a_gate_ref_is_pushed_and_it_is_removed`: the hook's log holds
one create and one delete, both under `refs/gates/<login>/`, and the mirror's refs end as they
began.

R6. A refused push of the scratch ref is retried once. A second refusal exits 75, saying the push
was refused. Checked by `test_a_refused_push_is_retried_once`. A hook that refuses the first push
passes on the second. A hook that refuses every push gets exactly two attempts, then exit 75.

R7. Before pushing, `run` compares two blobs: the mirror's `main` copy of
`.github/workflows/gate.yml`, read with one `gh api` contents call, and the scratch tree's copy. If
the mirror's copy is missing or differs, `run` exits 75 with nothing pushed. The message says
which, and names `docs/CONTRIBUTING.md`'s step for updating the copy. Checked by
`test_a_stale_mirror_workflow_falls_back`.

R8. The dispatch passes four inputs: `ref` (the scratch commit's sha), `id` (the gate's id), and
`changed` and `changed_set`. `changed` holds only those lines of `SDLC_CHANGED` that are a trigger
in `round_gate.TRIGGERS`. `changed_set` is `false` when `SDLC_CHANGED` is unset. On the runner,
`shard` sets `SDLC_CHANGED` from these two inputs, or leaves it unset. So `round_gate.left_out()`
gives the same files on the runner as it would locally. Checked by
`test_the_runner_leaves_out_what_the_round_would`, over these cases:
- `SDLC_CHANGED` unset;
- set and empty;
- only non-trigger paths;
- each trigger alone;
- a mix of trigger and non-trigger paths, at the size `CHANGED_MAX` allows.

R9. `tests/remote_gate.py shard <i> <n>` runs pytest (`-q -n auto --dist worksteal --round`) on
shard `i`'s test files. The split works as follows:
- It covers every file pytest's default `python_files` patterns match under `testpaths`, each in
  exactly one of the `n` shards.
- It is the same on every runner for the same tree and inputs.
- It is greedy by file size, largest first, with each file in `left_out()` weighing nothing.

Checked by `test_every_test_file_is_in_exactly_one_shard` and `test_the_split_is_deterministic`.

R10. The run is found by its `run-name` (`gate <id>`) and polled through `gh run view --json`, at
least `POLL` (30 s) apart. `gh run watch` is never used. Checked by `test_polls_are_spaced`, with the
helper's clock and sleep stood in.

R11. The remote verdict is read from the jobs' steps:
- Exit 0 when every job and every step concluded `success`.
- Exit 1 when any job's gate step (`ruff check`, `ruff format --check` or `pytest`) concluded
  `failure`.
- Exit 75, saying why, in every other case: a setup step failed, the run was cancelled, it failed
  to start (`startup_failure`), a job ran no steps (an exhausted minutes quota), the run was never
  found, or no job left `queued` within `START_WAIT` (5 min). In each of these the run is cancelled
  if it is still going.

Checked by `test_the_verdict_by_how_the_run_ended`. Its run shapes are taken from the fields `gh
run view --json jobs` returns.

R12. On a red run, `run` prints, from `gh run view --log-failed`:
- the failed gate steps' log lines, with the job, step and timestamp prefixes and ANSI escapes
  removed;
- then a summary of at most 60 lines: pytest's `FAILED`/`ERROR` lines, ruff's findings and
  `Would reformat:` lines;
- then a last line naming the run's numeric id.

So the gate record's 80-line tail names the failing tests. Checked by
`test_a_red_run_ends_with_its_failures`, built from the tab-separated shape `--log-failed` prints.

R13. Nothing `run` prints names the mirror. Every `<owner>/<name>` and every mirror URL in any line
it prints, its own or passed through from git or `gh`, is replaced by `the gate mirror`. Checked by
`test_output_never_names_the_mirror`, where the stand-ins echo the mirror's name and URL on stderr.

R14. The remote attempt is held to `BUDGET` (15 min), from the push to the verdict. Past it, the
run is cancelled, the ref deleted, and `run` exits 75 so the local round gate runs. Every job in
`gate.yml` has `timeout-minutes` no longer than `BUDGET`. `BUDGET` plus 15 min is at most
`factory.py`'s `GATE_TIMEOUT`, so the local gate after a fallback still fits. Checked by
`test_a_spent_budget_cancels_and_falls_back`, with the clock stood in, and by
`test_the_budget_leaves_room_for_the_local_gate`, which reads `GATE_TIMEOUT` from the factory's
script loaded by path and `timeout-minutes` from `gate.yml`.

R15. SIGTERM, SIGINT and SIGHUP all cancel the run, delete the ref and exit. SIGKILL can't be
caught, and it is what a factory timeout sends to the gate's process group. So each `run` first
deletes its own login's refs under `refs/gates/<login>/` whose stamp is older than `STALE` (2 h).
It never touches another login's refs, or a fresh one of its own. Checked by
`test_a_signal_cancels_and_removes_the_ref`, a real process sent SIGTERM mid-poll, and by
`test_stale_own_refs_are_swept_and_no_other`.

R16. `.github/workflows/gate.yml` meets these conditions:
- It runs on `workflow_dispatch` alone.
- It has `permissions: contents: read` and no `secrets.` reference.
- It sets `run-name` from the `id` input.
- It has a four-way matrix with `fail-fast: false`.
- No `run:` line holds `${{ inputs.` or `${{ github.event`: the inputs reach the steps through
  `env:`.
- Its gate steps are named as R11 reads them.
- Ruff runs on shard 1 alone.

Checked by `test_the_gate_workflow_is_read_only_and_dispatch_only`, which reads the file. Its
actions are pinned by commit, and `test_every_action_is_pinned_to_a_commit` (`tests/test_ci.py`)
already covers every workflow file.

R17. `tests/remote_gate.py` is in `tests/test_windows.py`'s `SCRIPTS`. So that file's existing
checks hold for it: every text `subprocess.run` names `encoding="utf-8"`, every text write passes
`newline="\n"`, and nothing uses `shell=True`. Checked by those tests once the file is listed.

R18. `.sdlc/config.toml`'s `round_check` is `./check.sh --round --remote`, with its comment saying
how it runs. `land_rest` is unset there, so a landing that stands on a round attempt runs `check`
in full on this machine. Checked by the `checks.md` section *The round gate runs remote and the
landing runs in full*.

R19. The docs say how this repo's round gate runs:
- `docs/CONTRIBUTING.md`, *The gate*:
  - the `--round --remote` line in its command block;
  - what runs where;
  - the `gate.mirror` key and the fallback;
  - the step that updates the mirror's copy of `gate.yml`;
  - how to protect the mirror's `main`.
- `docs/CONTRIBUTING.md`'s *Design philosophy* gate paragraph: `./check.sh` stays offline, and the
  remote round gate falls back rather than skipping.
- `.sdlc/SDLC.md`, *The gate and the slow gate* and *Checks only a person runs*.

None of these names the mirror. Checked by the `checks.md` section *The docs say where the round
gate runs*, which greps each file for `gate.mirror` and `--remote`. A grep finding the mirror's name
fails it.

R20. *Design philosophy* in `docs/CONTRIBUTING.md` opens by pointing at the *Principles* in
`.sdlc/PRODUCT.md` (nit 2026-12-24-13). Checked by the `checks.md` section *Design philosophy
points at the Principles*.

R21. The change touches no plugin code or shipped doc: nothing under `scripts/`, `skills/`,
`agents/`, `hooks/`, `plugins/`, `guide/`, `defaults/` or `templates/`, and not
`.github/workflows/check.yml`. Checked by the `checks.md` section *Nothing in the plugin changes*,
an empty `git diff --name-only` of those paths against the merge base.

## Design

**Where it lives.** `tests/remote_gate.py` sits beside `tests/round_gate.py` and imports it for
`TRIGGERS` and `left_out()`. It uses only the standard library, `git` and `gh`, and has two
subcommands:
- `run`, the local side, which `check.sh --round --remote` calls;
- `shard <i> <n>`, the runner side, which `gate.yml` calls.

It is this repo's own gate tooling, never plugin code, and runs under `uv run --quiet --group dev
python`, as the gate's other steps do. Exit codes:
- 0: the remote gate passed;
- 1: the remote gate was red;
- 2: usage;
- 75: the remote couldn't run (`EX_TEMPFAIL`). The 75 is distinct from the stand-in `uv`'s exit
  3, which means a red step.

**`check.sh`.** The argument `case` gains `2:--round --remote`. In that mode `check.sh` runs the
helper, captures its status without tripping `set -e` (`|| status=$?`), and branches as R2 says.
The fallback runs the same lines `--round` runs, so the two can't drift. Every other mode is
untouched (R1).

**`run`, step by step:**

1. **Mirror.** It reads `git config --get gate.mirror` and checks its shape. If that fails, it
   exits 75 (R3). The setting is per clone and shared by every worktree, since `git config`
   without `--worktree` writes the common config. It is never committed, so a contributor without
   access never meets it.
2. **Identity and sweep.** It reads the login once with `gh api user --jq .login`. It lists
   `refs/gates/<login>/*` with `git ls-remote` and deletes the stale ones (R15). Ref names are
   `refs/gates/<login>/<UTC stamp>-<8 hex>`, and the tail is the gate's `id`. That is the notes'
   per-person naming, without the change and attempt, which the helper can't know.
3. **Scratch commit.** It copies the real index into a temp directory (`tempfile`, under `TMPDIR`,
   which `SDLC_SCRATCH` may set), then runs `git add -A` and `git write-tree` with
   `GIT_INDEX_FILE` pointing at the copy. This is the method `factory.py`'s `worktree_tree()` uses,
   copied here because the plugin's script is not imported by this repo's tooling. Then it runs
   `git commit-tree <tree> -p HEAD -m "gate <id>"`. No branch, index or `HEAD` moves (R4), and
   `git gc` prunes the commit later.
4. **Workflow check.** It compares `git hash-object` of the scratch tree's `gate.yml` (`git
   rev-parse <tree>:.github/workflows/gate.yml`) with the blob sha the contents API gives for the
   mirror's `main` (R7). This is how the notes' "keep `gate.yml` in the source repo" is held to:
   `workflow_dispatch` runs the workflow file of the ref it is dispatched on, which must be a
   branch or tag, so the run's YAML is always `main`'s. The design keeps that YAML thin (setup,
   then `shard` from the checked-out tree), so the steps that judge the code are the scratch
   commit's own. A change that edits `gate.yml` runs its round gates locally until the person
   updates the mirror's copy.
5. **Push.** It runs `git push --no-verify <url> <sha>:refs/gates/<login>/<id>`, with
   `credential.helper` set for that call alone to `!gh auth git-credential`, so the push uses the
   `gh` login. It retries once (R6). `--no-verify` keeps this repo's own git hooks from running on
   a scratch push.
6. **Dispatch and find.** `gh workflow run gate.yml --repo <mirror> --ref main` with the inputs R8
   names. Then `gh run list --workflow gate.yml --event workflow_dispatch --json ...`, polled every
   `POLL` seconds, until a run's title is `gate <id>`. `gh workflow run` gives no run id, which is
   why the id goes in `run-name`.
7. **Poll.** `gh run view <run> --json status,conclusion,jobs` every `POLL` seconds (R10), within
   `START_WAIT` for the first job to start and `BUDGET` overall (R14). At about two calls a poll,
   five gates at once stay far inside the API's 5,000 calls an hour.
8. **Verdict and output.** Read as R11 says. On red, the failed logs and summary are printed as R12
   says. Every line printed goes through one function that replaces the mirror's name (R13). This
   matters because the factory commits the gate record's tail with the change, and the change
   reaches the public repo at close. The record names the run by its number alone.
9. **Cleanup.** A `finally`, and handlers for SIGTERM, SIGINT and SIGHUP, cancel a run still going
   (`gh run cancel`) and delete the ref (`git push --no-verify <url> :<ref>`). A failed delete is
   left to the next sweep and never changes the verdict.

**`gate.yml`.** It is `workflow_dispatch` with the inputs `ref`, `id`, `changed` and
`changed_set`, `run-name: gate ${{ inputs.id }}`, and `permissions: contents: read`. One job runs
on `ubuntu-latest` with `timeout-minutes: 15` and `strategy.matrix.shard: [1, 2, 3, 4]`,
`fail-fast: false`. Its steps:
1. checkout at `inputs.ref` (via `env`, R16);
2. `setup-uv` with its cache;
3. git's user set, as `check.yml` does;
4. `uv sync --group dev`;
5. `playwright install --with-deps --only-shell chromium`, so the `browser` tests run rather than
   skip;
6. on shard 1 alone, steps named `ruff check` and `ruff format --check`;
7. a step named `pytest` that runs `uv run --group dev python tests/remote_gate.py shard ${SHARD}
   4`, with `SHARD`, `CHANGED` and `CHANGED_SET` given through `env`.

The actions are pinned to the same commits `check.yml` uses. The scratch ref is not under
`refs/heads/`, so no `push` workflow in the scratch commit (`check.yml`'s `branches: ['**']`)
fires on the mirror. On the public repo, `gate.yml` can be dispatched only by someone with write
access, and it only reads.

**What runs where.**
- On Actions: the round's `ruff check`, `ruff format --check` and `pytest --round`.
- Locally:
  - the two validates, which no runner has the CLI for and which take seconds;
  - the landing's full `check`, and the bisect gate where it exists;
  - the builder's and reviewers' own commands;
  - acceptance checks and ship by hand.
- Unchanged: CI's `check.yml`.

The factory still holds the round gate's 3/4 weight of `[machine] slots` while the remote run
goes, since it takes the slot before it runs the command. The measured fit lowers that weight
once enough runs show the gate uses little of the machine, with no plugin change.

**The landing.** A round attempt's `Command:` is `./check.sh --round --remote` and its scope is
`round`, so `train.reusable_gate()` would let a lone landing stand on it, and `land_rest_for()`
would then run only `./check.sh --rest` locally. The rest of the suite would then have run only
on Linux before landing, and the intent's "everything that lands is still gated on this machine"
would be false for those landings. With `land_rest` unset (R18), `land_rest_for()` returns
None, and the landing runs `check` in full here, as the factory does for any host without the key.
`./check.sh --rest` itself is unchanged (the intent's constraint) and still runs by hand.

**Patch rounds** use `round_check` too (`_patch_command()`), so they run remotely as well, with the
same fallback.

## Contracts touched

- **Only the named steps push** (`AGENTS.md`). The rule covers the plugin's skills and core
  scripts. `test_only_the_named_steps_push` scans `skills/` and `scripts/`, and this change adds
  nothing to either (R21). The push here is this repo's own gate command, which the factory runs
  as the host's `round_check`, as it runs any host command, with no question. It needs none, for
  these reasons:
  - It is opt-in per clone: no `gate.mirror`, no push (R3).
  - It goes only to that private mirror, and never to `origin` or a branch or tag (R5).
  - Its ref is removed when the run ends, and an orphan is swept within a gate or two (R15).
  - It triggers nothing but the run it dispatches (R16).

  That makes it state like the gate's records, not a publish. The *Principles*' "the named pushes"
  stay the plugin's. The policy doc is not changed.
- **Nothing public names the agent; run records never reach a public repo; nothing about a
  workspace.** The scratch commit carries the change's folder, run records included, so it goes to
  the private mirror alone (R5), with the neutral message `gate <id>` under git's configured user.
  The gate record that is committed and pushed at close holds no mirror name or URL (R13). No file
  the change adds names the mirror or a home path, and `tests/test_nothing_local.py` scans them
  all.
- **The gate's verdict is its exit code and an unchanged tree** (`_gate_step()`). The helper writes
  only a temp index outside the tree (R4) and exits as the local gate would (R2, R11).
- **The gate is offline** (`guide/process.md`, *Stage 4*; *Design philosophy*). The guide's worry is
  a gate that gets skipped and then reports green from memory. `[commands] check`, `./check.sh`,
  stays offline. The round gate's remote form needs the network but never skips: anything short of
  a run that reached its gate steps falls back to the local round gate (R2, R11). This is this
  repo's answer, said in `.sdlc/SDLC.md` (R19). The guide is unchanged.
- **This repo's process docs hold only its answers** (`tests/test_defaults.py`). The edits to
  `.sdlc/SDLC.md` go under its existing *The gate and the slow gate* and *Checks only a person
  runs* blocks and restate none of the guide.
- **The scripts run on Windows.** R17 puts the helper under `tests/test_windows.py`'s checks. Its
  pure functions' tests (split, reduced `changed`, log reading, redaction) are marked `portable`.
  The ones that use shebang stand-ins are not.
- **CI's supply chain** (`tests/test_ci.py`). `gate.yml` pins every action by commit with its `#
  v<version>` comment.
- **Mechanism vs. policy.** Nothing in the plugin learns about remote gates. A host that wants one
  writes its own `round_check`.
- **`[review] sensitive`** names `check.sh` and `.github/workflows/`, so this change gets the deep
  review. `tests/remote_gate.py` is not listed (see the questions).

## Alternatives rejected

- **Firecracker, Temporal and their peers.** Firecracker is a VMM that needs Linux with KVM, not a
  service. Temporal and its peers are durable-execution engines with no compute of their own.
- **Fly.io, Northflank, E2B, Morph, Blacksmith.** Younger providers, so the riskier long-term bet.
- **AWS CodeBuild or EC2 spot.** More infrastructure than this needs. GitHub Actions is already
  this repo's CI and host, with no servers to run.
- **The public repo's free 4-vCPU runners.** Every gate's tree would publish work in progress and
  the change's run records.
- **Pushing the scratch commit as a branch on the mirror,** so that dispatching on it would run its
  own `gate.yml`. That breaks the intent's "never to a branch". It would also fire every `push`
  workflow in the commit, `check.yml` included, on the mirror's minutes.
- **A reusable workflow called at the scratch ref.** GitHub takes no expression in a `uses:` ref, so
  `main`'s YAML can't name the commit's.
- **Updating the mirror's `main` from the helper when `gate.yml` differs.** That would be a branch
  push no question stands behind. A stale copy falls back instead, and the person updates it.
- **`[commands] round_check_remote`, a factory change that goes remote only when the gate would
  wait.** The pilot beat even an idle local round gate (about 5.4 min against 6.5), so the static
  form is simpler and no slower. It is left for later, if idle-machine gates come out slower.
- **Making the landing's `check`, `land_rest` or the bisect gate remote.** The landing gate never
  waited, so it would save nothing and would take landing off this machine. The bisect gate runs
  seconds of tests, which the push and runner start would outweigh.
- **Keeping `land_rest`.** Lone landings would then stand on Linux-only runs of most of the suite
  (Design, *The landing*).
- **Making `--rest` run in full after a remote round,** through a marker the helper leaves. That
  changes what `--rest` does, against the intent's constraint. Since every round would be remote,
  it also comes to the same thing as unsetting the key, with more machinery.
- **Splitting by measured durations.** It would bring a run to about 4.5 min, but needs a committed
  durations file, kept up to date, or artifacts brought back from each run. Splitting by size, with
  the round's left-out files weighing nothing, is deterministic and needs no upkeep. Durations can
  come later.
- **An environment variable or a gitignored file for the mirror.** A variable has to be in
  whatever environment starts each factory session. A gitignored file lives in one checkout, and
  worktrees don't share it. `git config` is per clone, shared by every worktree, and never
  committed.
- **`gh run watch`.** Its 3 s default would spend the API's hourly calls across five gates.
- **The subtraction.** Lowering the round gate's `[machine]` weight, or leaving more tests out
  under `--round`, would only move the contention or the coverage. The gate's cost is its tests'
  CPU here, which only running them elsewhere frees.

## Verification

Run by the factory with no person present:

```bash
./check.sh                                            # green, with tests/test_remote_gate.py in it
uv run --group dev pytest -q tests/test_remote_gate.py tests/test_round_gate.py tests/test_ci.py tests/test_windows.py
uv run --group dev pytest -q -m portable              # the helper's portable tests pass here too
```

Healthy: all pass. The `checks.md` sections named in R18–R21 exit 0.

The person's, since each spends runner minutes on the private mirror or needs its settings
(`.sdlc/SDLC.md`, *Checks only a person runs*, R19):

1. Update the mirror's `main` copy of `gate.yml` by the step `docs/CONTRIBUTING.md` gives. Protect
   the mirror's `main`. Then set `git config gate.mirror <owner>/<name>` in the clone.
2. In a change's worktree: `SDLC_CHANGED=README.md ./check.sh --round --remote`. Healthy:
   - lines saying the ref was pushed and the run started, then a PASS naming the run's number in
     about 5–7 min, then the two validates, and exit 0;
   - `git status` and `git log -1` as before;
   - `git ls-remote https://github.com/<owner>/<name>.git 'refs/gates/*'` printing nothing.
3. Add a failing assertion to one test and rerun. Healthy: exit 1, the last lines naming the
   failing test in a `FAILED` line, then the run's number, and no mirror name anywhere in the
   output.
4. Run `git config --unset gate.mirror` and rerun. Healthy: one line saying no gate mirror is set,
   then the local `--round` gate's five steps.
5. After the change lands, a factory round's gate record shows `Command: ./check.sh --round
   --remote`, a `Seconds:` of about 300–420, and the landing's gate runs `./check.sh` in full.

Questions resolved and left open:

**Resolved, from the code:**
- **Where the mirror is named:** `git config gate.mirror`. It is per clone, shared by every
  worktree, never committed, and falls back when unset (R3). A variable would have to be in every
  session's environment, and a gitignored file stays in one checkout.
- **The push no question stands behind:** state, not a publish. It is bounded by R3, R5, R6, R13
  and R15 (Contracts). The `AGENTS.md` invariant covers only `skills/` and `scripts/`, which this
  change doesn't touch.
- **The split:** by file size, greedy, four shards fixed in `gate.yml`'s matrix, with the round's
  left-out files weighing nothing (R9). Measured durations are rejected for now.
- **How a red run's output reaches the builder:** the failed gate steps' logs, cleaned, then a
  summary of the `FAILED`/`ERROR`/ruff lines, ending on the run's number (R12). The 80-line tail
  `GATE_TAIL` keeps the summary.
- **A dispatchable `gate.yml` on the mirror while each run uses the commit's:** `workflow_dispatch`
  only runs a branch's or tag's YAML. So `main`'s copy stays thin, `shard` runs from the checked-out
  scratch commit, and a copy that differs from the tree's falls back (R7).
- **`SDLC_CHANGED`:** passed as a dispatch input, cut to only the trigger paths, at most the
  handful `TRIGGERS` names, so no input limit is near. `changed_set` keeps "unset" apart from
  "empty" (R8). That also explains the pilot's missing deselected count: it gave `changed` empty,
  which this design no longer confuses with unset.
- **"A timed-out or killed gate cancels its remote run and removes its ref" (intent).** A factory
  timeout sends SIGKILL to the whole process group (`_kill_group()`), and nothing can catch that.
  The design stays within the intent's purpose in three ways:
  - its own `BUDGET` ends the remote attempt well before `GATE_TIMEOUT`;
  - catchable signals clean up;
  - job `timeout-minutes` bounds an orphan run, and the next gate sweeps its ref (R14, R15).

**Left for the person:**
- **Unsetting `land_rest` (R18).** This is where the design departs from the intent's wording. The
  intent says `land_rest` "stays local". The notes say a macOS-only failure "first shows at the
  landing gate". But with `land_rest` set, a lone landing would stand on the remote round attempt
  and run only `--rest` here, so most of the suite would never run on macOS before landing. Two
  choices:
  - **Unset it (drafted):** every landing runs `./check.sh` in full here, about 7 min against the
    remainder's few, and landing gates have never waited.
  - **Keep it:** lone landings stay fast, the main suite runs only on Linux before they land, and
    the intent's "everything that lands is gated on this machine" stops being true for them.
- **Fallback timings:** `START_WAIT` 5 min, `BUDGET` 15 min, `STALE` 2 h. A longer `BUDGET` rides
  out GitHub queueing at 20 jobs. A shorter one leaves more of `GATE_TIMEOUT`'s 30 min for the local
  gate after a fallback.
- **The mirror's name.** The intent names it. I left it out of the spec, and R13/R19 keep it out of
  the docs and gate records, so that a committed, public file doesn't point at a private repo. If
  you want the docs to name it, R19's grep changes.
- **`tests/remote_gate.py` in `[review] sensitive`.** `check.sh` and the workflows are there "as
  the gates themselves", and the helper is part of the gate, so listing it would get it the deep
  review. I didn't add it, since the intent didn't ask for it.
- **The bisect gate (564)** isn't in this checkout: no `bisect_check` key or code here. The design
  leaves it local by not touching it, and says nothing more of it.

**Nits:**
- Took 2026-12-24-13 (S, docs). R19 already edits *Design philosophy*'s gate paragraph, so its
  pointer to the *Principles* is R20.
- No other nits were offered.

**Design notes:**
- Every decision is taken or rejected above:
  - providers, the public repo and AWS: Alternatives rejected;
  - the private mirror, the scratch commit by `commit-tree` and only the round gate remote: R4, R5
    and Design;
  - static over `round_check_remote`: Alternatives rejected;
  - polling at 30 s: R10;
  - per-login refs: R5 and R15;
  - `gate.yml` kept in the source repo: R7;
  - protecting the mirror's `main`: Verification and R19, the person's step;
  - what runs where: Design.
- **Not taken:** the notes' remark that a private host repo needs no mirror. It concerns hosts, and
  this change adds nothing to the plugin.
- **Unread:** the pilot's `gate.yml` on the mirror's `main`, which isn't in this checkout. I used
  the notes' account of it.
