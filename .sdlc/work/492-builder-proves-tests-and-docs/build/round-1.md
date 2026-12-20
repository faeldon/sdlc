I've added both steps to the builder's prompt and pinned them with three acceptance checks. The checks fail without the new text and pass with it, and the existing prompt tests on `builder.md` still pass.

**What changed** (Tier 1, so no `plan.md`; the change touches two files plus `checks.md`):
- **`plugins/factory/agents/builder.md`**:
  - **Prove it can fail** is now step 3 of the slice loop, after Green, and Refactor becomes step 4. For each new requirement the builder breaks the code its test covers with a small Edit and sees the test fail on its assertion, not on an import or a missing name. It then puts the code back with Edit (never `sed -i`, `git stash` or `git checkout`) and runs the test green again. Only the green run is cited in `## Evidence`, because a cited command whose last run failed stops the run. The report gives one line per requirement in prose. A requirement proved by `checks.md`, or marked `- UNTESTABLE:`, needs no broken run.
  - **The lists your docs restate** now opens *What you return*. For every count or list the diff changes, the builder runs `git grep -n` over the docs the prompt names, `README.md`, `docs/` and the touched modules' docstrings, brings each match in line, and cites the search. A search that should find nothing left is cited negated (`! git grep …`).
  - The report paragraph now asks for each requirement's broken run, and *Rework rounds* says both steps apply to tests a kept change adds or rewrites.
- **`plugins/factory/README.md`**: a new bullet, **Proved before it is handed back.**, names both steps.

**The intent's three open questions, settled:**
- **When the proof runs:** once per slice, after Green.
- **Where the pin lives:** in `checks.md`, because the process doc's *Acceptance* rule covers something only a deliberate revert could break.
- **Which docs get searched:** the prompt names them.

**Proving the checks can fail:** `sdlc.py accept 492` exited 1 on all three checks before I edited the prompt or the README, and exits 0 after. The last run is the green one.

**Docs restating a count:** the slice loop went from three steps to four, and the search found no doc that restates the count or the old Red/Green/Refactor list. The only match was the new text in `builder.md`.

Nothing went into `notes.md`, and I raised no decisions.

- UNTESTABLE: none

## Evidence

```
$ uv run --quiet --script scripts/sdlc.py accept 492
$ git grep -n -i -E "(three|3) steps|red, green|red/green|Red\. .*Green" -- README.md docs plugins/factory/README.md plugins/factory/agents plugins/factory/skills AGENTS.md
$ uv run --group dev pytest -q -n 1 tests/test_factory_docs.py tests/test_factory_depth.py tests/test_defaults.py tests/test_nothing_local.py -k "builder or prompt or finding or direction or owing or depth or nothing or local"
$ uv run --group dev pytest -q -n 1 tests/test_skills.py tests/test_evidence_record.py tests/test_factory_loop.py tests/test_factory_decisions.py -k "builder or prompt or agent_file or agents"
```
