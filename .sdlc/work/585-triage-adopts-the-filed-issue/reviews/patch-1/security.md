VERDICT: PASS

## Notes

I found nothing Critical or High. Both changes the person decided on (D5 and D6) are built as decided, and each one only makes the `issue` signal or the seed reading stricter.

**D5: done.** `record_filed_issue()` (factory.py:5824) now also records the change's own number in the ledger when `closes` says `filed_unread` and the reason contains `NOT_OPEN_UNREAD`. That covers the gap my round-3 review raised as a Medium: the filer closes the issue before `start`, then the branch later deletes the `idea:` line. The `idea:` line is read at `start`, before any agent runs, and `_sdlc(["closes", …])` runs from the main checkout, so a branch can't supply its own `sdlc.py` here.
- **The text match fails safe.** `NOT_OPEN_UNREAD` is found by searching the reason text, so an `OSError` message that happened to contain those words would only record a number. A recorded number only adds the signal.
- **A recorded number only makes things stricter.** I checked every place that reads `intent_closes()`: `land_signals` (landing.py:1678), `uncarried()` (run_state.py:351) and `weigh_text` (factory.py:10479). Each uses it to add the `issue` signal or to stop a default being carried. None of them closes or comments on an issue, so a number recorded too often costs a person's look and nothing else.
- **The new test catches the gap.** `test_an_own_issue_closed_before_start_keeps_its_signal` runs both conditions together and checks that `land_signals` still carries `issue`. The builder reports it failed with the fix taken out.

**D6: done.**
- **The planted marker is ignored.** `view()` now skips the body's seed marker on any issue named by an `adopt:<id>:<N>` key, and reports a `problems()` line for it until the entry is posted.
- **The list is built from local state.** `adopting()` reads `REGISTER_SENDS` in the git common dir, which only this user's runs write. It keeps a number only when the key starts with `adopt` and ends in a number.
- **Every reader passes the list.** All twelve `view()` calls that have a root now pass `adopting(...)`. The two that matter most are `plan()`, which handles a new filing, and `adopt()`.
- **The new test covers the attack.** It checks that the fallback still applies when no key exists, that a planted marker loses once a key names the issue, and that filing the seed the marker names puts its entry on an issue of its own, never on #10.

**STRIDE on what this round changed.**
- **Tampering (a filer editing their own issue):** both remaining paths are closed. That is the body marker in the stopped-run window, and closing the issue before `start`.
- **Elevation through the new subprocess:** nothing new. The `closes` call was already there.
- **Injection:** none. Both numbers go through `int()` or `isdigit()`.
- **Information disclosure:** the new `problems()` line holds only an issue number.

**Low or Info, no CHANGE needed.**
- **Low: a stale `adopt:` key can raise a false `problems()` line.** The `adopt:` keys in `REGISTER_SENDS` seem never to be removed. If the entry on an adopted issue is later retired while the issue stays open, `held` becomes None and `vet` would report "its entry isn't posted yet: the stopped run's rerun posts it", which is wrong. I haven't checked whether retiring an entry also closes its issue. Even if this happens, it's only a misleading line, and the issue still takes no seed from its body, which is the safer result.
- **Info: the key is local to one machine.** On another clone with no `adopt:` key, the stopped-run window still falls back to the body marker. The rerun that ends the window happens where the run stopped, so I see no practical way to exploit this.
- **Info: the builder's report admits one read-only `git grep`, which the patch said not to run.** It changed nothing, and it has no security effect.

**What I checked and ran.**
- **Read:** `decisions.md`, my round-3 security review, `build/patch-1.md` and the `patch-1.gate.md` gate record. The gate's round check passed (`Scope: round`, remote).
- **Diff read:** `git diff 82e3c46` for the five paths the round changed.
- **Code traced:** `_closes_report()` (sdlc.py:13911), `record_own_issue()`, `_Run.filed()` (where the `adopt:` key is written), `_load()`, and each place that reads `intent_closes()`.
- **Not run:** the gate and the tests. The gate record shows them passing.
