VERDICT: PASS

## Notes
- The change is internal to the factory's landing and patch round. It touched `plugins/factory/README.md`, which already records the new behaviours: the amend retried after a refusal, a stray file refused by name, and a reviewer's reply counted only for the build it read. It also records the `<role>.build` file.
- I checked `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md`. None says anything the diff makes false. I grepped them for `.amended` and the stale-review signal. The REFERENCE.md lines at 1050 and 2046 about amending a round into the landing commit still hold.
- Done well: the README's step table and its file listing were both updated with the `<role>.build` detail, so the two agree.
- I read only the README diff and the `.sdlc/work` intent. I didn't read the code diff, so I haven't checked the README's wording against the code. I also didn't check whether `<role>.build` for a person's round matches what the code writes.
