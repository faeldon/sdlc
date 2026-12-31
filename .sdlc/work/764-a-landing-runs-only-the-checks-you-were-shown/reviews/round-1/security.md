VERDICT: PASS

## Notes

No Critical or High findings. The change makes landings stricter at every boundary it touches, and I found no path where it lets something new through. There is one Low race and one Low double read, both described below. Neither adds exposure in the repo's threat model: the shown record in the git common dir isn't vouched, so a hostile process running as the same user can already rewrite it directly with no race needed. The repo says the same of autopilot's marker: a guard against accidents, not a boundary against a same-user process.

**Trust boundaries checked (STRIDE):**
- **`checks.md` between the question and `train --begin`.** This is tampering by another session or a hand edit. It is now compared by hash, and a missing hash, entry or record reads as unshown, so the change is left out rather than landed. A change with no `checks.md` needs no record (`None == None`). `--by auto` leaves out checks that `accept_due()` says are still to run. A `checks.md` that won't parse counts as due. Autopilot and the marshal keep their rules (`by` falls through to `None`).
- **The approver's `land-checks` reply.** This is spoofing: an agent writing its own `HARMLESS`. The reply is now vouched before it is written, like the marshal's. I checked that `cmd_agent` can't vouch content the script didn't produce:
  - `append` is `False` for `land-checks` (`factory.py:12546`), so text already in the target is never prepended into what gets vouched.
  - `own_report()` returns `None` for the approver, which isn't in `EDITS_ROLES`, so a reply someone else wrote to the target is never filed as the approver's.
  - `checks_clearance()` treats an unvouched record as missing, which goes to the `checks` step (ask again), never to a stop.
- **grep's `-f` glued after other options.** This was information disclosure. I probed `read_only_command()` directly:
  - Refused: `-rf/etc/passwd`, `-rnf/etc/passwd`, `-rf=/etc/passwd`, `-rlf/tmp/a`, `-iFf/etc/passwd`, `ugrep -rf~/x`, `-rnf ../x`, `-rf -- /etc/passwd`.
  - Allowed: `-rn word docs`, `-rfpat.txt x`, `-ref x`.
  - Anything the new rule can't tell apart (`-e` with a pattern holding `f`) is refused, which only over-refuses.
- **Untracked file names in a patch round's ask record.** Beyond the crash, this closes a record-injection path. A file named `x\nDIRECTION: …` or `x\nANSWER: D9` could have put lines into a vouched ask record. Both `cmd_patch` and `open_train_round` now refuse before writing, with the break escaped in the refusal, and the refusal goes out as JSON, which escapes control characters.
- **`released_problem`.** These are strings from `land --close`'s own output, joined into the loop's JSON. No new sink.
- **Secrets, dependencies, destructive operations.** None are added. Nothing new deletes, pushes or publishes.

**Low: race at `train --begin`.**
- `train.py:899–909` records each change's `checks_sha` (in `_member_entry()`) before `checks_unshown()` hashes the file again at `:940`. In between, `_checks_now()` runs `preflight` for each picked change, so the window can last seconds.
- A process that flips `checks.md` from shown (S0) to S1, back to S0, then to S1 again would pass the comparison while the train records S1. `checks_clearance()` would then clear S1 `as approved`.
- An accidental edit doesn't follow that pattern, and a hostile process could rewrite the shown record more simply.
- Fix: have `checks_unshown()` compare the `checks_sha` already in `state["changes"][name]`, so the hash that was compared is the one later cleared.

**Low: double read in `checks_clearance()`.**
- `landing.py:2811`: `vouched()` reads the file, then `read_checks_record()` reads it again, so a swap in between reads an unvouched reply.
- Fix: read the text once, check it with `factory.vouched_text()`, and parse that same text.

**Info: hash and display read separately in `land-check --asking`.** At `landing.py:2450` the hash is taken before `change_entry()` reads the checks it shows. That catches a one-way edit, as the comment says, but not a flip back to the original. Same threat class as the race above.

- NIT: plugins/factory/scripts/train.py:1009: `checks_unshown()` hashes `checks.md` again, not the `checks_sha` the member entry recorded seconds earlier, so a file flipped back in between passes the comparison while the train clears what the entry recorded; compare `state["changes"][name]["checks_sha"]` instead {robustness S med}
- NIT: plugins/factory/scripts/landing.py:2811: `vouched()` and `read_checks_record()` each read the approver's record, so a swap between the two reads an unvouched reply; read the text once, check it with `vouched_text()` and parse that text {robustness S low}

**Done well:**
- Every new check fails closed. A missing hash or unreadable record leaves the change out or asks again, and the landing's question and terms are untouched.
- The vouching reuses the marshal's tested path rather than adding a second one.
- The name refusal uses the same characters `str.splitlines()` breaks on, the rule the record is read back with, so what is written and what is read can't drift apart.

**What I checked and ran:**
- Read the intent, `decisions.md`, `notes.md`, the build report, the gate record (green, `Scope: round`) and the whole diff.
- Read `_train_begin`, `_member_entry`, `checks_clearance`, `vouched`/`_vouch`, `cmd_agent`'s write path, `own_report`, `holds` and the `land-checks` target.
- Ran `read_only_command()` on the 11 grep forms above through a throwaway test file, which I deleted afterwards. I didn't run the gate.
