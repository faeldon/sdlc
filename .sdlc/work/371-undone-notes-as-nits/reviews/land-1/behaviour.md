VERDICT: PASS

## Notes

**What ran**
- **Named tests:** the nit, undone, approve-prompt and spec-prompt tests in the four touched test files passed (78). They cover `land-check` showing the nit, `land` filing it, core reading the held entry back, the `seed` offer, and `start`'s question and refusal.
- **Landing shapes, by probe:** a fileable `→ nit:` reads with both paths and keeps the colon in its title, and its line reads `filed as a nit, [nit] …`. A pathless one and an `L`/`high` one are each carried as a seed that says why. A plain `→ seed:` reads as before.
- **The offer against this repo's real register, by probe:** `scripts/board.py` was offered one nit on that file. `tests/` was offered five, each of the four printed sitting under that directory. Text naming no path was offered none, and the spec prompt's `nits` part rendered as the spec words it.
- **Gate:** `build/land-1.gate.md` reads `GATE: PASS` for `./check.sh` on this build. I did not run the suite again.
- **Not run:** a real factory landing with a live approver, which is a paid run the spec leaves to the person.

**`checks.md`, read and not run.** I expect all six to pass, because each sentence it looks for is in the diff once line wraps are squeezed. `build/land-accept.md` also records them passing on this build.
- **The approver is told when to propose a nit:** passes.
- **The spec-writer takes in offered nits and names them:** passes.
- **The build skill's S2 takes in the offered nits for a Tier 1:** passes. The new sentence is there and "Take in no nit but the group's" is gone.
- **The land skill shows and ticks an approver's nit:** passes.
- **The factory README's landing paragraph names the approver's nit:** passes.
- **REFERENCE.md says an approver's nit names no pass:** passes.

**Already recorded, not raised again:** the one-word label read as a path (F8), a path with parentheses carried as a seed (F9), and `open-seed` not rechecking a taken-in nit (the held seed in `entries.md`).

## Evidence

$ cd <path-to-clone> && uv run --group dev pytest -q -n 1 tests/test_land.py tests/test_factory_seed.py tests/test_factory_decisions.py tests/test_prompts.py -k "nit or undone or approve or spec_prompt"
$ cd <path-to-clone> && uv run --quiet --with python-frontmatter --with pyyaml python -B <tmp>/tmp.vVvqxFxcJf/probe.py "$PWD" <tmp>/tmp.vVvqxFxcJf
