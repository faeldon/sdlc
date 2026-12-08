VERDICT: CHANGES

- CHANGE: scripts/board.py:995: a card showing `now: spec … running` or `waiting on you: spec draft` still says `next: /sdlc:spec`, which sends the person to draft a second spec by hand while the factory's draft is running or waiting for their yes; for a `spec` track, say to wait while it runs (or `/sdlc-factory:spec NNN` if its session ended), and when it waits, to answer in the session running `/sdlc-factory:spec NNN` (rerun it if that session ended)

## Notes

**Read:**
- Both screenshots, 1280x800 and 390x844.
- `intent.md`, `plan.md` and `build/round-1.gate.md`. The gate passed (`./check.sh`, exit 0); the recorded output tail shows no test count.
- `scripts/board.py` (`_progress()`, `_spec_progress()`, `next_action()`), `spec_running()` in `scripts/factory_records.py`, the step rendering in `scripts/board.html`, the fixture's `build.sh`, and the start of the factory's spec skill.
- There is no `decisions.md`.

**States the screenshots don't show:**
- **Phone width:** the 390px shot ends inside Needs you, so neither spec card is visible there. They use the same card and step row as the others, so I expect them to wrap normally.
- **A revision over an old draft:** from the code, it reads as running, which is right.
- **A session that returned with no draft, or one past the agent timeout with no draft:** from the code, there is no track and the card looks as it did before, as the intent and plan intend.

**Smaller findings:**
- The `waiting on you:` card (016) stays under Designing and isn't counted in the header's "4 need you" or the Needs you column. The intent asks for the message on a Designing card, so I don't require a change. On a phone, though, Needs you comes first and someone reading only that would miss this draft.
- A spec-writer that failed or timed out with no draft leaves a blank card that looks the same as one never started. This is no worse than before.

**Done well:** the two states differ in words as well as colour and border (`now: spec` with `5s so far · running`, against `waiting on you: spec draft` with no timer), so a person can tell them apart at a glance.
