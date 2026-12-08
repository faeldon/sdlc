---
id: 313
slug: host-skill-cases
kind: spec
created: 2026-12-08
updated: 2026-12-08
---

# 313 — A host declares its own skills' cases, and ship and the landing run them · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

Each one names the test that fails without it. Tests that call a host's `scope` or `run` use a fake script in a scratch repo that prints a fixed JSON or note line, so no requirement needs a paid run. "A host" here means a repo where `_own_repo()` is false, or where `evals/` is missing.

1. R1. `CONFIG_KEYS` gets a `cases` section with two string keys, `scope` and `run`, both `None` by default. Run on a config holding `[cases] scope = "…"` and `run = "…"`, `sdlc.py config` gives no `unknown section [cases]` warning and shows both values. A test in `tests/test_config_resolution.py` fails if the warning comes back or a value is dropped. A value that isn't a string warns `cases.scope must be a string` (the existing `_apply_config()` branch).
2. R2. If only one of `scope` and `run` is set, `load_config()` warns `cases.scope and cases.run go together: neither is read`, and `_cases_report()` treats `[cases]` as unset. A test fails if a half-set table runs anything or warns nothing.
3. R3. In a host with no `[cases]`, `_cases_report()` returns exactly `{"available": False}` and starts no subprocess. `cases`, `preflight`'s `cases` part and `run-cases` (`skipped: this repo has no skill cases`) print what they print today. A test fails if it sees a subprocess start, using a spy on `subprocess.run` around `_cases_report()` and `cmd_preflight()`, or if their output for this case changes.
4. R4. `[cases]` is read only from the base branch's config (`_config_at(main_root, trunk)`), never from the change's checkout. Two tests fail otherwise:
   - a change that adds `[cases]` on its own branch still gets `available: false`;
   - a change that edits `cases.scope` on its branch runs the base branch's command.

   If `_config_at()` returns `None` (no ref, or a config that won't parse), `[cases]` is treated as unset.
5. R5. In the plugin's own repo, with `evals/` present, nothing changes. `_cases_report()` takes the `evals/` path even when the base config sets `[cases]`, and no host command runs. A test sets both and fails if `scope` runs, or if the report lacks `case_tags()`'s `cases`. The existing tests in `tests/test_evals.py`, `tests/test_findings.py` and `tests/test_land.py` pass unchanged.
6. R6. For a change in a host with `[cases]`, `_cases_report(root, path)` runs `scope` once:
   - `{base}` is replaced by the merge-base sha that `changed_paths()` diffs from;
   - it runs through `_sh()`, from the change's checkout (`checkout_of(path)`), with `encoding="utf-8"`, `errors="replace"`, `stdin=DEVNULL` and a timeout of `CASE_SCOPE_TIMEOUT` (60 s);
   - it reads stdout as `{skills, cases: [{name, suite, allowance}], cap_usd}`.

   The report is then `{available: true, source: "host", skills, scope: [case names in order], cases: {name: {suite, allowance}}, cap_usd}`. A test with a fake `scope` fails if:
   - the command doesn't get the merge-base sha;
   - it runs from somewhere other than the checkout;
   - any of those fields is missing.
7. R7. Without a change (`cases` with no id, `status`'s `cases_nudge()`, release's report), a host's report is `{available: true, source: "host"}`, `scope` doesn't run, and `cases_nudge()` returns `None`. A test fails if `scope` runs on any of those three paths.
8. R8. A `scope` that fails is reported as unread, never as an empty scope. This covers a non-zero exit, a timeout, an `OSError`, stdout that isn't a JSON object, `cases` that isn't a list of objects each with a string `name`, or a `cap_usd` that isn't a non-negative number. The report is then `scope: []` and `unread: "<why>"`. `preflight` adds no problem for it and still exits 0 on it. One parametrised test per failure fails if `unread` is missing, or if `preflight`'s exit or `problems` change.
9. R9. `preflight`'s `cases` part has `cap_usd` whenever `scope` is set: the host's from `scope`, and the plugin's own as the number from `CASE_CAP["change"]` (5). A test fails for either repo if it's missing.
10. R10. `SHIP_BRANCHES["cases.md"]` applies when the cases part is `available` and has a non-empty `scope` or an `unread`. `cmd_ship()` then refuses to stamp a change whose `findings.md` has no `Skill evals:` line, and the refusal names the change and the note to add. Tests in `tests/test_findings.py` fail if a host change with cases in scope, or with an unread scope, either ships without the note or misses the branch. They also fail if a host change whose `scope` printed an empty `cases` list gets the branch.
11. R11. `run-cases <id>` in a host runs `scope` again, fresh, behind its own prompt.
    - If `scope` names no case, it prints `skipped: no case covers the skills this diff touches`, makes no folder and exits 0.
    - If `scope` is unread, it prints `skipped: the host's scope failed: <why>` and exits 0.
    - Otherwise it makes a fresh folder with `_case_run_dir()` and writes `scope.json` there: `{scope: "change", change, cases, source: "host", skills, cap_usd}`. It then runs `run` with `{base}` as the merge-base sha and `{out}` as the folder's absolute path, through `_sh()` from the change's checkout, with `encoding="utf-8"`, `errors="replace"` and `stdin=DEVNULL`.

    A test fails if `run` doesn't get both placeholders, or if no `scope.json` is written before `run` starts.
12. R12. `run-cases` takes only the last non-empty line `run` prints to stdout, and only when it matches `CASES_RE`:
    - A `ran` note is the `note`. If it has no `run:` part, `run-cases` appends `; run: <folder, relative to the main checkout>`. The `failed`, `environment` and `passed_on_rerun` lists are read from the note with a new `cases_note_lists()`. That function is factory's `read_cases_note()` parse moved into core, and a test pins the two to agree on the same lines.
    - A `skipped` note is a skip with the host's why.
    - Any other last line, or none, is `skipped: the host's run printed no Skill evals note (exit <n>): <last line>`.

    Tests fail if a note-less run reads as passed, if the appended `run:` is missing, or if the two parses disagree.
13. R13. How `run`'s exit is read:

    | `run` exit | `run-cases` result | `run-cases` exit |
    |---|---|---|
    | 0, `failed` list empty | passed | 0 |
    | 0, `failed` list not empty | failed | 1 |
    | 1, `failed` list not empty | failed | 1 |
    | 1, `failed` list empty | `inconclusive: true` | 1 |
    | 2 | `skipped: the host's run refused {out}: it was reused` | 0 |
    | anything else, or no note | skipped with the exit code | 0 |

    The JSON has `passed` (false whenever the exit is 1), `failed`, `environment`, `passed_on_rerun`, `note` and `run`. A test runs one fake `run` per row and fails on any wrong field or exit.
14. R14. `run-cases --full` in a host prints `skipped: a host's [cases] runs a change's scope only`, runs nothing and exits 0. A test fails if it runs `scope` or `run`.
15. R15. `run` is never pre-approved. `cases` and `run-cases` stay out of `READ_ONLY`, `ALLOW_RULES` and every skill's `allowed-tools` (the existing tests in `tests/test_skills.py`). `preflight`, `status`, `config` and `ship` never start `run`: a spy test calls each with `[cases]` set and fails if anything but `scope` runs.
16. R16. The factory's landing shows and gates a host's cases the way it does the plugin's own:
    - `_cases_part()` takes `cap_usd` from `preflight`'s cases part, falling back to `factory.CASE_CAP_USD`.
    - The question's total ceiling is the sum of the changes' caps, not `CASE_CAP_USD` times the number of changes.
    - `_land_readiness()` adds `cases` to `before`, and `land_signals()` adds a `cases` signal, when the scope is non-empty or `unread`.

    Tests in `tests/test_land.py` fail if:
    - a host change with a $2 cap shows $5;
    - a batch with $2 and $3 caps shows anything but $5;
    - an unread scope skips the `cases` step;
    - `by=auto` lands such a change without the person.
17. R17. `_case_failures()` reads a host run's `scope.json`, which has no `verdicts`, as the note's failed cases with empty grader lists, never as an exception. A test in `tests/test_land.py` fails otherwise.
18. R18. Retro's surface and prose sizes count a host whose base branch sets `[cases]` like the plugin's own repo: `cases`, `run-cases` and ship's `cases.md` are listed (`OWN_REPO_COMMANDS`, `OWN_REPO_BRANCHES`, through one predicate in `sdlc.py`, `has_cases()`). A host without `[cases]` still lists none. `test_a_host_never_lists_the_skills_cases` gets a second case, and a new test fails if a `[cases]` host's surface leaves them out.
19. R19. Docs:
    - `docs/REFERENCE.md`'s config block holds `[cases]` with `scope` and `run`. Its placeholder list says what `{base}` and `{out}` are, the shape `scope` must print, the note `run` must end with, and the exit codes.
    - `skills/ship/cases.md` names `cap_usd` for the cap instead of a fixed $5, and says the suite is either the plugin's `evals/` or the host's `[cases]`.
    - `AGENTS.md`'s *The skills' cases* paragraph stops saying "in this plugin's repo only".

    A test fails if `REFERENCE.md`'s block lacks `scope =` or `run =` under `[cases]`, or if `cases.md` names a dollar figure. `test_every_key_has_a_reader` passes with `cases.scope` and `cases.run`.

## Design

**Two sources behind one report.** `_cases_report(root, path)` stays the one function every reader goes through: `cmd_cases()`, `cmd_run_cases()`, `cmd_preflight()`, `cmd_ship()`'s refusal, release's report and `status`'s nudge. It decides the source in order:

1. The plugin's own repo with `evals/` present: today's path, untouched, plus `cap_usd` (R5, R9).
2. Otherwise, the base branch's `[cases]` with both keys set: the host path. A new `_host_cases(home, trunk)` reads it once with `_config_at()` (R4).
3. Otherwise `{"available": False}` (R3).

`has_cases(home)` is the yes/no form of that decision. Retro calls it through its binding as `sdlc.has_cases`, in place of its `_own_repo()` checks on the cases surface (R18).

**The host path.**
- **The scope.** `_host_scope(checkout, merge_base, command)` runs `scope` (R6) and returns the parsed scope, or `unread` and why (R8). It uses the merge base `changed_paths()` already computes, so the host's `{base}` means the same commit the plugin's own scope diffs from.
- **The run.** In `cmd_run_cases()`, a host branch reuses `_case_run_dir()` for the folder and the existing `write()` for `scope.json`. It then runs `run` (R11) and reads only its last line (R12, R13). `claude plugin eval`, `cases_argv()`, the reruns, `_keep_traces()` and `case_verdicts()` stay the plugin's alone: the host's runner owns its reruns, its traces and its verdicts, and sdlc trusts only its note.
- **The note's lists.** `cases_note_lists(line)` is the parse of a `Skill evals:` line. `factory.py`'s `read_cases_note()` already holds the same parse; a test pins the two together, as `cases_failures()` is pinned today.

**The cap.** `cap_usd` is shown, never enforced, because sdlc has no way to enforce it. The plugin's own cap is enforced by passing `--max-cost-usd` to `plugin eval`. A host's `run` gets only `{base}` and `{out}`, so its spending is its own. The cap flows from `scope` into `preflight`'s cases part, then the run's `scope.json`, then the landing's question (R9, R16), so the person sees the host's ceiling before the prompt.

**Ship.** `cmd_ship()` needs no new logic. Its refusal already keys on `_cases_report(...).get("scope")`, widened to `or .get("unread")`. `SHIP_BRANCHES["cases.md"]` gets the same widening (R10). `cases.md` keeps its flow: show the scope and cap, run `sdlc.py run-cases <NNN>` behind the harness's prompt, write the `note`, make each failed case an Important finding. It adds one line: an `inconclusive` run with no failed case is one Important finding of its own (R13).

**The factory.** `factory.py cases` already runs `sdlc.py run-cases <change>` and writes whatever `note` it prints. So the host path reaches it with no change to `factory.py` beyond the pinned parse. `landing.py` changes in three places (R16):
- `_cases_part()`'s cap;
- `_question_text`'s total ceiling;
- one helper, `_cases_due(pre)`, meaning a non-empty scope or an `unread`, used by `_land_readiness()`, `land_signals()` and `ready`'s list.

Autopilot already holds any change with a `cases` signal (`autopilot.py`, "skills' cases are in its scope: they never run unattended"), so it needs no edit.

**Edge cases the requirements name:**
- A half-set table warns and is unset (R2).
- A `scope` that times out or prints junk fails closed, as unread (R8).
- A `run` that prints no note is a skip, never a pass (R12).
- An exit of 2 is a skip, since sdlc always gives a fresh `{out}` and a 2 means something else went wrong (R13).
- `--full` has no meaning for a diff-scoped host suite (R14).
- A change that edits `.sdlc/config.toml` can't add, drop or reword its own `[cases]` (R4).

**What isn't touched.** `defaults/` and `templates/` stay as they are. The intent lists `defaults/config.toml`, but there is no such file: setup writes the host's config, and `docs/REFERENCE.md` is where the keys are documented. So `sdlc.py record` isn't needed and no `[review] irreversible` path changes.

## Contracts touched

- **Mechanism vs. policy (AGENTS.md).** Everything host-specific comes from `.sdlc/config.toml`, read through `load_config()` or `_config_at()`. `[cases]` is one more section in `CONFIG_KEYS`, read only from the base branch, like `close_cleanup` and `[review]`, so a change can't turn its own cases on, off or around (R4). The plugin learns nothing about the host's suite beyond the JSON `scope` prints and the note `run` prints.
- **A host command run by a pre-approved command: this is new, and it's your call.** Today, core never runs a host command from a `READ_ONLY` command:
  - `lookup`, which runs a project field's host command, is not in `READ_ONLY`;
  - `accept`, which runs a change's checks, "keeps asking".

  This design has `preflight`, which is in `READ_ONLY`, so setup's `ALLOW_RULES` allows it, run a host's `scope` with no prompt. It also runs inside the factory's `land-check` and under `train --run` and autopilot. The intent's constraint allows this only because `scope` is offline and free by the host's contract.

  The cost: `scope` runs from the change's checkout, so the script it calls is the change's own version, which the change can edit. Code a change wrote then runs without a person's prompt at ship and at the landing. Under the factory, the gate already does that unattended with `[commands] check`; in core it's a first. `READ_ONLY`'s comment, and `AGENTS.md`'s map where it says what runs a host's command, must say so in the same change.

  If you won't accept that, the alternative is the first one under *Alternatives rejected*, and R6, R7 and R13 change.
- **`run-cases` is never pre-approved (AGENTS.md, *The skills' cases*).** Kept. `run` runs only inside `run-cases` (or `factory.py cases`, which calls it), neither of which is in `READ_ONLY`, `ALLOW_RULES`, any skill's `allowed-tools`, `check.sh` or CI (R15). The paragraph's "in this plugin's repo only" becomes false and is rewritten (R19). The line "Every run is a paid model call" stays true of the plugin's suite and becomes "paid by the host's contract" for a host's.
- **No command name holds `eval`.** No new command is added.
- **The `Skill evals:` note's shape.** Unchanged: `CASES_RE`, the `<word>: a, b` lists and the `run:` part. sdlc appends `run:` to a host's note so `_case_failures()` and the landing find the run folder (R12). The factory's copy of the parse gets a pin (R12).
- **Writes before a WAIT.** No new one. `run-cases` writes its folder under `.sdlc/reports/`, which ignores itself, as it does today. `factory.py cases` writes the note as today.
- **The factory boundary.** `factory.py` still never runs a host command for cases. It calls `sdlc.py run-cases`, and `scope` runs inside `sdlc.py preflight`. `landing.py` is a `[review] sensitive` path, so the change gets the deep review. The factory README's line that `gate`, `check`, `open-seed` and `shots` are the factory's only host commands stays true of `factory.py` itself, but a host's `scope` now runs during `land-check` through `sdlc.py`: the README's *land-check* text says so.
- **Windows (`tests/test_windows.py`).** Both host commands run through `_sh()`, with `encoding="utf-8"` and `errors="replace"`, never `shell=True`. Paths given in `{out}` and shown in the note use `as_posix()`.
- **Modules loaded by path.** `retro.py` reaches `has_cases()` through its binding as `sdlc.has_cases`, never by import. `factory.py` doesn't import `sdlc.py`: the parse is a pinned copy.
- **Nothing public names a host.** Tests use a neutral fake runner (`fake-cases`) and neutral case names (`reopen-drafts`), never the host that proposed the keys.

## Alternatives rejected

- **Run `scope` only behind a prompt, inside `run-cases`.** No host command would ever run from a pre-approved command. But `preflight` couldn't know a host change's scope, so it would have to treat every change in a `[cases]` host as in scope:
  - every ship would raise the paid-run prompt, even for a diff touching no skill;
  - every factory landing would get a `cases` signal, so autopilot would hold every change and `by=auto` would never land one;
  - the landing's question couldn't show the cap before the prompt.

  The intent's outcome asks for the scope and cap to be shown before the run, which this loses. It's the safe fallback if you refuse the contract above.
- **Run `scope` from the main checkout, so the base branch's script runs and not the change's.** The host's `{base}` contract diffs from the working directory: from the main checkout, the diff it computes is empty. A `{head}` placeholder would fix that, but it changes the host's proposal and still diffs the main checkout's script against the change's tree. Not worth a second contract.
- **sdlc enforcing `cap_usd`.** There's nothing to enforce it with: the host's `run` reports no spend and takes no cap. A `{cap}` placeholder would let the host's runner enforce it. That's a change to the host's proposal, to make only if you want it (see the open questions).
- **Feeding a host's suite through `claude plugin eval`.** The host's suite may not be a plugin-eval suite, and the host already has a runner. sdlc's eval path (reruns, trace keeping, sandbox classing) is the plugin's own and stays so.
- **Trusting `run`'s exit code alone.** A runner that exits 0 without saying what ran would read as a pass. Only the note line counts (R12), and the exit only makes a verdict stricter (R13).
- **One `[commands] cases` key instead of a section.** The host already wrote `[cases] scope/run`, and two commands with different contracts (one free, one paid) read more clearly as their own table.
- **Reading `[cases]` from the checkout's config, as `config` shows it.** A change could then turn its own cases off before ship. Every key that changes how strictly a change is reviewed is read from the base branch (`[review]`, `close_cleanup`).

## Verification

- `./check.sh`: ruff, the formatter check, `pytest -n auto` and `claude plugin validate --strict`, all green. The new tests are in:
  - `tests/test_config_resolution.py` (R1, R2);
  - `tests/test_evals.py` (R3 to R9, R11 to R15);
  - `tests/test_findings.py` (R10);
  - `tests/test_land.py` (R16, R17);
  - `tests/test_surface.py` (R18);
  - `tests/test_skills.py` and a docs test (R19).
- `uv run --group dev pytest -q -m portable`: green, for CI's Windows job.
- `uv run --quiet --script scripts/sdlc.py cases` in this repo: `available: true` with the `evals/` cases, as before. `uv run --quiet --script scripts/sdlc.py config`: no warning.

**Checks only a person runs**, never a requirement's check:
- In the host that proposed the keys, after the release: `sdlc.py config` shows `cases.scope` and `cases.run` with no warning. `sdlc.py preflight <NNN>` on a change touching one of its skills shows the scope and its `cap_usd`. `/sdlc:ship` raises the `run-cases` prompt, runs the host's paid suite, and writes the host's `Skill evals:` line with `; run: .sdlc/reports/cases-<date>-<n>` into `findings.md`.
- In the same host, with the factory: `/sdlc-factory:land` shows the host's cap in its question, runs `factory.py cases <NNN>` behind the prompt, and shows a failed case as a signal.
- In this repo, one paid `sdlc.py run-cases <NNN>` on a change touching a skill: same verdicts, note and folder shape as before.

