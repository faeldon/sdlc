I've finished the evaluation. The verdict is **keep**: `factory.py agent` keeps its own headless `claude -p` call. Nothing in the code changed, and no session was started with a background flag. I reran the three commands without pipes and all passed: the acceptance checks, the feature-map tests, and the full gate (`factory.py check 624`), which ran on the remote mirror. One warning from that run: the mirror's Actions budget is spent, so remote gates will run on this machine until 2027-01-01 unless it is raised by about $184.

**Why keep.** A background session can start a session and resume it, which the factory's call already does. What it doesn't give back is what the factory's call exists for:
- **The reply:** `claude logs` prints only recent terminal output, not the reply text the factory files.
- **The stream:** the `stream-json` events, which the evidence record, the cost and the command audit are all read from.
- **The exit:** an exit code to wake the supervisor on. `claude agents --json` shows only a `state` such as `done`, with no exit code, cost or reply.
- **The worktree:** each background session gets a worktree of its own, which `claude rm` deletes. The factory runs every role in the change's one worktree.

The guards around the call (the records ledger, the `HEAD` stop, the machine's slots, the busy lock, the watched files, the child environment) have no built-in counterpart either way.

**Left unknown**, because neither the help nor the snapshot says:
- whether `--bg` accepts `-p` with `--output-format stream-json`;
- what `SendMessage`, `ListAgents`, `TaskStop` and `Monitor` do beyond their names;
- which plans and providers offer background sessions;
- the earliest version that has them. 2.1.352 is the only snapshot.

**Cost.** I read the 792 agent runs recorded in the last 60 landed changes. Median per run: builder $4.63 and 13.8 min; spec-writer $3.08; security reviewer $0.55; the other roles $0.12–0.20, each under a minute. The builder's median runs high because a resumed session's total includes its earlier runs. A background session's own cost is unmeasured. Settling it would take paid runs on both sides, so `evaluation.md` gives the command for you to run.

### What changed
- **`evaluation.md`** in the change folder: a table taking each part and guard (how the factory does it, by function; the built-in that might do it; covers, partly or no, with the evidence; what moving it would lose), then cost, behaviour, availability and the verdict.
- **`docs/FEATURES.md`**: the `factory` entry now marks seven built-ins as `keep`: `cli:agents`, `cli:stop`, `flag:--bg`, `tool:SendMessage`, `tool:ListAgents`, `tool:TaskStop`, `tool:Monitor`. `tool:Workflow` stays `unevaluated`, because it is a separate overlap and this change didn't weigh it.
- **`plugins/factory/README.md`**: a short paragraph under *The agents*, saying why the factory keeps its own call and naming change 624.
- **`notes.md`**: three proposed seeds for the landing to file: run the paid `--bg` probe; show `claude agents --json`'s live sessions beside `sweep`'s busy locks, read-only; offer a stop for one running agent session.
- **`checks.md`**: three acceptance checks, one each for the markers, the README paragraph and the verdict. I wrote them to match whole-file text, so re-wrapping a line can't break them.

### Tests and proof
This is a Tier 1 change with no code, so each part of the Approach is proved by an acceptance check rather than a test in the suite:
- **Markers:** I changed `tool:Monitor` from `keep` to `wrap`; that check failed while the other two passed. With it put back, all three passed with no warnings.
- **README paragraph and evaluation verdict:** each is proved by its own check in `checks.md`, so it needed no broken run.
- **Feature-map tests:** `tests/test_feature_map.py` passed (15 passed), which shows the retrospective's marker reader accepts the new markers.

No `plan.md`.

- UNTESTABLE: none
- SKIP REVIEW: behaviour: the diff is prose (the evaluation, the README paragraph, notes) and seven overlap markers in `docs/FEATURES.md`; it changes no code path, and no requirement asks for an end-to-end behaviour.

## Evidence

```
$ uv run --group dev pytest -q tests/test_feature_map.py -n 2
$ uv run --quiet --script scripts/sdlc.py accept 624
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 624
```
