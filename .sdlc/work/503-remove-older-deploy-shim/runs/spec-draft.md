---
id: 503
slug: remove-older-deploy-shim
kind: spec
created: 2026-12-21
updated: 2026-12-21
---

# 503 — Remove the older-deploy-record shim · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

## Requirements

R1. `older_deploy()` is gone from `scripts/sdlc.py`, and `deploy_record()` returns each entry as it is written in `sdlc-deploy.json`. The comment above `DEPLOY_RECORD` and `deploy_record()`'s docstring no longer name `older_deploy()`. Instead, the comment says that an entry in any other state is read as written. Check: `checks.md` section *The shim is gone*, which fails while `older_deploy` appears anywhere under `scripts/`, `tests/`, `docs/` or in `AGENTS.md`.

R2. `tests/test_deploy.py::test_a_deploy_record_from_before_reads_as_deploying_or_stopped` is removed. `.sdlc/deprecations.toml` still exists with its header comment and example, and holds no `[[shim]]` table. Check: `checks.md` section *The shim is gone*, which fails while the test's name is still in `tests/test_deploy.py` or while a line starting `[[shim]]` or naming `older-deploy-record` is still in `.sdlc/deprecations.toml`. The existing `tests/test_deprecations.py::test_this_repos_shims_are_well_formed_and_not_overdue` stays green: it fails if the file is deleted (`exists`), and it fails if the entry stays while its test goes (`no test …`).

R3. An entry in a state the plugin doesn't write is read as written and shown without error. The test entries are a `pending` entry and an `owed` entry that carry `deploy_command` and `steps`, in the shape an earlier plugin wrote. For each, `deploy_record()` returns it unchanged. `deploys_of()` returns it with its own `state`, its `command` field as written, `running: false`, no `steps` or `deploy_command` key, and a `said` that is `deploy_line()`'s and ends `sdlc.py deployed 009`. Nothing raises. Check: a new test in `tests/test_deploy.py`, `test_an_entry_in_a_state_no_reader_knows_is_shown_as_written`. It fails if any of these is false.

R4. `status` and the board carry such an entry under Needs you without error. `status --json`'s `deploys` holds it as `deploys_of()` gives it. `status`'s text prints its `said` line under *Needs you* and counts it there, never under *Landing*. The board's `state()` carries it in `deploys`. Neither writes the record. Check: `tests/test_status.py::test_a_running_deploy_is_landing_not_needs_you`, or a sibling test, extended with one such entry. Also `tests/test_board.py::test_the_state_and_page_carry_each_open_deploy`, extended the same way. Each fails if the entry is missing, misplaced, or raises.

R5. A rerun of close never runs a deploy whose own entry is in a state it doesn't write. With the change's entry set to an old `pending`, the rerun reports `{"command": …, "ran": false, "why": "its record holds no deploy to run"}`, runs nothing, and leaves the entry as written. Check: `tests/test_deploy.py::test_a_rerun_with_no_deploying_entry_reports_it_and_runs_nothing`, its `entry` parametrize extended with `{"state": "pending", "command": …, "at": …}`, and an added assertion that the record still holds that entry unchanged. It fails if the deploy script's log shows a run.

R6. Another change's entry in a state close doesn't write refuses the close, in `--check` and in the close, with `deploy_line()`'s line and `; no other change closes until then`, before anything is written. Check: `tests/test_deploy.py::test_close_refuses_while_another_deploy_is_open`, its `kind` parametrize extended with an old `owed` entry.

R7. `sdlc.py deployed <NNN>` removes an entry in a state it doesn't write, as it does either state. Check: `tests/test_deploy.py::test_deployed_removes_the_entry_and_refuses_none`, extended with one old `pending` entry that `cmd_deployed` removes, with `removed` naming it.

R8. docs/REFERENCE.md no longer says "An entry an earlier plugin wrote reads as one of the two states, an unfinished one as already started." In the same paragraph it says instead: "An entry in any other state, which only an earlier plugin wrote, is read as it was written: close never runs it, it refuses every other close as either state does, `status` and the board show it among what needs you, and `sdlc.py deployed <NNN>` removes it." Check: `checks.md` section *REFERENCE.md says what an old entry does*. It reads the file with its newlines folded to spaces, fails while the old sentence is there, and fails while the new one is not.

## Design

