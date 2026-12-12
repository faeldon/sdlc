DECISION: ESCALATE

**Why**
The three rounds ran out with one kept code change still open: the listing reader can still drop a test that the diff can affect, which the intent forbids. The build also pins R12's cap at 27 where the approved spec says at most 20, and only you can accept that. The other four reviewers passed round 3, and the round gate is recorded green.

**Open items**
- code (round 3, C1 / F20): `.sdlc/round-tests.py` `_arguments()` leaves the caller's local names unresolved when a passed expression is more than a bare name, so `lists()` misses a test that lists a changed folder. No test in the repo has this shape today, according to the reviewer.

**Decisions to confirm**
- ESCALATED: D1: R12's cap is an approved requirement that the build relaxes. D1's figure of 22 is out of date, since `plan.md` (Round 1) and the pinned `PROSE_CAP` both say 27, so answer it together with D2.
- ESCALATED: D2: the spec says at most 20 and the build picks 27, and neither the spec nor any round accepts the looser figure.
  - OPTION: pin the cap at 27 — each extra file has a reason (R9's readers, plus source readers through a listing added in round 1); it misses the spec's 20, and the real pick is 28 because the cap leaves out `test_round_tests.py`
  - OPTION: narrow the docstring and source readers to reach 20 — meets R12 as written, but it needs a new guess about which script a test reads, and a wrong guess drops a real test
  - OPTION: replace the fixed cap with "fewer than the same definition changed as code" (35 on this checkout) — survives new tests and further widening, but promises less than the spec did
  - WHY: the measured count came out above 20, and the round 1 fixes that stopped tests being dropped raised it from 22 to 27

**Other reasons to escalate**
- ESCALATED: look: `.sdlc/round-tests.py: _arguments()` — an important correctness finding is still open. `_f(base / "ship")` or `_f(r / "skills" / "ship")`, with a local `base` or `r`, reads as a scratch folder, so a listing test is silently left out of the round.

## Reconsider the approach
R3 treats a folder the selector can't read as scratch, so every Python shape its hand-written reader doesn't follow silently drops a test, and the spec's rule should change rather than gaining one more shape in the code.

What kept coming back:
- **Round 1:** a helper's parameter, a partly unread join, a tuple of folders, a loop over `iterdir()`, and source readers that go through a listing.
- **Round 2:** a caller's local or loop variable passed to a helper.
- **Round 3:** the same local inside a larger expression.

Each fix handled the shapes named and left the next one open.

**Next step I'd take:** rewrite R3 so that only a folder traced to `tmp_path`, `tmp_path_factory` or `tempfile` counts as scratch. Any other unreadable folder would match any depth in the checkout, filtered by the listing's pattern. That follows the intent's "widen on doubt" rule. Then re-measure R4 and R12 before answering D2, because both figures may rise. If the rise is too large, the smaller course is to fix C1 by hand, ship, and accept that shapes no test uses today may still be missed.

A miss here can't reach `main`, because the landing's gate still runs the whole suite. It costs a landing round.

**For the person at ship**
- Look first at `_arguments()`, `_folders()` and `_exact()` in `.sdlc/round-tests.py`.
- The build reads a helper's parameter as what its callers pass, and an unread folder part as `**`. R3's text says a folder built on a parameter or an unread value is scratch. `plan.md` (Round 1) explains the difference, and it only widens the selection.
- `lists()` re-parses every test file for each changed path. A reviewer timed `select()` at 9s for one doc path and 33s for six, on a machine of unknown load.
- No published interface is touched.

- IMPACT: none — only this repo's own round gate and its tests change, and nothing a host receives.

**Undone items**
- UNDONE: `plugins/factory/README.md` still picks 53 of 74 test files: its file name, `README.md`, is also the core README's, which many tests name. R1 drops the `factory` folder word as the spec asks, but the file-name needle stays. A file name shared across folders could match on its path below the top level instead (`factory/README.md`); out of this change's scope. → seed: Round selector matches a shared file name by its path
- UNDONE: A parameter is read as what calls in the same module pass it (round 1), but not across modules: a function in a `tests/` helper taking a path reads nothing for its callers in a test file. Rule (e)'s `_starts()` still reads no parameter at all; reading them with `_arguments()` would widen it the same way. → seed: Round selector reads parameters across modules and in rule (e)
- UNDONE: code: [correctness] .sdlc/round-tests.py:618: the kept local-variable fix works only when the passed value, and each value it resolves to, is a bare name. A larger expression is handed to the helper's scope with the caller's locals unresolved, so the folder still reads as scratch. With `def _f(d): d.glob("*.md")`, `lists()` returns False for `skills/ship/SKILL.md` in these cases: `skills = ROOT / "skills"; for d in skills.iterdir(): _f(d)`; `base = ROOT / "skills"; d = base / "ship"; _f(d)`; `base = ROOT / "skills"; _f(base / "ship")`; and `r = ROOT; _f(r / "skills" / "ship")`. The same loop with `d.glob` written inline returns True. This drops a test the diff can affect, against R3, although no test in this repo has the shape today. Fix: for every name a passed expression reads (not only when the expression is that name), resolve the caller's `_assigned()` values or passed parameter, recursively and guarded by `seen`, and make them readable where the callee evaluates the expression (adding to the values, so it only widens). Add the loop-over-a-local case and one local-inside-an-expression case to `WIDE_LISTERS`. → seed: Round selector treats an unreadable listed folder as the checkout, not scratch
