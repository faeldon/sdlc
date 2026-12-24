
**For you to decide**

1. **Should a pipe added to a citation still stop the change?** An example is citing `pytest -q | tail -5` when the session ran `pytest -q`. The intent's three readings don't cover it, so the draft still refuses it. It was the commonest shape last window, 11 of 21 refused citations, and this change also cuts the prompt line that warned against it.
   - *Take it (my recommendation):* add "R17. A cited pipeline that no call ran counts as its first command's run, judged by that run's exit." A red run still stops the builder. The cost is that a citation like `grep x | wc -l` passes though the count was never computed.
   - *Keep refusing it:* the guard stays strictest, but about half the never-ran stops probably remain.
2. **Is M36's target of 0.3 stops per change still the measure for this change alone?** Last window's 47 stops were 23 never-run, 15 unrun and 9 part-run. With every never-run stop gone, the rate is still about 0.41. The other two causes are outside this intent.
3. **Should `agent` stop writing the `Replaced:` line?** Nothing reads it after this change. I kept it because the intent says the record doesn't change. Dropping it would be a small later change.
4. **Are two extra facts in the builder's and the resolver's prompts acceptable?** The intent keeps only "cite each command… and cite a green run". I added that an exit behind a pipe or before a `;` can't be read, and how to cite an expected failure with `! `. Both guards stay, and an agent can't guess either.

**Open questions from the intent, resolved**

- *How loose is "a command within a call"?* Whole commands, one or several in a row, never a substring. In a call the script can't split, the text must stand at a command's place.
- *Does the copied-reply rule earn its place?* No. `_copied()` only changes a refusal's words, and those citations are refused as never ran anyway.
- *Which rules are guard?* The `! ` handling and the hook-refusal reading are guard, and stay. The file-read refusal is wording only, but I kept it so the never-run count stays comparable.
- *Is the replay a gate test or a one-off?* A `checks.md` section the landing runs, never a suite test.

**Worth knowing**

- I couldn't run the replay or read git history while drafting, so R12's result is unknown. If it finds a citation the old judge took and the new one refuses, the builder will bring it to you.
- The intent names `tests/test_evidence.py`, but that file tests the per-release issue counts, not this check. It isn't touched.
- The *Your shell* edit reaches five agents the intent doesn't name, because a test pins that paragraph as one text across all eight.
- `;` chains are now read as their commands, as `&&` chains already were. The intent doesn't spell this out. I took it as matching by what ran, since each command must have run and is judged by its own exit.

**Design notes**

- The guard and wording split, the kept shape of the never-ran findings, and the figures to watch are all in the spec. The order behind 549 is the intent's `depends_on`.
- Not taken as a requirement: the decision against an experiment programme, which asks nothing of the code.
- The notes and the intent differ in one place. The notes count all quoting differences as wording rules, while the intent lists only the doubled backslash. I followed the intent and kept the ANSI-C reading.
- The notes name no image or file I couldn't read.
- No open nits were offered, and none are taken in.
