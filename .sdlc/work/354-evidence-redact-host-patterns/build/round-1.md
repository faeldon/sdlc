A host can now list regular expressions under `[evidence] redact` in the base branch's `.sdlc/factory.toml`. Every match is written as `<redacted>` in each evidence record the factory writes from then on. The targeted tests pass, but I did not finish a full-suite run: mine was still in its first few percent when I stopped it to free the gate slot. The script's own gate will cover that.

I wrote `plan.md` first. This is Tier 1, but the change touches more than a couple of files.

**Slices built**
1. **Config** (`factory.py`): `[evidence]` is now a known table, read from the base branch only, like `[land]`, `[ui]` and `gate_jobs`. A bad entry becomes a warning that names it in `config` and `start`, and is left out; the good entries are kept, so a bad one never stops a run part way. Bad means a pattern that won't compile, one that matches the empty string (it would put `<redacted>` in every gap), or a value that isn't a list of strings. If a change's own `factory.toml` sets `[evidence]` differently, that is ignored with a "read from the base branch" warning. `evidence_redact(root)` is the one function that hands out the compiled patterns.
2. **Record** (`evidence.py`): `_redacted()` and `redacted_calls()` now take the host's patterns and apply them after `SECRET_SHAPES`. `write_evidence_record()` passes them in, so the command, the output and the "why" are all redacted before the record is vouched for and written.
3. **Judge**: `evidence_problems()` redacts each citation with the same patterns before matching it to the record. `replaced_digest()` does the same, so the copied-reply check still matches. Applying the credential shapes twice changes nothing, so existing keys and digests are unchanged.
4. **Docs**: the factory README's *Configuration* section has the new table and the base-branch rule, and the `evidence.py` docstring describes the redaction. `docs/REFERENCE.md` doesn't list `factory.toml`'s keys (only `[park]`), so I left it alone.

**Tests added** (in `tests/test_evidence_record.py`). Each new test failed first for the expected reason (no `[evidence]` key, and the record held `WIDGET-42`), then passed:
- `test_the_host_patterns_are_the_base_branchs`: unset is empty; the base branch's list is used; a bad pattern and an empty-matching one are warned about by name and left out; a change's own setting is ignored with a warning; bad table shapes warn.
- `test_a_host_pattern_is_redacted_from_the_record`: an `agent` run's record holds no match in its command, output or why. The reply citing the command as it ran, pattern and all, has no problems in `evidence_problems()`, and `replaced_digest()` gives the judge's digest.
- `test_no_host_pattern_leaves_the_record_as_it_was`: with nothing set, the record is unchanged.

**Runs**
- The three new tests: 3 passed.
- The seven related files (evidence, agent, modules, config, factory docs, feature map): 448 passed. On the first run `test_evidence_reaches_only_its_named_factory_names` failed, because that test pins which `factory` names `evidence.py` may reach. I added `evidence_redact` to its `EVIDENCE_REACHES` list in `tests/test_modules.py`, and recorded that in `plan.md`.
- The module-boundary tests on their own (`test_modules.py -k evidence`): 10 passed. I reran it as its own call, since the earlier run was chained after an edit.
- `ruff check` and `ruff format --check` are clean.

**`notes.md`**: one unticked follow-up. The reply itself (`build/round-N.md`) still holds the citation unredacted.

- DECISION: [default] Redact only evidence records, not the filed replies that cite the same command? Going ahead with records only, as the Approach says.
  - OPTION: records only — matches the intent; a reply can be edited by hand, unlike the vouched record; a reply holding the pattern can still turn a host's check red until someone edits it
  - OPTION: also redact filed replies (through `_defused()` in `_placeholders()`, with `forbidden_lines()` naming the host's matches) — closes the gap for good; touches every record the factory files and the copies core pins
  - WHY: the intent's problem is the record that can't be fixed by hand, and its outcome expects a reply to cite the pattern
- DECISION: [default] Let `evidence.py` ask `factory.evidence_redact(root)` itself, rather than have every `evidence_problems()` caller pass the patterns in? Going ahead with the one reader, and `EVIDENCE_REACHES` gains that name.
  - OPTION: one reader asked from inside `evidence.py` — the record and the judge can never disagree; the module-boundary list grows by one name, and `evidence.py` still reads no config itself
  - OPTION: callers pass the patterns — `evidence.py`'s reach stays as it was; four call sites, and a missed one would silently disagree with the record
  - WHY: the intent says the record and the match must never disagree

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_evidence_record.py -k "host_pattern or no_host_pattern"
$ uv run --group dev pytest -q -n 4 tests/test_evidence_record.py tests/test_evidence.py tests/test_factory_agent.py tests/test_modules.py tests/test_config_resolution.py tests/test_factory_docs.py tests/test_feature_map.py
$ uv run --group dev pytest -q tests/test_modules.py -k evidence
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .

I fixed both tests the round-1 gate failed on, and the three affected test files now pass (279 passed). I didn't run the full suite again; the gate will run it.

**What failed and the fixes**
1. **`test_factory_loop.py::test_config_defaults_and_its_warnings`** compares `load_config()`'s whole result, which now also holds `"evidence": {"redact": []}`. I added that entry to the expected dict.
2. **`test_round_tests.py::test_the_selection_on_this_repo_is_bounded[_resolve_trunk-38]`** picked 39 test files against a cap of 38. The extra one was `tests/test_evidence_record.py`. The new config test there called `load_config()`, `evidence_redact()` and `_evidence_table()`, which all lead to `_base()` and on to `_resolve_trunk`, so the file joined that selection.
   - I moved `test_the_host_patterns_are_the_base_branchs` to `tests/test_factory_loop.py`, next to the existing config test. That file was already in the selection.
   - In `test_a_host_pattern_is_redacted_from_the_record`, I now compile `HOST_PATTERN` in the test instead of asking `factory.evidence_redact()`.
   - The helper was renamed `base_redacts` and is imported with `HOST_PATTERN` from `test_evidence_record.py`.
   - I compared the selection against a checkout of `HEAD`: it now picks exactly the same files as the base, without raising the cap.

**Runs**
- `test_factory_loop.py`, `test_evidence_record.py` and `test_round_tests.py` together: 279 passed.
- `ruff check` and `ruff format --check` are clean.

**`plan.md`**: the Tests section now says the config test lives in `test_factory_loop.py`, and why.

**`notes.md`**: unchanged.

No new decisions this round.

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_factory_loop.py tests/test_evidence_record.py tests/test_round_tests.py
$ uv run --group dev ruff check . && uv run --group dev ruff format --check .
