VERDICT: PASS

## Notes
- NIT: plugins/factory/README.md:1196: "as on a put-back" still doesn't say it means the unread-records signal, so a reader has to guess what `land-check` names. {docs S low}
- The new README paragraph and `patch-round.md` now say the file must be removed before the *next* round opens. They also say a round that opens with the file still there counts it as there before it too. That matches the fix for last round's kept change, which was about the words and the round's behaviour. Whether `round_edits.py` and `landing.py` actually do this is for the code reviewer. I didn't check it.
- Done well: the README and `patch-round.md` give the same instruction. The README also says why removing the file alone would throw the round's edit away.
- I read `plugins/factory/README.md` and `plugins/factory/skills/build/patch-round.md` as diffs against HEAD. I didn't open AGENTS.md, README.md, `docs/CONTRIBUTING.md` or `docs/REFERENCE.md`, because the diff doesn't touch anything they describe.
- I ran no commands beyond the diffs.
