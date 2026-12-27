DECISION: READY

**Why:** Every requirement, R1–R19, has a test or a `checks.md` check. The builder showed each test failing when its code was broken. The round-1 reviewers all passed (behaviour, code, security, test). The docs reviewer's one CHANGES finding, a claimed wrong `next` key in `resume.md`, was dropped by the arbiter. The exit JSON does set `"next": reading.get("next_landing")`, so the doc is right. The round gate passed twice (`./check.sh --round --remote`), and the build report says the full gate passed too. `decisions.md` and `notes.md` don't exist, so there are no open decisions, defaults or undone items.

**Open items:** none. Only F3 is filed (see SHOWN). F1, F2, F4 and F6 are minor nits weighed below the filing bar. F5 was answered `wrong`.

**Decisions to confirm:** none. The folder has no `decisions.md`.

- SHOWN: The change edits `train.py` and `landing.py`, both `[review] sensitive`. It moves the landing's promise: a yes now also covers adding a change that became ready since, but only one with no signal, only with `[land] auto` on, and recorded `by=auto joined=mid-train`. The landing question (R16) says so. — This is the person's own request, and the spec's *Contracts touched* section records it.
- SHOWN: Finding F3 is recorded as a nit (robustness, S, med). `name in state.get("ready_at_begin") or []` at `train.py:2566` parses as `(name in …) or []`. It is safe today because `_no_additions()` runs first. — A later edit that removes that guard would make it raise.
- SHOWN: The spec leaves four questions to the person: a `join` call when a change becomes ready, whether ejected changes count toward `[land] batch`, the name `joined=mid-train`, and autopilot's trains taking no addition (R7). — Each was settled in the spec as written, and the person may want to reopen one.
- SHOWN: The remote gate warns that the mirror's Actions budget runs out about 2026-12-28, and gates fall back to this machine until then. — It is context for the next gate runs.
- PERSON: Watch one live train take in a change that became ready while it ran, then read its `Close` commit and `Sdlc-Landed: by=auto joined=mid-train` line. The person runs this, since the spec leaves it to them.

**For the person at ship:** Look first at `plugins/factory/scripts/train.py`: `addition_refusal()`, `_take_adds()`, `_join()`, `_unjoin()` and `_gating()`. Then look at `landing.py`'s `change_entry()` and the `land_message()` change. The only published interface touched is the `Sdlc-Landed` trailer, extended with `joined=mid-train`. `by=` keeps its three values. The person approved this in the intent and spec (*Contracts touched*).

- IMPACT: minor — someone holding the previous release newly gets the marshal adding a clear, newly ready change to a train under way, with `[land] auto` on. Nothing existing was renamed or removed.
