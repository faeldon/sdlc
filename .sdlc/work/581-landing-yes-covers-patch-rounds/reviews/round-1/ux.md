VERDICT: PASS

The change is almost entirely factory and landing prose, scripts and records. The one surface a person sees in a browser is the board, and the change adds only a `patch` step label there.

## Notes

- **What I read:** both board screenshots (1280×800 and 390×844), `intent.md`, and the changed region of `scripts/board.py`. I did not open `spec.md`, the gate record (`build/round-1.gate.md`), or any of the other changed paths, including the land skill, `resume.md` and the question text in `landing.py`. I did not check the new `patch` step in `board.py` beyond its comment and label, and I did not check the wording of the landing question and details against R-numbers in the spec.
- **Screenshots:** the board loads at both widths. At 390px the header chips wrap and the cards stack in one column, so reading and acting on the board still works on a phone. The screenshots are of the fixture board and don't show a train's patch round, so I judged that state from `board.py` alone.
- **Board states I read:** in `board.py`, a patch round the train opens gets its own `patch` step at the gate's position, with the label "patching". A stopped landing with a round running shows "patch round N is fixing it, wait" with a hover that says why. That tells the person what is happening and that nothing is asked of them.
- **Strength:** the landing's one yes now covers patch rounds, and the change says so in the question and details. The cap is 3 rounds per change per landing. A stop names the change and its rounds, so the person sees why it stopped and what to do next. A loop or a change in the terms stops the train rather than going quiet. This keeps the person from being asked a second time about something they already agreed to.
- **Smaller points:**
  - Check that the "patching" label appears on the train card as well as on a stopped change's card.
  - Check that the board uses the same word for a person-opened round and a train-opened one, so the retrospective split ("recorded as the train's") is visible to the person.
  - Neither point blocks the change.
