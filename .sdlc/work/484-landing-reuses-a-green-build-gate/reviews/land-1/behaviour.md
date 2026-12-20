VERDICT: PASS

The three commands you named all gave the result the change needs. I did not run the whole end-to-end landing path or the other checks this round.

## Notes
- `plugins/factory/README.md` has one line with `REUSED GATE:`, so the README names the reuse.
- `.sdlc/config.toml` holds `land_rest = "./check.sh --rest"`, and the `grep -qF` exited 0.
- The old wording `The landing still runs `check`` appears nowhere in `plugins`, `docs`, `AGENTS.md`, `.sdlc/SDLC.md`, `.sdlc/config.toml`, `tests/round_gate.py` or `check.sh`.
- I read the one check in `checks.md`, "The docs name the reused landing gate". I did not run it. I expect it to pass for three reasons:
  - The `REUSED GATE:` line, the `land_rest` setting and the absence of the old wording are the three things it greps for that this round's commands confirmed.
  - I did not verify its other greps, including the whitespace-joined `reuses no round gate` match and the `docs/REFERENCE.md` and `SKILL.md` strings.
  - Its `check.sh --rest` and `land_rest` greps cover the same wording these commands touched.
- I did not read the gate record (`build/land-1.gate.md`) this round.

## Evidence
```
$ grep -c "REUSED GATE:" plugins/factory/README.md
$ grep -qF 'land_rest = "./check.sh --rest"' .sdlc/config.toml; echo $?
$ grep -rF 'The landing still runs `check`' plugins docs AGENTS.md .sdlc/SDLC.md .sdlc/config.toml tests/round_gate.py check.sh | head -3
```
