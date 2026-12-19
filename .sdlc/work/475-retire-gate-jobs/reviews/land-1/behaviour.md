VERDICT: PASS

The `gate_jobs` retirement is clean. The shim and its warning are gone from the scripts, and `gate-jobs` has no `deprecations.toml` entry because the change removed it. Both greps came back empty, and `grep -c` printed 0.

What I checked:
- **Shim removal.** The first grep (`_gate_jobs(`, `_gate_jobs_warning`, `DEFAULTS["gate_jobs"]`, `DEPRECATED_KEYS`, `GATE_JOBS_DEFAULT`, `get('gate_jobs')`) found nothing in `scripts` or `plugins/factory/scripts`. The second grep (a `['gate_jobs']` read other than `machine["gate_jobs"]`) found nothing either.
- **`deprecations.toml`.** The `grep -c` count is 0, so the `gate-jobs` `[[shim]]` entry is gone. The diff shows the change deleted exactly that entry. It was the only active shim, so no config read of the key is left to track.
- **What still names `gate_jobs`.**
  - It is now the internal parameter `machine["gate_jobs"]`, fixed at 1 in `sdlc.py:4140` (`_machine_at`) and defaulted to 1 in `factory.py`'s `machine_of`.
  - `FACTORY_KEYS` in `sdlc.py:12560` and `REMOVED_KEYS` in `factory.py:301` still list `gate_jobs`. They are the drift entries `AGENTS.md` says outlive the shim. I did not find a conflict with them.

## Notes

- No `checks.md` was read or run for this round.
- I did not run the gate or any tests. The gate's record is the script's.
- I did not look at the rest of the diff beyond `deprecations.toml`. The verdict rests on the three commands the prompt named, plus one extra grep and one diff of `.sdlc/deprecations.toml`.

## Evidence

```
$ grep -rnE '_gate_jobs\(|_gate_jobs_warning|DEFAULTS\["gate_jobs"\]|DEPRECATED_KEYS|GATE_JOBS_DEFAULT|get\(.gate_jobs.' scripts plugins/factory/scripts
$ grep -rnE '\[.gate_jobs.\]' scripts plugins/factory/scripts | grep -v 'machine\["gate_jobs"\]'
$ grep -c gate-jobs .sdlc/deprecations.toml
$ grep -rn 'gate_jobs' .sdlc/deprecations.toml scripts plugins/factory/scripts
$ git diff 1f7e2f56f0a4a015ba8410f4009ac2e4157a7260...HEAD -- .sdlc/deprecations.toml; sed -n 12550,12565p scripts/sdlc.py
```
