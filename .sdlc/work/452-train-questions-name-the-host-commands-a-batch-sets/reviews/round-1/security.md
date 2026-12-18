VERDICT: PASS

- DECISION: [default: spec] Should `release.remote` count as a close key? Close's push goes to `cfg["release"]["remote"]`, read from the main checkout as close starts (`scripts/closing.py:1715`, `_push_plan()`), the same way it reads `git.push`. So a change that sets `release.remote` to another remote already configured on the host (an `upstream` beside a private `origin`, say) changes where every later close pushes the base branch, and no question names it. That falls short of the intent's "a landing's yes covers every command its closes run". Assuming yes: add `("release", "remote")` to `CLOSE_KEYS`, which R5's test already pins against `CONFIG_KEYS`.
  - OPTION: add `release.remote` to `CLOSE_KEYS` — one tuple, and it is named like `git.push`; the cost is that the signal list in the spec and README grows by one key
  - OPTION: leave the six keys as the spec lists them — no spec drift; a change can still move where a later close pushes without anyone being shown it, though only to a remote git already has (config can't add one)
  - WHY: it is the same kind of gap as `git.push` (where close's one git push goes), the fix is one line, and the pin already exists

## Notes

**Trust boundaries reviewed:** the main one is the change's own `.sdlc/config.toml`. A build agent or a model wrote it, so it is untrusted. It is now parsed and its values are rendered into the landing's WAIT question and shown text, and into autopilot's hold reasons. The second boundary is the base branch's config, which the new `base_cleanup()` reads for the question and autopilot's preview.

- **Medium: a rendered value can look different from what runs.** `_close_value()` (`plugins/factory/scripts/landing.py`) renders with `json.dumps(..., ensure_ascii=False)`, which the spec requires. That escapes control characters below U+0020 but leaves Unicode format and separator characters raw. I checked it: U+202E (right-to-left override) and U+2028 (line separator) both survive. A change could set `land_deploy = "make deploy {id}\u202e…"` so the `What a close runs` line reads differently in the dialog from the command close will run, or appears to break the line. The same applies to the raw `base_deploy()`/`base_cleanup()` text in the question, though that part predates this change. Exploiting it needs a hostile or confused build agent and would get past the code reviewers' reading of the diff. That makes it Medium, not High. **Fix:** escape characters in Unicode categories `Cf`, `Zl` and `Zp` (for example as `\uXXXX`) in `_close_value()`, and ideally in the two base commands where they enter the question.
- **Low: `git.base` is not a close key either.** Close's `trunk` and push branch come from the main checkout's `git.base`. Changing it moves which branch a later close merges into and pushes. `trunk_refusal()` probably stops that before anything runs, so it is not listed as a decision; worth a look if `release.remote` is added.
- **Low: the train's conflict resolver could still change the file after the question.** In a train, the resolver may resolve a conflict in `.sdlc/config.toml` after the yes, so what lands could differ from what the question showed. The spec accepted this ("reviewed again"), and I'm not raising it again.
- **Other directions checked, all fine:**
  - On failure, everything errs towards naming: a failed `git show` reads as empty (every key unset), and a missing merge base treats the base's tip as the fork.
  - A config that won't parse is still a signal, never an exclusion.
  - The short-circuit is on stripped text against the fork, so a whitespace-only diff names nothing.
  - `named` is a fresh list for each change in `cmd_land_check()`, so one change's keys can't leak into another's entry.
  - The new reader runs `git merge-base`, `git show` and one file read, and no host command. R8's marker-file test confirms the deploy and cleanup commands don't run during `land-check`.
  - `land --by auto` refuses a change with a `commands` signal through the existing `land_signals()` recheck.
  - `land_batch()` holds such a change before `train --begin`.
  - `base_cleanup()` turns on only for TOML `true`, as `sdlc.py`'s `BOOL_KEYS` reads it.
  - `load_config()` reads only `.sdlc/config.toml` (no local overlay file), so the reader can't miss a second source.
  - No new dependency (`tomllib` is in the standard library), and no secrets.
- **Done well:**
  - The change adds what is shown and held, and leaves untouched what close runs (448 R3 intact).
  - The signal is computed once and passed out through `named`, so the question and the signal can't disagree.
  - `CLOSE_KEYS` is pinned against `sdlc.py`'s names.
- **What I ran:**
  - Read `intent.md`, `spec.md`, `decisions.md` and the script diffs.
  - Read `build/round-1.gate.md`: PASS, round scope, exit 0.
  - Checked how `scripts/closing.py` reads its config (`_push_plan()`, `_config_at()`, `load_config()`).
  - Ran the change's new tests (15 passed):
    `uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_land.py tests/test_autopilot.py tests/test_modules.py tests/test_deploy.py -k "close_key or base_changed or unparsable or cleanup or names_the_deploy or holds_a_change_that_sets or every_signal_has_a_kind or rerun_with_no_pending"`
  - Confirmed with `python3 -c 'import json;print(json.dumps("a\u202eb\u2028c", ensure_ascii=False).encode("unicode_escape"))'` that U+202E and U+2028 come through `json.dumps` raw.
- NIT: plugins/factory/scripts/landing.py:956: `_close_value()` lets Unicode format and separator characters through into the WAIT's text; escape categories Cf, Zl and Zp {robustness S med}
