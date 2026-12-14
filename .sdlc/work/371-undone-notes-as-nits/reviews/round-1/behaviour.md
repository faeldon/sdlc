VERDICT: CHANGES

- CHANGE: plugins/factory/scripts/landing.py:382: a `→ nit:` with no path but a colon in its title is filed as a `[nit]` with a bogus path. `Tidy the log: say it once {docs S low}` reads as path `Tidy the log`, title `say it once`, and `nit_unfiled()` returns None. R2 says a `→ nit:` with no path is carried as a seed and never filed. A nit filed this way has a `Paths:` naming no file, so `offered_nits()` can't match it to the file it was meant for. Treat a "path" containing whitespace as no path, so the note is carried as a seed with its reason, and add that case to `test_a_nit_that_cant_be_filed_is_carried_as_a_seed`.

## Notes

**What ran**
- The nit and wrapped-undone tests in the four touched test files passed (45). They cover `land-check` showing the nit, `land` filing it, core reading the held entry back, the `seed` offer, and the question and refusal at `start`.
- `offered_nits()` against this repo's real register offered six open nits, all on the paths named: `scripts/board.py` and files under `tests/`.
- I ran no real factory landing with a live approver, which would be a paid agent run. The spec leaves that to the person.
- The suite's result for this round is the gate record, `build/round-1.gate.md`: its first line is `GATE: PASS`. The attempt shown in the part I read is an earlier FAIL under `./round-check.sh`, which the builder's test fix answers.

**`checks.md`, read and not run.** I expect all six to pass, because each sentence it greps for is in the diff, including across line wraps once whitespace is squeezed.
- **Approver is told when to propose a nit:** passes. The sentence is in `agents/approver.md`.
- **Spec-writer names the nits:** passes. The sentence is in `agents/spec-writer.md`.
- **Build S2 takes in the offered nits:** passes. The new sentence is there and "Take in no nit but the group's" is gone.
- **Land skill shows and ticks an approver's nit:** passes. Both strings are there.
- **Factory README's landing paragraph:** passes.
- **REFERENCE.md says no pass:** passes.

**The builder's note in `notes.md`.** `open-seed` doesn't recheck that a nit taken in beyond the group is still free. R14 asks for the refusal at `start` only, so I don't raise it.

## Evidence

$ uv run --group dev pytest -q -n 1 tests/test_land.py tests/test_factory_seed.py tests/test_factory_decisions.py tests/test_prompts.py -k "nit or wrapped_undone"
$ PYTHONPATH="$PWD/plugins/factory/scripts" uv run --quiet --with python-frontmatter --with pyyaml python -B "$TMPDIR"/tmp.8etc8cUX2X/probe.py "$PWD"
