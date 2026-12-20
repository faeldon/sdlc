I've built all 17 requirements, uncommitted. The full gate passes: ruff is clean, 7378 tests passed and 69 skipped, and both plugins validate. The deploy record now holds only `deploying` or `stopped`. Close holds a per-change lock for the deploy's whole life, and a deploy that times out is killed with everything it started.

## Slices built, test first (each test seen failing before its code)

1. **How a deploy ends** (R2, R3, R4). `_stopped()` replaces `deploy_outcome()`: exit 0 is done, any other exit is stopped, with the exit, the last line and the tail. An `SDLC-OWED:` line is now just a line. The deploy now starts in its own process group, so a timeout kills the whole group.
2. **The two states and the lock in close** (R1, R4, R5, R6). Close takes `sdlc-deploy.<NNN-slug>.lock` at its `Close` commit and writes `deploying`. It writes `started` just before running the command, then the outcome. A `try/finally` in `cmd_close` lets the lock go and removes its file on every way out. A rerun runs the deploy only when it holds the lock, the entry is `deploying` and nothing has started it.
3. **Reading** (R7, R8, R11, R12, R15).
   - `older_deploy()` is the shim that reads records an earlier plugin wrote.
   - `deploy_running()` tries the lock read-only, never creating it.
   - `deploy_line()` says only what happened; `deploy_steps()` is gone.
   - `deploys_of()` has the new fields, and `deployed` refuses while the deploy runs.
4. **Status** (R9). A running deploy shows under Landing. The others show under Needs you, a stopped one followed by its last lines exactly as printed.
5. **Board** (R10). A running deploy is a card in Landing; the rest stay in the attention band. The drawer shows the command, how it ended, each stream's lines, and the way on. `OWED_HINT`, `DEPLOY_WORDS` and their CSS are gone.
6. **Factory** (R13, R14). The train and autopilot stop on any deploy state but `done`, in the same words.
7. **Docs, shim, checks** (R16, R17). REFERENCE, the close, land and autopilot skills, the factory README, FEATURES and AGENTS.md are updated. The shim is in `.sdlc/deprecations.toml`, and `checks.md` has both sections; `accept 488` passes them.

## Tests added or rewritten
- **`tests/test_deploy.py`:** one test per requirement, named as the spec names them: R1–R8, R11, R12 and R15.
- **`tests/test_status.py`:** a running deploy is under Landing, not Needs you, and a stopped one shows its last lines.
- **`tests/test_board.py`:** a running deploy's card is in Landing, and a stopped deploy's drawer shows its lines and the way on.
- **`tests/test_train.py`:** a train stops after a deploy that stopped; a refused push and a stopped deploy are both named; a close that ran no deploy (`ran: false`) doesn't stop it.
- **Updated pins:** `tests/test_autopilot.py`'s deploy tests, two question pins in `tests/test_land.py`, the board's pinned attention-band line, and the handoff test (`pending` → `deploying`).

**Named runs:**
- test_deploy + test_status: 52 passed
- the deploy tests marked portable: 19 passed
- the board's deploy tests: 8 passed
- train, autopilot and land deploy tests: 14 passed
- the handoff test: 1 passed
- static suites: 1232 passed

## Where the build differs from the spec (recorded in `plan.md`)
- `_step_deploy()` takes the lock and reads the entry *before* it handles a refused push or an unreadable base config. In the spec's order, a rerun whose push is refused again could overwrite an entry another close is running, or bring back one `deployed` removed. A first close behaves the same either way.
- `deploys_of()` reads an entry again when its lock is free, so a poll can't catch a finished deploy and show it as a crashed close.
- **Land question wording:** the factory's land question said "stopping at the first owed or failed". R17's check forbids those words in the land skill, so it now says "stopping at the first deploy that stops", like autopilot's. What its yes approves is unchanged.
- A stopped entry left by a crashed close keeps `started`, and `deploys_of()` passes it to the board (D2 below).

## Left in `notes.md`
- [ ] Once an entry is gone, the board's drawer still says "sdlc.py deployed cleared it", which is wrong when a rerun's deploy exited 0. A test pins that wording, so I left it.

**For ship:** the spec says this change ships as `impact: major`, because it retires the `SDLC-OWED:` marker. The intent's `impact:` is still empty, so that needs setting at ship.

- UNTESTABLE: none
- PERSON: watch the board on a host that sets `land_deploy` while a deploy runs, then kill a close mid-deploy and rerun it (the spec's Verification), the maintainer
- DECISION: [default: spec] A stop left by a crashed close reads `(its close ended before recording how the deploy ended)`, without R8's `never ran:` prefix, since it may have run. Going ahead with that unless told otherwise.
  - OPTION: drop `never ran:` when a close had started it — the line stays true; it differs from R8's literal pattern for this one case
  - OPTION: `(never ran: <why>)` as R8 words it — matches the spec letter; says "never ran" about a deploy that may well have run
  - WHY: the change's point is that the record says only what happened
- DECISION: [default: policy] The `older-deploy-record` shim has `remove_in = "3.1.0"`. Going ahead with 3.1.0 unless told otherwise.
  - OPTION: 3.1.0 — the major this change brings (3.0.0) carries it across the upgrade; the release after drops it
  - OPTION: 3.0.0 — gone sooner; `/sdlc:release` would refuse the very release this change makes, since the shim would be due in it
  - WHY: a shim is due in the release named by its `remove_in`, and the upgrade release must still carry it

## Evidence

```
$ uv run --group dev pytest -q -m portable tests/test_deploy.py
$ uv run --group dev pytest -q tests/test_deploy.py tests/test_status.py
$ uv run --group dev pytest -q tests/test_board.py -k "deploy or needs_you_and_stalled_lead"
$ uv run --group dev pytest -q tests/test_train.py tests/test_autopilot.py tests/test_land.py -k "deploy or quotes_the_preview or cleanup"
$ uv run --group dev pytest -q tests/test_train.py::test_a_handed_off_close_frees_the_lock_after_its_close_commit
$ uv run --quiet --script scripts/sdlc.py accept 488
$ uv run --group dev ruff check scripts/closing.py scripts/sdlc.py scripts/board.py plugins/factory/scripts/landing.py plugins/factory/scripts/autopilot.py tests/test_deploy.py tests/test_status.py tests/test_board.py tests/test_train.py tests/test_autopilot.py tests/test_land.py && uv run --group dev ruff format --check scripts/closing.py scripts/sdlc.py scripts/board.py plugins/factory/scripts/landing.py plugins/factory/scripts/autopilot.py tests/test_deploy.py tests/test_status.py tests/test_board.py tests/test_train.py tests/test_autopilot.py tests/test_land.py
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 488
```