This is a subtraction. `deploy_record()` keeps its reading (the file, `{}` on an unreadable or non-object file, only `str` keys with `dict` values) and drops the `older_deploy(v)` call around each value. `older_deploy()` is deleted whole. No other caller exists: the grep under `scripts/` finds only `deploy_record()`'s call, the comment and the docstring. Its test, and the parts of `test_deploy.py` that only it used, are removed. `.sdlc/deprecations.toml` keeps its header and its commented `[[shim]]` example, so it stays the registry `release.deprecations` names and that `test_this_repos_shims_are_well_formed_and_not_overdue` requires to exist. With no table in it, `deprecations()` reads `shims: []`.

What a raw old entry meets, checked in the code:

- **Close's own rerun** (`closing._step_deploy()`). After taking the deploy lock, it returns `ran: false` for any entry whose `state` is not `deploying`, before any write. So an old `pending` (or `owed`, `failed`) is never run and is left as written. Inside `_main_lock()` it reads the entry again and runs only a `deploying` entry with no `started`, so the same holds there. This is the "never run twice" constraint, and it needs no code change (R5).
- **Another close** (`closing._open_deploys()`). It refuses on every entry that isn't the closing change's, whatever its state, with `deploy_line()`. `_running()` tries the lock only for `deploying`, so an old entry is never "running". No change (R6).
- **`deploy_line()`**. For any state but `deploying` it takes the stopped branch: `deploy_ended()` reads `exit`, `why` and `line`, falling back to `no exit`. Then comes `sdlc.py deployed <NNN>`. An old `owed` with `exit: 77` reads "…'s deploy stopped (exit 77); once you've done what it says, sdlc.py deployed 009". An old `pending` reads "…stopped (no exit)…". No change.
- **`deploys_of()`**, which `status` (text and `--json`) and the board's `state()` share. It copies only `state`, `command`, `at` (as `since`), `exit`, `line`, `tail` and `why`, and tries the lock only for `deploying`. So `steps` and `deploy_command` never surface, an old entry is never `running`, and `status` lists it under Needs you. Its `command` is the entry's own `command` field. In an old `owed` entry that field is the step that stopped rather than `deploy_command`, which is cosmetic. No change (R3, R4).
- **`status` text** (`print_status()`). It reads `tail` only when it is a dict, and each stream with `or []`, so an old entry with no tail prints its `said` line alone. No change.
- **The board page** (`scripts/board.html`). `deployWords()` shows the raw state as the badge (`deploy · pending`). `deployView()` shows "its close stopped" for any state but `stopped` and gives `sdlc.py deployed <NNN>` as the way on for any state but `deploying`. That is roughly right for an old entry, and no code change is made. The page is built with `h()`, so an unknown value is text, never markup.
- **`_write_deploy_record()`**. It reads through `deploy_record()` and writes the whole file back. An old entry now survives another entry's write unchanged, where before it was written back in the new shape. Both are entries `deployed` removes, so nothing depends on the difference.
- **`cmd_deployed()`**. It matches by `names_change()` and refuses only while `deploy_running()`, which an old entry never is, so it removes the entry (R7).

So the only code change is in `scripts/sdlc.py` (the function, the call, the comment and the docstring). The rest of the change is tests, `.sdlc/deprecations.toml` and one sentence of docs/REFERENCE.md. Nothing under `scripts/closing.py`, a `[review] sensitive` path, changes. R3–R7 are regression tests of the generic rule "a state no reader knows is read as written". They are not compatibility tests of a shim: the record in a host's git common dir is never migrated, so a reader always has to cope with a state it doesn't write.

`checks.md` holds two sections, each one `sh` block run from the worktree root:

- *The shim is gone*: `! grep -rn "older_deploy" scripts tests docs AGENTS.md && ! grep -n "test_a_deploy_record_from_before_reads_as_deploying_or_stopped" tests/test_deploy.py && ! grep -nE '^\[\[shim\]\]|older-deploy-record' .sdlc/deprecations.toml && test -f .sdlc/deprecations.toml`
- *REFERENCE.md says what an old entry does*: `tr '\n' ' ' < docs/REFERENCE.md | grep -q "An entry in any other state, which only an earlier plugin wrote, is read as it was written" && ! tr '\n' ' ' < docs/REFERENCE.md | grep -q "An entry an earlier plugin wrote reads as one of the two states"`

The new tests' data is in the shapes the removed test used (`make deploy 9`, `./a 9`, change `009-…`), so they name nothing outside the repo.

**Boundaries.** The change always removes the shim, its test and its registry entry together, and keeps the registry file. It asks first before touching `scripts/closing.py`, `scripts/board.html` or any reader's wording, since none of them is needed to meet the intent. It never migrates or rewrites the record file, never adds a reader that recognises an old state by name, never changes `_open_deploys()`'s refusal or `_step_deploy()`'s run rule, and never chooses or cuts the release (its version and its notes belong to `/sdlc:release`).

