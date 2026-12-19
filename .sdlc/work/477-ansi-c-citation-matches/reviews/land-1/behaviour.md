VERDICT: PASS

The change does what the intent says, and the new tests and a direct check agree.

- A `$'\u00a0'` citation now keys the same as a call recorded with the NBSP character, in both directions. This was the bug in #474.
- `$'\u00a0'` and `$'\u00a1'` still key differently, so a near miss is still refused.
- A refusal shows the call with a non-ASCII space as its `\u00a0` escape.
- The refusal tests cover each quote kind and the unclosed `$'` case.

One thing differs from the intent: it says the tests go in `tests/test_evidence.py`, but they are in `tests/test_evidence_record.py`. That file already holds the evidence tests, so I raised no CHANGE for it.

## Notes
- `checks.md` does not exist for this change, so there are no acceptance checks to read.
- The intent names no end-to-end command. I ran the closest path, which is the key comparison and the three new tests (`test_an_ansi_c_word_keys_by_its_value`, `test_a_quoted_non_ascii_space_is_part_of_its_word` and `test_a_citation_with_an_ansi_c_escape_matches_its_call`). All three pass.
- I read the gate record `build/round-1.gate.md`. It shows `GATE: PASS` with exit 0. I did not run the gate again.

## Evidence
```
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_evidence_record.py -k "ansi_c or non_ascii_space"
$ python3 -I -c "
import importlib.util as u
s=u.spec_from_file_location('e','plugins/factory/scripts/evidence.py');m=u.module_from_spec(s);s.loader.exec_module(m)
k=m._command_key
print(k(r\"printf %s \$'\u00a0'\")==k('printf %s \$\'\xa0\''), k(r\"echo \$'\u00a0'\")==k(r\"echo \$'\u00a1'\"))
"
```
