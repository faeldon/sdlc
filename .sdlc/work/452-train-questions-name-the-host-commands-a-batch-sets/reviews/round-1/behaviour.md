VERDICT: PASS

I ran the change's tests, which cover its end-to-end behaviour. The landing question, its shown text and autopilot's preview now name the cleanup. A change whose own diff sets a close key gets a `commands` signal. Autopilot holds a change with that signal, and the landing never approves itself over one. The R14 test for a close rerun with no pending deploy passes with both parameters. The spec names no command to run beyond those tests, so they are the closest path.

## Notes
- The gate record `build/round-1.gate.md` is `GATE: PASS` (`./check.sh --round`, exit 0). I did not rerun the gate or the whole suite.
- `checks.md` has two sections. I read each and tested its phrases against the files with a grep I wrote myself, not the check blocks.
  - **`docs-name-what-a-close-runs`:** I expect it to pass. All 9 phrases it looks for are present once each, after whitespace is collapsed, in the land SKILL, the autopilot SKILL, the factory README and `docs/REFERENCE.md`.
  - **`needs-you-names-open-deploys`:** I expect it to pass. The sentence it requires is in REFERENCE.md. I did not confirm the sentence sits inside the paragraph that starts with `` `status` ends with ``, so that part is unchecked.
- Nothing was left unrun. One earlier command exited 75 because the machine's slots were short, and the retry ran.

## Evidence
```
$ uv run --group dev pytest -q -p no:cacheprovider tests/test_land.py tests/test_autopilot.py tests/test_deploy.py -k "close_key or base_changed or unparsable or cleanup_is_named or deploy_is_a_signal or names_only_what or every_signal_has_a_kind or names_the_cleanup or names_the_deploy or holds_a_change_that_sets or quotes_the_preview or no_pending or rerun"
```
