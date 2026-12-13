VERDICT: PASS

## Notes

- NIT: plugins/factory/scripts/evidence.py:625: the list of heredocs "it can't read" names only an unclosed one and a split on the opening line. A `<<\EOF` (which `HEREDOC_RE` doesn't match) or a newline between `<<` and its word also keeps the call whole, so adding "or a delimiter `HEREDOC_RE` doesn't match" would complete it {docs S low}

**Done well:** both docstrings were updated with the code. *Parts of a call* in the module docstring now says a heredoc is split around, with its body kept with the command that opens it. `command_parts()`'s docstring also says when a call stays whole. `<<<` is listed separately as a here-string, which matches the new `startswith("<<<")` branch.

**No doc made false:** none of the four named docs describes the heredoc or call-splitting rule. `plugins/factory/README.md:436` only names "a chain's parts" and points to `evidence.py`'s docstring, and that still holds. AGENTS.md likewise points to the docstring for the evidence rules. No new pointer is needed in any of them.

**What I read:**
- The change: `intent.md`, `build/round-1.md`, `build/round-1.gate.md` (PASS, `Scope: round`), `git status`, the full `git diff`, and the changed parts of `evidence.py`. It is Tier 1, so there is no `spec.md` or `plan.md`, and I found no `decisions.md`.
- Docs: I searched `AGENTS.md`, `README.md`, `docs/CONTRIBUTING.md`, `docs/REFERENCE.md` and `plugins/factory/README.md` for heredoc, evidence, citation, pipeline and pipefail terms, and read the matching passages in `REFERENCE.md` and the factory README. I also searched the factory's `agents` and `skills` folders for the pipefail, pipeline and here-string terms.
- `AGENTS.md` was also in my context. The only other `AGENTS.md` files are under `evals/fixtures/`, not above a changed path.
