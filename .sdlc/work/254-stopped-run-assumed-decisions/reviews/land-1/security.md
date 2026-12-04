VERDICT: PASS

## Notes

**Trust boundaries.** The diff has one new untrusted input: `decisions.md`, which factory agents write (model output). That file now reaches three places:
- ship's preview, as text;
- ship's question, as ids only;
- the ship step, which writes it back, ticking each id named in `--confirmed`.

STRIDE, applied to that input:
- **Tampering and repudiation.** An agent could try to hide a default or have it ticked unseen. `open_ledger()` uses the same anchored `LEDGER_RE` as `factory.py` and the other readers. An open box the regex can't read is reported as `GARBLED_LEDGER`, and `_ledger_refusal()` refuses on it. `sdlc.py ship` refuses while any default or blocking line is open and not named in `--confirmed`. It also refuses a `--confirmed` id that is neither an open default nor one already ticked in the landing's form (`confirmed_defaults()`). So the skill can't tick an invented id, and can't skip an open line.
- **The skill confirming lines it never showed.** The question's clause lists the open default ids, and the script builds that list from the ledger itself (`cmd_ship_question` calls `open_ledger()`), so the skill can't leave one out. `--changed` rejects ids that aren't open defaults, in both `--question` and `--preview`.
- **Injection.** The ledger text goes only into the preview as plain text. `splitlines()` keeps it to one line per entry, and it reaches no shell, path or eval. The person's own words for a changed default go into the file, never onto a command line (`assumed.md` Step 6), so no argument injection is possible.
- **Write safety.** `_tick_confirmed()` runs after ship's last refusal. It edits only the matched lines, and keeps each line's ending and every other byte. The `[5:]` slice is safe because `LEDGER_RE` is anchored at `^- \[ \]`. The write passes `newline="\n"` and `encoding="utf-8"`, as the Windows rule requires. It writes only inside the change's own folder, which ship already stages, and it doesn't commit or push.
- **Escalation of authority.** The tick text is the landing's own `DECIDED + CONFIRMED`. That makes it the person's confirmation, given at ship's yes, which is the stated intent. It is never `DECIDED_AUTOPILOT`, so the autopilot and person records stay separate.

**Separation.** `sdlc.py` still reads the factory's files only through `factory_records.py`. The new copies (`OPTION_RE`, `WHY_RE`, `sub_lines`, `open_ledger`, `confirmed_defaults`) are listed in `tests/test_modules.py`'s pinned names. No new dependency, secret, network call or push.

**Landing round.** The resolver merged 251's `rounds` argument with 254's `assumed`/`changed` additions in `ship_question` and `cmd_ship_question`. Nothing changed in the security behaviour: the `--changed` check still runs before the question is worded.

**What I checked:** the full diff of `scripts/`, `skills/ship/` and the factory-records copies, from `6dbcb5b`, plus `LEDGER_RE` and `OPEN_BOX` in both `factory_records.py` and `factory.py`. I ran no tests.

Medium/Low: none.
