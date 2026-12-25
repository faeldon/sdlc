VERDICT: PASS

## Notes

This landing round has no Critical or High findings. The rebase onto `9148f618` brought in 571 (`factory.py check` tries the remote round gate first) and 573. The resolver touched two prose conflicts only, in `docs/CONTRIBUTING.md` and `docs/REFERENCE.md`. Nothing in the code changed security-wise since round 1, which I passed.

**Trust boundaries checked against the rebased diff**
- **Who turns a remote on.** `land_remote` and `bisect_remote` are still read only through `_base_command(root, base, remote_key)` (factory.py:7168–7170), from the trunk the train lands on. The change's own `.sdlc/config.toml` sets both keys, but trunk doesn't have them yet, so the change can't turn on, or swap, its own landing gate's remote form. The `check.sh` that runs is the tree's own, as `check` already was.
- **571 alongside 572.** 571's `_remote_check()` (factory.py:6892) and its `_base_command(..., "round_remote")` at line 6960 stay separate from `REMOTE_PAIRS`. 571's check row is reused only on the base branch's `round_remote` (line 5853). So a `factory.py check` run off the machine can't stand in for a landing's `land_remote` attempt. The two paths share `REMOTE_FALLBACK_EXIT`, and nothing else.
- **Can a landing's remote be narrowed?** The landing pair is chosen only when `land and not build and scope == "full"`. `dispatch` drops `SDLC_CHANGED` in every mode but `round`. `shard_command` removes any inherited `SDLC_FAILED_IDS` before it sets its own. A full-mode scratch commit's message is `gate <ident>`, and `ident` is a timestamp plus a random token, so it holds no `Failed:` line. A landing's verdict therefore covers the whole suite on the tree that lands.
- **Failed ids sent to the runner.** They are parsed from the red record's tail, one per line, so an id can't carry a newline or inject a second `Failed:` line. They go to `commit-tree -m` as a single argument, with no shell. On the runner they only feed `--failed` filtering, never pytest's own options. The worst a crafted id can do is change which tests a bisect runs. A bisect only settles the bisect; the tip is still gated in full.
- **Data leaving the machine.** A landing now pushes the train tip's whole tree, which can include other changes in the train. It goes to the same private mirror, behind the same check that the mirror is private, as round gates already do. The resolved docs keep the rule that nothing the helper prints names the mirror, and gate record tails stay free of it.
- **Destructive operations.** Nothing new is pushed or deleted: the same scratch `refs/gates/...` ref and cleanup. `gate.yml` is unchanged.
- **Dependencies:** none added.

**Accepted risk, stated in the intent and the docs:** with `land_remote` set, nothing runs the whole suite on macOS before a change lands unless a remote can't run. This is a coverage trade-off the person made, not a vulnerability, and REFERENCE.md and CONTRIBUTING.md both say it.

**Low / Info**
- The round-1 nit at `tests/conftest.py:119` (an `SDLC_FAILED_IDS` left in a local environment is read ahead of the red record) still holds. It can only change which tests a local bisect runs, never a landing's verdict. I'm not raising it again, since it was recorded in round 1.

**What I checked:** I read `intent.md`, `decisions.md`, `build/land-1.md` and its evidence, and my own round-1 review. I read the whole diff from `9148f618` of `check.sh`, `tests/remote_gate.py`, `tests/failed_gate.py`, `tests/conftest.py`, `factory.py`, `run_records.py`, `retro.py`, `sdlc.py`, `.sdlc/config.toml`, and the resolved hunks of `docs/CONTRIBUTING.md` and `docs/REFERENCE.md`. I also read `_gate_step` and 571's remote-check code in the rebased `factory.py`. No `land-1.gate.md` exists yet, so I had no landing gate result to read. I ran only `git diff`, `git log`, `git status`, `grep` and `sed`.
