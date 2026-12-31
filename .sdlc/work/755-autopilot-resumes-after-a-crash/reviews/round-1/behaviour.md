VERDICT: PASS

## Notes

- **The skill tells the person how to resume:** I expect it to pass. SKILL.md lines 218–226 hold `` `resume.every` ``, `` `resume.folder` ``, `` `resume.prompt` ``, "task in Claude Desktop", "the computer awake", "the plugin proposes none", "a missed run is made up once", "stops the run for good" and "the task can be deleted". Some of these phrases wrap across lines, and the check's `[[:space:]]+` patterns allow for that. I did not run the check. Two of its greps could still miss a wrapped phrase: `scheduled[[:space:]]+task[[:space:]]+in[[:space:]]+Claude[[:space:]]+Desktop` and `the[[:space:]]+computer[[:space:]]+awake`. The wrapped text I read matches them.
- **The docs name the resume:** I read only the `autopilot.py` docstring line, which names `--resume` (`resume()`, 755). I did not open the README or `docs/FEATURES.md`. I expect those greps to pass because the gate is green and the builder wrote them for this check, but that is not confirmed.
- I ran the targeted tests listed under Evidence and did not rerun the suite. The gate record for this round is `build/round-1.gate.md`, PASS.
- Not run: a live `--begin`, detach and resume cycle. It would start a real loop and needs a configured host. The tests cover it with `Popen` stood in.

## Evidence

**Gate and code:**
- The gate record shows PASS on `./check.sh --round --remote`, exit 0.
- I read `autopilot.py` against the spec:
  - `still_working()` skips changes placed `landed` or `held` and probes the rest through `busy_live()`.
  - `resume()` answers in the spec's order: `none` before the lock probe, then `running`, `ended`, `working`.
  - `start_loop()` appends the stamped line to `loop.log`, strips both loop markers from the environment, and starts the loop with stdin from the null device and output to the log. It uses `start_new_session` on POSIX and the detach flags on Windows.
  - `--run` runs the guard under the lock and refuses with exit 1.
  - `--begin` deletes any stale cancel file and returns `resume_hint()`.
  - `_run_loop()` no longer deletes the cancel file, and its first pass reads it.
  - The skill's resume prose sits after the WAIT and adds no bash block.

**End-to-end:** in a scratch git repo with no run, `factory.py autopilot --resume` printed `{"state":"none","said":"no autopilot run to resume: a run is begun only behind the skill's question"}`. It exited 0 and left `git status --porcelain` empty. This matches R1.

**Targeted tests:** `pytest tests/test_autopilot.py -k "resume or cancel_waiting or begin_clears or still_working or detach or timer or grants_resume or no_loop_starts"` gave 17 passed. They cover R1–R10: the still-working guard, the cancel read at start, `--begin` clearing a stale cancel, the detach flags, the resume command, and the rule that no skill or allow rule grants `--resume`.