## Contracts touched

- **A deploy is run once, never retried** (AGENTS.md, *Closing*: close runs `land_deploy` once, never retried; a rerun runs it only holding the lock with no `started`). `_step_deploy()` is unchanged, and it runs only a `deploying` entry with no `started`. A raw old entry is neither, so it is never run. Before, the shim turned `pending` into `deploying` with `started`, so it was never run then either. R5 pins it.
- **Close refuses another change while the record holds one** (AGENTS.md, *Closing*, `_open_deploys()`). This is unchanged and applies to any state. R6 pins it for an old entry.
- **A shim gets an entry in `.sdlc/deprecations.toml` and lives until its `remove_in`** (AGENTS.md, *Releasing*). The shim, its entry and its test go together, in the release named as its `remove_in` (2.1.0, "the release that no longer carries it"). No released version ever carried it: v2.0.0 predates 488. The registry file stays, as `test_this_repos_shims_are_well_formed_and_not_overdue` requires.
- **A compatibility test lives exactly as long as its shim** (guide/process.md, *Ask of each test how it could ever fail*). The shim's test goes with it. The new tests are regressions on the generic reading, which lives for good.
- **`status` and the board write nothing** (AGENTS.md, *The board*; `deploy_record()`'s docstring). `deploy_record()` still writes nothing. R4 checks the record's bytes are unchanged.
- **A doc's claim the change made false** (.sdlc/REVIEW.md). docs/REFERENCE.md's sentence is replaced (R8). The grep finds no other doc naming `older_deploy` or saying an earlier plugin's entry is converted. AGENTS.md names only `DEPLOY_RECORD` and stays true.
- **Nothing about a project** (`tests/test_nothing_local.py`). The test data is neutral, as R3–R7 say.

No invariant needs to change.

## Alternatives rejected

- **Keep the shim one more release** by moving its `remove_in` past the first release that carries 488. This was offered at intent, and the person chose to remove it now. Keeping it would ship a shim whose only readers are hosts that updated straight from 2.0.0 with an owed deploy open, and it would have to be removed again at the next minor.
- **Migrate the record once**, rewriting an old entry into the new shape on read or on the next write. That is a shim under another name, needing its own registry entry. A write on the read path would also break "status and the board write nothing". The person chose plain removal.
- **A special line for an old state** in `status` and the board ("written by an earlier plugin: `sdlc.py deployed NNN` clears it"). That is a new reader that knows the old states by name, so it is a shim with its own `remove_in`. The generic stopped line already ends with `sdlc.py deployed <NNN>`, which is the way on.
- **Drop entries in a state `deploy_record()` doesn't know**. That would silently forget a deploy the person still owes, and let the next close go ahead past it, against the intent's constraint that an old entry still blocks.
- **Make `_open_deploys()` skip an unknown state**. Same reason, and it would mean editing a sensitive path for no gain.
- **The further subtraction: delete `.sdlc/deprecations.toml` now that it is empty.** Rejected because the repo keeps the registry it asks hosts to keep (`test_this_repos_shims_are_well_formed_and_not_overdue` asserts `exists`), and the next shim needs it.
- **Teach the board's `deployView()` to word an unknown state better than "its close stopped"**. It is cosmetic. The page's JavaScript is not run by the suite, and nothing in the intent asks for it.

## Verification

- `./check.sh` from the worktree: ruff, the format check, pytest and `claude plugin validate --strict` all pass. Healthy output ends with pytest's `passed` line, no failures, and the validator's success.
- `uv run --group dev pytest -q tests/test_deploy.py tests/test_status.py tests/test_board.py tests/test_deprecations.py`: all pass. Among them are `test_an_entry_in_a_state_no_reader_knows_is_shown_as_written`, `test_a_rerun_with_no_deploying_entry_reports_it_and_runs_nothing` with its `pending` case, `test_close_refuses_while_another_deploy_is_open` with its old `owed` case, and `test_this_repos_shims_are_well_formed_and_not_overdue`.
- `checks.md` *The shim is gone* and *REFERENCE.md says what an old entry does* each exit 0, run through `sdlc.py accept` at ship or `factory.py accept` at the landing.
- The person's, after this lands, at `/sdlc:release` from the main checkout: `uv run --quiet --script scripts/sdlc.py release --check --version 2.1.0` lists no refusal starting `shim older-deploy-record is due by`. It reads `.sdlc/deprecations.toml` from the main checkout (`main_root()`), so it can only show this once the change is on the base branch. Which version to cut, and its notes, are decided there.

