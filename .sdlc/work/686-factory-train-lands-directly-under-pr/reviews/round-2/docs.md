VERDICT: PASS

The two tests the kept change asked for are in place and pass. I ran both, and the other tests in `tests/test_land_direct_train.py` were not run.

- **No record:** `test_a_mark_close_has_no_record_of_is_cleared_and_closed_afresh` covers it. It asserts the mark is cleared, the step goes on as a first direct close (`--way direct --approved`), and the change is landed.
- **Unreadable `--check`:** `test_a_mark_whose_check_won_t_read_is_kept` covers it. It stubs `landing._close_check` and asserts the mark is kept, nothing is closed, and the refusal names `/sdlc:close 001`.

The rework touched only the test file. I found no new doc falsehoods, and no stale lines were named.

## Notes
- NIT: plugins/factory/README.md:2102: the list of `train` flags names `--eject`, `--stop`, `--patch` and `--aside` but not the new `--way direct`. It is described at line 281, so this is only a pointer. {docs S low}
- Done well: the diff updates `AGENTS.md`, `docs/REFERENCE.md`, `docs/PROCESS.md` and the factory README together, and the `_direct_resume` docstring matches its behaviour.
- Read: the `_direct_resume` function in `landing.py`, the two new tests, and README lines 281, 2102 and 2235. I ran the two new tests only.
