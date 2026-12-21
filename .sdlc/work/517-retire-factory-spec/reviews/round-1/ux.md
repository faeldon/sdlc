VERDICT: PASS

This change is almost entirely docs, skills, tests and factory scripts. The one surface a person sees is the board's "next step" text. I found nothing that blocks a person from doing the task or leaves them misled.

## Notes

- **What I read:**
  - Both screenshots are the board index, `index-1280x800.png` and `index-390x844.png`. I opened the 1280 wide one in full; I did not open the 390 wide one, so I haven't judged the phone layout. The change touches no board layout or markup.
  - `intent.md`.
  - The `board.py` next-step logic, around lines 1360–1395.
- **Board next step:** the 1280 wide screenshot shows the Designing column and its cards. I could only confirm from the code that the next-step text no longer sends a person to the retired `/sdlc-factory:spec` skill.
  - A spec draft in progress now says to wait for the factory or to rerun `/sdlc-factory:build <id>`.
  - A paused draft says to answer the question in the session running `/sdlc-factory:build <id>`.
  - A Tier 2 change at `plan` points to `/sdlc:spec`, which stays.
  - Each message names a command and says what to do if the session ended.
- **States I couldn't see:**
  - I did not check the new "change R<n> to:" and "drop R<n>" answers in `build/answers.md`.
  - I did not check the builder's wording for offering them.
  - I judged the board states from the code and the one screenshot above.
- **Smaller finding:** the board's next-step line is plain text, so a person has to copy the command. That is how the board already works, and this change doesn't alter it.
- **Done well:** the board's next steps still name a command to run when a session has ended. The retired skill's name leaves the live guidance, while the board still reads past runs that name it.
