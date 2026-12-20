VERDICT: PASS

I found no Critical or Required problems. I did not run any tests myself. I took the gate's PASS from `build/round-1.gate.md`, a round-scope run of `./check.sh --round`.

## Notes
- Each requirement has code and a test that would fail without it:
  - **Put-back change:** `put_back()` in `sdlc.py` feeds `_close_line()` and the board's `next_action()`. `test_a_put_back_change_names_the_factory_s_landing` drives a put-back change, a hand-shipped one, and the put-back one again after its `Close` commit lands.
  - **Quiet notice at agent exit:** `rules_told()` records a `told` version in `CLAUDE_SEEN`, and `command_slots()` keeps it when it rewrites the file. `test_agent_says_a_newer_claude_once_per_version` shows the first exit says the note, a second exit under the same version is silent, and a newer version says it once more.
  - **Update hook:** the copy read in place was already silent. The new test covers the clone beside an older install, and D1–D4 record why no code changed.
  - **`STEP_GIT_BOUND`:** it is 171, which is 156 plus 10%, and its comment is restated.
- `test_landed_tip_is_the_factorys` pins the core copy of `landed_tip()` and `frontmatter()` to the factory's source. It also checks the two judge the same tips alike, including a tip with no intent.
- `rules_told()` leaves the note said if the record can't be read or written, so it is never silently dropped.
- NIT: plugins/factory/scripts/factory.py:12664: the diff adds a stray blank line after `LANDED = "Sdlc-Landed"` that has nothing to do with this change. {style S low}
- NIT: .sdlc/work/487-put-back-changes-and-quiet-notices/decisions.md: D1/D2 and D3/D4 repeat the same default and finding, so the ledger holds the same question twice. {docs S low}

Ran: read the diff, the gate record and `decisions.md`. No tests.
