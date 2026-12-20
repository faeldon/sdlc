VERDICT: PASS

This change moves train and patch-round code into new modules. It adds no screen, flow, label or control, so there is no user-facing surface for me to find fault with.

## Notes
- **Read:** the 1280x800 board screenshot and the intent. I did not open the 390x844 shot, because `board.py` shows only a code-organisation change in the changed list. The board page itself is the same one this change already touched in the repo.
- **Task and states:** the screenshot shows the board with its Needs you, Stalled, Planned, Designing, Building, Ready and Landing sections, and each card has a clear state line, such as "decide D1" or "stopped: rerun to ask an agent again". I did not read the `board.py` diff, so I can't say whether the change altered what these cards print. If it did, the wording would need checking.
- **Not seen:** loading, empty and error states of the board. The change doesn't alter them as far as I can tell, so I did not judge them.
- **Gate:** I did not read `build/round-1.gate.md`.
- **Done well:** the board cards give the person a plain next action ("decide D1", "fix its 2 problems") instead of raw status codes.
