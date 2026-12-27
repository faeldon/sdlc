I built both checks, and the full gate is green on the final tree. I reran each cited command on its own, with no pipe after it.

**What changed**
- **`git.base`:** `_resolve_trunk()` now refuses a set value that starts with `-`, or that `git check-ref-format --branch` doesn't give back unchanged. That second rule also refuses `@{-1}`, which git would turn into whatever branch was checked out before. A refused value becomes `(None, "refused: <why>")` and is never swapped for the detected `main`, as the intent recommends. The name check runs at most once per name and is cached in a new `_BASE_NAMES`; `_TRUNKS` is unchanged.
- **The refusal message:** `trunk_refusal()` now says `git.base '<value>' <why>; set [git] base in .sdlc/config.toml to a branch's name`. `config` lists that as a warning, and `status` lists it as a problem.
- **Other callers:** eight calls to `trunk_refusal()` passed no source, so they would have shown the "no base branch" message instead. They now pass `base_source`: in `sdlc.py`, config's warning, status, the gate and release's two; in `retro.py`, two; in `closing.py`, `pr-check`. The one in `_tune_figures` still runs only when there are no changes.
- **Spike:** `_spike_state()` now treats a `base` that isn't a full lowercase hex object id (40 or 64 characters) as no state. `--begin` then starts over on the base branch's tip, and `--end`, `--question` and `--check` refuse with "no spike". Neither the resume nor the drop ever hands the value to git.
- **Docs and test helpers:** `docs/REFERENCE.md`'s *The base branch* now names the `refused: <why>` source and that a refused value is never replaced. `tests/in_process.py` resets `_BASE_NAMES`; the first full gate went red on `test_every_module_cache_is_reset_or_named` until I added it.

**Tests added**
- `test_a_base_git_would_misread_is_refused`, with three values: `--output=<path>`, `bad..name` and `@{-1}`. Each must leave the base unresolved, give the refusal from `config` and `status`, and leave no file written. Before the fix, `status` wrote the `--output` file.
- `test_a_base_name_is_checked_once`: three resolutions make one `check-ref-format` call.
- `test_a_spike_state_whose_base_isnt_an_object_id_reads_as_none`: an option, a short id, upper case, a trailing newline, a branch name and an empty string all read as none, and the id `--begin` wrote still reads.
- `test_a_spike_resumes_on_its_tip_not_an_edited_base`: before the fix, `git worktree add` refused and `--begin` exited 1. `--output` isn't one of `worktree add`'s options, so this path never wrote a file even before the fix; the test fails on the exit code instead.
- `test_a_spike_end_never_hands_git_an_edited_base`: before the fix, `git log` wrote the `--output` file.

**Broken runs (each test fails if its code is reverted)**
- Disabling the leading-`-` check: the `--output` case went red on its `begins with '-'` assertion.
- Accepting any name `check-ref-format` doesn't reject (`is None` instead of `!= name`): the `@{-1}` case went red on `assert '@{-1}' is None`. On my first try it stayed green, because the scratch repo had no previous branch for `@{-1}` to name. The test now checks out a branch first.
- Skipping the per-name cache (`if True:`): the once-per-name test went red with two extra calls.
- Disabling the object-id check (`... or True`): all three spike tests went red on their assertions.

Every change was put back with Edit. Both test files pass (102 tests), and so does the module-cache test (1).

**Docs searched:** `git grep` for `git.base` and `[git] base` in `README.md` and `docs/REFERENCE.md`. Only *The base branch* lists `base_source`'s values, and it is updated. The spike's state file is described only in the factory README's file tree, which needs no change.

**Notes and decisions**
- `notes.md` has one open item: `/sdlc:setup` asks for `git.base` only when it is `unset`, so it doesn't offer to fix a refused one.
- No `- DECISION:` lines. The intent's open question (refuse an invalid base, or fall back to detection) is settled by the Approach, which says refuse.
- `- UNTESTABLE: none`
- No `- SKIP REVIEW:` lines: the diff changes behaviour in core and in the factory.

On the earlier full run, the remote gate warned that the gate mirror's Actions budget runs out on 2026-12-28, before the month resets; raising it by $54 would carry it there.

## Evidence

```
$ uv run --group dev pytest -q -n 4 tests/test_config_resolution.py tests/test_factory_spike.py
$ uv run --group dev pytest -q tests/test_land.py::test_every_module_cache_is_reset_or_named
$ git grep -n "git.base\b\|\[git\] base" -- docs/REFERENCE.md README.md
$ git grep -n "state.json" -- plugins/factory/README.md plugins/factory/skills/spike docs
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 618 > /tmp/618-check.log 2>&1
```
