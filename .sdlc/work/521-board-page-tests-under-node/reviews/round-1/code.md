VERDICT: PASS

- PREEXISTING: scripts/board.html:1940: `paintDeploy()` writes to `$("d-needs")`, but the markup's id is `d-yours` (line 523), so clicking a deploy card throws. This is the same bug as the builder's D2 and the unticked line in `notes.md`, so file it once. The fix is that one word, plus removing the `xfail` on `test_the_deploy_drawer_is_built_by_h`.

## Notes

**Against the intent**
- All 11 `kept: outside the harness` tests and the 4 outside parts in 514's table now run the page's script under node. The text checks left beside them read CSS or static markup.
- There is one stand-in DOM. The section-cutting regexes that ran code are gone.
- `scripts/` is unchanged; the diff touches only the two test files.
- The page-wide HTML-sink scans still hold the no-`innerHTML` rule for the deploy builders, whose per-function check was removed.
- Until the bug is fixed, no passing test covers clicking a deploy card open or repainting its drawer on a poll. Only the strict `xfail` does.
- I agree with D1's default (carry the fix forward), given the intent says the page's behaviour doesn't change.
- The tests that moved from `portable` to `needs_node` no longer run in CI's Windows job. No other `needs_node` test is marked `portable` either, so this follows the existing convention.

**Nit**
- NIT: tests/test_board.py:6781: `raises=RuntimeError` accepts any node failure (a syntax error, or a different throw in the drawer), so the `xfail` can hide a second bug. Have it check that the error is the `replaceChildren` of null thrown in `paintDeploy` {tests S med}

**Done well**
- The stand-in DOM is grown from the page's own markup, so a missing id is `null`, as in a browser. That is how the renamed id surfaced after the source-text test had passed all along.
- The DOM refuses selectors it can't read rather than silently matching nothing.

**What I ran**
- `uv run --quiet --group dev pytest -q tests/test_board.py -p no:cacheprovider --runxfail -k "deploy_drawer or closing_a_deploys or attention_band or tab_cycles or render_key_holds or rebuild_puts_focus or live_regions or hidden_raw"`: 8 passed and 1 failed. The failure is the expected one, `TypeError: Cannot read properties of null (reading 'replaceChildren')`, in the deploy drawer test.
- I did not repeat the builder's mutations, since that means editing files.
- The gate record shows PASS with `Scope: round` (`./check.sh --round`). I did not run the gate.
- My first shell command exited 75 (the machine's slots stayed short); the retry ran.
