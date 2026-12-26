The one KEPT change is fixed: a filer editing their issue body can no longer clear the landing's `issue` signal. The full gate passed with nothing edited after it.

## The KEPT change (security C1)

The review was right. The signal for a change's own issue rested only on the `<!-- sdlc:filed -->` line, which the filer can delete. The filer could also plant a seed marker before the change took the issue, so the mark was never written at all.

- **Core reads the entry, not the body.** A new `register_github.filed_from_itself(entry, number)` asks the member's entry comment, which the filer can't edit, whether its `Issue:` line names its own issue first. `filed_by_someone()` is true on that, or on the body's mark. `preflight`'s `filed` therefore survives the mark being removed and survives a planted seed marker.
- **`adopt()` uses the same check** to decide whether to write the mark, so a planted marker no longer stops the filer's body being kept below it.
- **`view()` takes a seed's id from its member's entry.** It falls back to the body marker only while no entry is posted yet, as after a stopped run. A planted marker can no longer take another seed's id (the review's Medium finding). I didn't add a `vet` problem for a body marker that disagrees with the entry: `_renames()` edits only the entry's id, so every renamed seed would be flagged.
- **A ledger backstop the branch can't edit.** A new `factory.record_own_issue()` adds the change's own number to the ledger's `closes` record. Open-seed and autopilot's `open_seed()` call it when they leave that number off `closes:`. `intent_closes()` then still names it, and the landing's `issue` signal fires through the same 219 path as before. An autopilot change whose record can't be written is held, like the other failures after `new`.
- **Docs and plan:** the factory README's ledger paragraph and autopilot line, REFERENCE's `filed` sentence, the `register_github.py` docstring, and plan.md's round-1 section now say all this.

## Tests, and proof each can fail

| Test | Broken to | Result |
|---|---|---|
| `test_a_filed_own_issue_stays_filed_whatever_its_body` (mark removed; seed marker planted) | entry check off in `filed_by_someone()` | both cases red: `None == [10]` |
| `test_a_planted_seed_marker_still_gets_the_filed_mark` | `adopt()` deciding from the body again | red on the body |
| `test_a_planted_seed_marker_takes_no_other_seed` | `view()` preferring the body marker | red on `seeds` |
| `test_open_seed_leaves_the_taken_issue_off_closes` (now also checks the ledger and that the landing's signal has kind `issue`) | open-seed's record skipped | both cases red |
| `test_a_seed_on_its_own_issue_records_it_in_the_ledger` | autopilot's record skipped | red: `{'15'} == {'1', '15'}` |

Every break was put back.

**Runs:** the round's 12 test cases by name all pass. The register, intake, modules, factory docs and skills files pass together (958). The four acceptance checks pass, `vet --strict` reports nothing, and the full gate passed (remote run 51886059802, both plugin validations).

**Still in notes.md:** the Windows `\r\n` item, unchanged.

- FINDING: A change opened by hand with `/sdlc:intent` and then built by the factory gets no ledger record of its own issue. Only open-seed and autopilot write one. Its `filed` rests on the member's entry, so the filer can't clear it, but a branch that edits its own `sdlc.py` could. That is the existing trust the landing already gives a branch's `preflight` for every risk signal, not something this change added.

## Evidence

```
$ uv run --group dev pytest -q -p no:randomly tests/test_register_github.py::test_a_filed_own_issue_stays_filed_whatever_its_body tests/test_register_github.py::test_a_planted_seed_marker_still_gets_the_filed_mark tests/test_register_github.py::test_a_planted_seed_marker_takes_no_other_seed tests/test_register_github.py::test_preflight_names_a_filed_own_issue tests/test_register_github.py::test_a_change_takes_an_adopted_issue tests/test_factory_seed.py::test_open_seed_leaves_the_taken_issue_off_closes tests/test_autopilot.py::test_a_seed_on_its_own_issue_records_it_in_the_ledger tests/test_autopilot.py::test_a_seed_with_an_issue_is_opened_with_closes tests/test_land.py::test_a_filed_own_issue_is_an_issue_signal
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 585
```
