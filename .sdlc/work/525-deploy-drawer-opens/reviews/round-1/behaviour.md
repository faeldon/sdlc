VERDICT: PASS

## Notes

Clicking a deploy card opens its drawer again. I drove the served board in the installed Chrome against a scratch copy of the fixture board holding one stopped deploy:

- **Opening:** after a change's drawer had been opened and closed, the deploy card opened its own drawer. It showed the title, the `said` line in `d-yours` and the command view, with an empty `d-row`, the file list and Raw toggle hidden, and focus on `d-close`.
- **Poll:** a changed record repainted the `said` line, and its `<b>` stayed text.
- **Entry removed:** the open drawer said "No open deploy for 291-open-three now."
- **Closing:** Escape closed the drawer, and the page raised no error at any step.

The four named tests passed. The `xfail` mark is gone in the diff. For `./check.sh`, I rely on the gate record `build/round-1.gate.md`: PASS at round scope. The landing's gate runs the whole suite.

The change folder has no `checks.md`, so there was no acceptance check to read.

The first browser run failed before loading the page, because the Chromium build this Playwright expects isn't installed. I changed the scratch script to launch the installed Chrome and ran it again. So `tests/test_board_browser.py` would likely skip on this machine; I didn't run it.

I didn't test a deploy in the waiting state in the browser. It goes through the same `paintDeploy()` write.

## Evidence

```
$ S=<tmp>/tmp.UH8tv12FKY; sed -i '' 's/p.chromium.launch()/p.chromium.launch(channel="chrome")/' "$S/e2e.py" && PYTHONDONTWRITEBYTECODE=1 uv run --group dev python "$S/e2e.py" "$PWD"
$ uv run --group dev pytest -q -rs -n 1 tests/test_board.py -k "every_id_the_script or deploy_drawer_is_built or deploys_drawer"
```
