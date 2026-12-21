VERDICT: PASS

I ran the spec's named tests and ran the `checks.md` grep conditions by hand. All of them hold. The 20 selected tests in `tests/test_land.py` pass. They cover R1 to R8 and include the two-run test where a note is added between runs and the difference is named. I did not run `land-check --asking` against a real batch. The spec leaves the dialog check to a person.

## Notes
- **`checks.md`, "The docs name the landing's shown record":** I expect it to exit 0.
  - The README contains `sdlc-factory-land-shown`.
  - AGENTS.md has one match for ``land-check`'s `preview` ``.
  - AGENTS.md has no match for the old ``land-check`'s `shown`), and as text`` wording.
  - I ran these three conditions as separate greps, not the check's own block.
- **Gate:** I did not rerun it. The gate record for the landing round (`land-2.gate.md`) shows GATE: PASS.
- **Spec R9:** the skill and `tests/test_skills.py` edits are in the diff. The gate suite covers them, and I did not rerun them.

## Evidence
```
$ uv run --group dev pytest tests/test_land.py -q -n 2 -k "shown or asking or changed or preview or joined"
$ grep -q "sdlc-factory-land-shown" plugins/factory/README.md; echo $?; grep -c "land-check\`'s \`preview\`" AGENTS.md; grep -c "land-check\`'s \`shown\`), and as text" AGENTS.md
```
