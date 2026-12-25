DECISION: READY

**Why:** Round 2 is all `VERDICT: PASS`, and the round-2 gate record shows `GATE: PASS`. Round 2 only reworded `docs/CONTRIBUTING.md`, and the reviewers confirmed both kept changes are done. The one open default is answered by the approved intent, and no review shows a Critical or High finding, a disagreement or a departure from the spec. I read the files and the reviewers' accounts and ran no tests myself.

**Open items**
- None. No CHANGE is unresolved.
- Minor nits remain, none of them blocking:
  - `docs/CONTRIBUTING.md:96` has an uneven line wrap (docs and code reviewers).
  - `plugins/factory/README.md:384` says "voided too by a new `round_remote`", which is terse (docs reviewer).
  - The code reviewer found no test of `check` with no `round_remote` set (`factory.py` around line 6958).

**Decisions to confirm**
- SETTLED: D1: The intent's Outcome ("runs here as today") and Approach ("run today's local path") already choose the full `[commands] check` as the fallback after exit 75, and the build follows it. The Constraints keep `check` as it is without `round_remote`. This is neither a policy nor a published-interface call.

**What the person should see at the landing**
- SHOWN: The one `notes.md` item below — a remote-taken round attempt's `Changed:` digest won't match a landing's changed paths, so `land_rest_for()` runs the full `check`. This is safe, and this repo sets no `land_rest`.
- SHOWN: Reviewers still list the cosmetic nits above, none blocking.

**For the person at ship**
- Look first at `cmd_check()`, `_check_stale()` and `take_check()` in `plugins/factory/scripts/factory.py`. Then see `plugins/factory/agents/builder.md` and the factory README's line on what `check` runs.
- No published interface is touched. The landing's gate still runs `check` in full.

- IMPACT: patch — a builder's full run now tries the remote round gate first where `round_remote` is set. The result is the same, but it holds one core here instead of a gate's share. Nothing anyone holding the previous release has to do changes.

- UNDONE: A round attempt taken from a remote `check` carries the `Changed:` digest of the paths the remote was told before the builder's report existed, so a landing's own changed paths (which hold `build/round-N.md`) won't match it and `land_rest_for()` runs the full `check` instead. That is safe, and this repo sets no `land_rest`. Not checked: whether a gate's own round attempt fares any better once reviews are written after it. Worth a look for a host that sets `land_rest`. → seed: Check whether a remote-taken round gate's `Changed:` digest matches the landing's paths for hosts that set `land_rest`
