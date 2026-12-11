VERDICT: CHANGES

- CHANGE: [correctness] plugins/factory/scripts/evidence.py:513: `failed` trusts `call["exit"]`, but for a call ending in `; echo "exit: $?"` that is the echoed code (`_read_result()`), while the shell call itself exited 0. So `cd plugins/factory && false; echo "exit: $?"` carries its move, yet is read as failed and leaves the session "at home". I probed this: a following bare `cat README.md` came back as a home call, so a `cd <own> && X` citation of a command run in a subfolder would be accepted. Treat a call matching `ECHO_EXIT_RE` as not failed here, e.g. `failed = call["exit"] not in (None, 0) and not ECHO_EXIT_RE.search(call["command"])`. Add a test with that shape that expects `CITED_NEVER_RAN`, and say so in the docstring's *A move inside the checkout*.
- CHANGE: [correctness] plugins/factory/scripts/evidence.py:469: `_inside()` splits the argument with POSIX `shlex`, but the record also holds `PowerShell` calls. `..\..` splits to `....`, so it has no `..` part and counts as inside, and `C:/other` counts as a relative path inside. Both break R3. Return False for an argument containing a backslash, and for a path outside the `own/` prefix that contains `:` (a drive or provider path). Add both shapes to `test_a_failed_call_s_move_away_still_leaves`.

- DECISION: [default] Should D1's "a failed call moves nothing" apply to `PowerShell` calls? Assuming it stays as built and the docstring says the evidence for it is Bash records only.
  - OPTION: keep as built and say so in the docstring — no record format change; on Windows a failed call's move may carry, and a command run in a subfolder could then pass as run at the root
  - OPTION: apply the rule to `Bash` calls only — nothing is loosened without records behind it; the record has to keep each call's tool, a further format change
  - WHY: the record doesn't say which tool ran a call, and the survey names no PowerShell record. I believe, but haven't verified, that the PowerShell tool saves the working directory even when the command fails; one failing `cd` followed by `pwd` in a Windows session would settle it

## Notes

- NIT: tests/test_evidence_record.py:1616: R9 asks that a red citation's problem survive the copied rename, but the test uses only the `behaviour` role, where a red run is never a problem; add a copied builder reask with a red citation {tests S low}

**Done well:**
- The builder checked R1 against the committed records, found it false and escalated rather than building it.
- The copied judgement only rewords the never-ran branch, so every other refusal reads as before.
- The `Replaced:` header line leaves `read_evidence_record()` unchanged.
- The one changed expectation, in `tests/test_land.py`, follows from R7 and is explained in a comment.

**What I ran:**
- I read `build/round-1.gate.md`: the round check (`./round-check.sh`) passed.
- I ran no tests.
- I ran two read-only probes with `uv run --quiet --group dev python`. One fed `_read_result()` and `_home_calls()` the echoed-exit call above. The other checked `shlex.split` on `..\..` and `C:/other`.
