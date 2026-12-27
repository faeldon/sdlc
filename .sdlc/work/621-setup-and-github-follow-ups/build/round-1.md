All three follow-ups are built and uncommitted. Every cited command passed again, each run on its own and unpiped, and the full `check` passed earlier with no edit after it.

**1. Setup's landing advice on a busy one-author repo (2026-12-27-3).**
- `land_facts()` now reads the base branch's commits page by page.
- It stops when a page comes back short (the 90 days have ended), when two authors have been seen, or at a cap of 10 pages (`LAND_PAGES`, 1,000 commits).
- `capped` is set only when it stops at that cap without seeing two authors. A one-author repo whose history fits under the cap now gets `local` recommended.
- Core passes `enough=LAND_TEAM`. The CONTRIBUTING.md interface line, the docstrings and `land_advice()`'s "full page" wording are updated.
- The fake `gh` now serves pages. The old test expected a full first page of 100 authors to be `capped`; it now says reading stops there, not capped.

**2. Setup offers to fix a refused base (2026-12-27-5).**
- Step 2 of `skills/setup/drafts.md` now asks for the base branch when `git.base_source` is `unset` or `refused: <why>`, saying the reason first.
- Step 3 always replaces a refused `[git] base` line with the answer, even when the answer is `main`; otherwise the line would still be refused.
- `readiness` had no base item, so I added a required `git.base` item: `missing` with the refusal text, `n/a` outside git, `ok` otherwise. A refused or undetectable base now makes setup's `complete` and `ready` false.

**3. A stopped post is resent (2026-12-26-50).**
- For verdicts, the rerun check now counts the post as landed only when the issue's newest member verdict has this call's verdict, ref and reason.
- For notes, it counts it as landed only when some member's notes comment for the entry has this call's text.
- I read the notes off the issues directly rather than through `view()`, because `view()` keeps the *first* notes comment, which would be the older one.

**Tests added**
- **Paging** (`tests/test_pull_request.py`):
  - stops after page 1 once two authors are seen;
  - a second author on page two;
  - one author over two pages, ending inside the window: 1 author, not capped, advice `local`;
  - one author past the cap: 10 reads and capped;
  - core passes `enough=LAND_TEAM`.
- **Setup** (`tests/test_readiness.py`):
  - a refused base and a repo with no `main` are each `missing` and required, and not complete;
  - a pin that Step 2 asks on both `unset` and `refused: <why>`.
- **Posting** (`tests/test_register_github.py`): one test each for a verdict and for notes, each stopping a run after `sending` with an older post already there, then rerunning twice. The new post goes up exactly once.

**Each requirement's broken run**
- Removed the "stop once enough authors are seen" condition: the stop-at-a-team and page-two tests went red (120 authors where 100 were expected; pages 1–3 where 1–2 were expected).
- Removed the "short page ends it" condition: the one-author-to-the-window's-end test went red (`capped` True).
- Made the cap return `capped` False: the past-the-cap test went red.
- Dropped `enough=LAND_TEAM` from core's call: the core test went red (0 ≠ 2).
- Replaced the readiness refusal with `None`: the refused-base test went red (`ok` ≠ `missing`).
- The Step 2 pin went red against the old wording before I changed it.
- Restored today's check for verdicts and for notes: both posting tests went red (nothing posted).
- Each was put back with Edit and rerun green.

**Named runs:**
- the 49 land-facts and advice tests passed;
- `test_readiness.py`: 39 passed;
- `test_readiness.py` plus `test_skills.py`: 703 passed;
- the 6 posting tests in `test_register_github.py` passed;
- `test_suite_shape.py`: 6 passed;
- the core test passed;
- ruff is clean.

**Fixed along the way**
- The first full check was red because one new test took two fixtures it never used; I dropped them.
- A bad Python `newline` argument emptied `docs/CONTRIBUTING.md` while I was editing it. I restored it with `git show HEAD:docs/CONTRIBUTING.md` and reapplied the one edit; its diff is only the `land_facts` line.

**Left in `notes.md`:** `view()` shows an entry's oldest notes, so `entries --notes` on an issues register shows the oldest notes once newer ones are posted. That reader is unchanged here.

The full check printed a warning that the gate mirror's GitHub Actions budget runs out around 2026-12-28. Raising it by about $54 would last until the month resets on 2027-01-01.

- DECISION: [default: spec] Should notes count as landed when any member's notes comment for the entry has this text, rather than only the newest? Going ahead with any.
  - OPTION: any matching comment — the same text never goes up twice; an identical older comment counts as landed, which changes nothing a reader sees
  - OPTION: newest only — matches the verdict check, but a rerun could post the text a second time if someone commented after it landed
  - WHY: unlike a verdict, where which one is newest decides the state, a repeated notes text adds nothing
- UNTESTABLE: none

## Evidence

```
$ uv run --group dev pytest -q tests/test_pull_request.py -k "land_facts or team_s_worth or land_advice or capped"
$ uv run --group dev pytest -q tests/test_readiness.py
$ uv run --group dev pytest -q tests/test_readiness.py tests/test_skills.py
$ uv run --group dev pytest -q tests/test_register_github.py -k "older or stopped"
$ uv run --group dev pytest -q tests/test_suite_shape.py
$ uv run --group dev pytest -q tests/test_pull_request.py -k "team_s_worth"
$ uv run --group dev ruff check scripts tests
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 621
```
