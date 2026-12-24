VERDICT: PASS

Every Outcome in `intent.md` that this change can meet now is in the diff:

| Outcome | What the diff does | `checks.md` check |
|---|---|---|
| Principles and bet | `.sdlc/PRODUCT.md` has `## Principles` right after `## Problem`, with all four principles, and the new bet | "The product doc holds the four principles and their bet" |
| `- O<n>.` lines unchanged | The diff doesn't touch the Outcomes section | "Every outcome line is unchanged" |
| Design rule | `## Design rule` sits outside `## Architecture` and points at the Principles; the map test passes | "AGENTS.md points at the principles from its own section" |
| Review class | `.sdlc/REVIEW.md` has one class under `## Pass 3 — Cost and simplification`; the answers-only tests pass | "The review's cost pass holds the class" |
| `proposed: [I1]` | It's in the intent's frontmatter (D1, an open default) | "The intent names the proposed intent it opens" |

The next retrospective scoring I1 as done can only be seen later. The diff changes no code and comes near no invariant beyond those tests.

## Notes

- NIT: AGENTS.md:48: the rule says the Principles "are said there alone", then repeats the fourth one almost word for word. The intent's Approach asks for that sentence, so keeping it is defensible; dropping "they are said there alone" would remove the contradiction {docs S low}

**Done well:** the rule and the review class both point to one section for the principles. The rule stays out of `## Architecture`, which is at its line cap. The class gives concrete examples of how the fault shows in this repo, and says what clears it.

**What I ran and read:**
- `git status`, `git diff` and `git log --oneline -3`, plus reads of the change folder, `.sdlc/REVIEW.md` and `guide/review.md`.
- `uv run --group dev pytest -q -n "${SDLC_CPUS:-2}" tests/test_defaults.py tests/test_feature_map.py::test_agents_md_fits_100_columns tests/test_feature_map.py::test_agents_md_architecture_stays_a_map`: 131 passed.
- `uv run --quiet --script scripts/sdlc.py drift`: the end of its output lists `## Principles` under this repo's own sections.
- The gate record (`Scope: round`, `./check.sh --round`) is PASS. The last 80 lines it keeps don't show a test count.
- I read the `checks.md` sections and didn't run them.
