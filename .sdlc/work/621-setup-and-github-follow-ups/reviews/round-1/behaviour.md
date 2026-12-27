VERDICT: PASS

There is no `checks.md` for this change, and the spec names no single command to run. I ran the closest paths: the three test files the change touches, and `sdlc.py readiness` and `sdlc.py config` on a scratch repo with a refused base.

## Notes
- **`checks.md`:** none exists, so there is nothing to read or run.
- **Landing question paging (2026-12-27-3):** `_authors()` pages up to `LAND_PAGES` (10). It stops when a page comes back short (the window has ended) or `enough` authors are seen. `capped` is true only when it ran out of pages on a full page short of `enough`. `closing._land_facts()` passes `enough=LAND_TEAM`, and `enough` has a default, so a tracker that doesn't take it still works. This matches the spec. The new tests drive two pages and the cap, and they pass.
- **Refused base (2026-12-27-5):** `drafts.md` Step 2 now asks for the base on `unset` and on `refused: …`, and says the reason first. Step 3 says a refused line is replaced with the answer. `cmd_readiness()` gains a required `git.base` item that is `missing` when the base is refused. I couldn't run the `drafts.md` wording; it is prose. The test in `tests/test_readiness.py` that covers it passes.
- **Resending a post (2026-12-26-50):** `post_verdict()`'s `there()` now holds only when the newest verdict equals this call's `verdict`, `ref` and `why`. `post_notes()`'s holds only when this call's text is among the member-trusted notes comments for the entry, so it finds a post that did land and stops resending an older one. Tests in `tests/test_register_github.py` pass.
- **Gate:** `build/round-1.gate.md` shows PASS on both attempts. I did not rerun the gate.

## Evidence
- I ran `pytest -n 2` on `tests/test_pull_request.py`, `tests/test_readiness.py` and `tests/test_register_github.py`. The result was 649 passed, 1 skipped, exit 0.
- I made a scratch git repo with `[git] base = "--upload-pack=x"` in `.sdlc/config.toml`. `sdlc.py config` gave `base: null` and `base_source: "refused: '--upload-pack=x' begins with '-', …"`. `sdlc.py readiness` gave `complete: false`, and its `git.base` item carried the refusal reason. That matches the spec: the refused base is not complete, so setup runs for it.
- I read the diff. It matches the Approach. The notes comparison is by stripped text rather than a digest, which the spec allows.
