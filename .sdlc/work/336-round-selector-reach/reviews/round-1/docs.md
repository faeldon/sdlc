VERDICT: PASS

## Notes

- NIT: .sdlc/round-tests.py:31: the new "or that won't parse (`starts_script()`): it imports `uv_run`…" runs two sentences together, so "it imports" reads as the unparsable script rather than the test that counts as starting one. End the sentence after "won't parse", then begin "A test starts a script (`starts_script()`) when it imports…". {docs S low}

**Done well:** the selector's module docstring was rewritten with the code. It states the depth bound, the hub stop, the argv-position rule and the new condition for process-starting tests, and a test pins its key terms (R9).

**Docs checked:**
- I searched `AGENTS.md`, `docs/CONTRIBUTING.md` and `docs/REFERENCE.md` for the round gate, the selector and its callers, and read the matching REFERENCE.md passage on `commands.round_check`. A grep of `README.md` and `docs/CONTRIBUTING.md` for the gate, test commands and `.sdlc/` tools found no description of how the selector picks tests. I did not read the four docs end to end.
- The host-facing `round_check` contract is unchanged, and the diff deletes or renames no path.
- I also checked `.sdlc/SDLC.md` (lines 69–72) and the `round_check` comment in `.sdlc/config.toml`. Both still hold: "their callers" does not claim an unbounded reach.
- I read the change's intent, spec, plan, decisions and notes, `git diff`, `git status`, `round-check.sh` and the selector's docstring. I ran no tests or gate.

**Outside this pass, for whoever weighs the tests:** `notes.md` gives `cmd_ready`, `render_issue`, `folder_ignores` and `_resolve_trunk` counts exactly equal to their caps in `test_the_selection_on_this_repo_is_bounded`. A later, unrelated test file that any of those selections picks up would therefore fail the gate. I inferred this from those numbers and did not run it.
