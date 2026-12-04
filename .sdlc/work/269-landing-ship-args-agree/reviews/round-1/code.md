VERDICT: PASS

All six requirements have code and a test that would fail without it. The gate record (`build/round-1.gate.md`) is green.

## Notes
- R1: `factory._sdlc(..., pinned=False)` sets `SDLC_OWN_SCRIPT=factory` only when pinned, in `factory.py`. `test_a_pinned_sdlc_call_stops_the_own_script_handoff` checks both the pinned and unpinned environments, including a stray `off` value.
- R2: `_preflight()` and both `ship` calls in `cmd_land` are pinned. I grepped every `_sdlc(` call in `plugins/factory/scripts/`. The only calls to commands in `OWN_SCRIPT_CMDS` outside `landing.py` are `base`, `resolve`, `run-cases` and `sync` in `factory.py`. The spec deliberately leaves those unpinned. The AST test fails on any later unpinned `ship` or `preflight` in `landing.py`.
- R3: the end-to-end test lays the repo out as the plugin's own and edits the change's `scripts/sdlc.py` to refuse without a new flag. It asserts `state: committed` and that the marker file was never written.
- R4: the recording test drives `cmd_land_close` and asserts the `close` call is unpinned. `closing.py` is untouched.
- R5: `sdlc.py` is untouched.
- R6: `OWN_SCRIPT_ENV` is a constant in `factory.py`, used by `UNSET_FOR_SDLC` and `_sdlc`. A test pins it equal to `sdlc.OWN_SCRIPT_ENV`.
- Done well: the fix is minimal. It adds one keyword and a few `pinned=True` arguments, with no new handoff mechanism. The comment above `UNSET_FOR_SDLC` explains why close stays unpinned.
- I ran no tests myself and relied on the gate record.
- NIT: plugins/factory/README.md:101: the edit leaves one very long line ("The train stacks each change … conflicts goes to the `resolver`…"), well past the file's wrap width. Re-wrap it. {style S low}
- NIT: docs/CONTRIBUTING.md: the diff touches the paragraph the spec names. I did not re-read the final wording, which is the docs reviewer's job.
