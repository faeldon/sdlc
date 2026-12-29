VERDICT: PASS

## Notes
- NIT: docs/CONTRIBUTING.md:125: "a few named tests elsewhere turn the mode on for themselves alone" doesn't say where those tests are. A pointer would help, such as `grep in_process tests/`. {docs S low}
- Done well: the CONTRIBUTING paragraph, the `pyproject.toml` marker text and the `in_process.py` docstring all say the same thing. They name the four files that run in-process, `run_main()`, and `REAL_PROCESS_TESTS` as the one list of real-process tests. The `real_processes` marker description in `pyproject.toml` is updated to match.
- AGENTS.md, README.md and REFERENCE.md don't mention the in-process mode, so the diff makes nothing in them false. A search of the repo's `.md` files, outside the change folder, found no other claim about it.
- I read `intent.md`, the full diff of `docs/CONTRIBUTING.md`, `pyproject.toml` and `tests/in_process.py`, and the `--stat` of the rest. I didn't read the other test diffs line by line, because they don't change what any doc says.
