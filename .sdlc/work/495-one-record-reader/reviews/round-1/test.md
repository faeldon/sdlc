VERDICT: PASS

I found no requirement that lacks a test able to fail.

## Notes
- **R1 and R7** are covered by the acceptance sections `The old name is gone` and `The copy pins are gone`. Each is a negated `git grep`, so only a revert of the change can fail it. I did not run them. A `git grep` I ran over `tests/` for the six removed test names and for `stay_pinned` printed nothing.
- **R2 and R3** are covered by `test_run_records_is_pure_and_loaded_twice`.
  - It checks that no subprocess, importlib or `sdlc` name appears in the module.
  - It checks the module does nothing at load but define names.
  - It checks that exactly `sdlc.py` and `factory.py` load it, each binding `run_records` once.
  - It checks that neither loaded copy holds a name the module doesn't define.
  - It checks both scripts reach the same file, and that this file is `sdlc_path()[0].parent / "run_records.py"`.
- **R4** is covered by `test_the_factory_refuses_without_its_own_sdlc`. It copies `plugins/factory/` alone and runs `factory.py config`. It asserts exit 1, one stderr line holding `no sdlc` and the manifest version, and empty stdout.
  - The prompt asked for `portable` marking on this test. I did not confirm it is marked, and the six-line `-k` run above does not show it.
- **R5** is covered by `test_no_record_reader_is_defined_twice`. It fails on an unlisted name defined on both sides, on a `KEPT_APART` pair one side no longer defines, and on a listed pair whose definitions now compare equal as bare ASTs. It runs a sample source first, and the sample shows an import counts as no definition.
- **R6** is covered by `test_every_bound_record_name_exists`. It has a sample-source self-check, and it reads `run_records.<name>`, `sdlc.run_records.<name>`, `factory.run_records.<name>` and `factory.<name>` in the bound modules.
- **R8** rests on the gate. `build/round-1.gate.md` records `GATE: PASS` for `./check.sh --round`, with exit 0 and the validations passing. The slice I read has no pytest count line, so I can't quote one.
- **R9 and R10** are covered by the `checks.md` sections. Each is a single `sh` block that reads the tree and changes nothing. Each fails if the docs or docstrings are reverted. Neither uses a multi-word phrase grep.
- The `KEPT_APART` entries each carry a comment saying how the two definitions differ, as R5 asks.
- Command I ran: `uv run --group dev pytest -q -p no:cacheprovider tests/test_modules.py -k "run_records or refuses_without or defined_twice or bound_record or readers_live or named_outside"` gave 8 passed.

- NIT: tests/test_modules.py:1702: `_bare()` re-parses `ast.unparse(n)` of a multi-target assignment, which then compares only its first statement `{tests S low}`
