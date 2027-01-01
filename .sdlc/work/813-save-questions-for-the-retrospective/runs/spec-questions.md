
What changed in this revision:

- **R12 now follows your wording.** The plugin ships `stops-by-stage` (changes measured, stops, and minutes of response and away, from `stage`) and `bugs-past-review` (fixed, traced, reviewed and left unfixed, per severity, from `fixed_bug`, `review` and `finding`).
- **New tests and a check.** The tests pin each counting step and the null handling. A `checks.md` section keeps the bugs question's wording from claiming the finding was the bug.
- **The two dropped questions are recorded.** Findings by class and first gate pass by tier are under Alternatives rejected, with your reasons.
- **Verification now expects three entries** (the two shipped questions plus `code-review-trial`).

Open questions I answered:

- **Which questions the plugin ships:** your two, above (R12).
- **Where do questions live?** In `.sdlc/questions/*.sql` files for a repo, and `questions/*.sql` for the plugin (R1). This is the recommendation in both the intent and the notes, and I took it. The notes still list it as "recommended, not decided", so you can overturn it.
- **Copied in once, or read in place? And how does a repo turn one off?** Read in place, with a repo file of the same name replacing the plugin's; a repo file with no statement turns it off, and no config key is added (R1). This is also the notes' recommendation, not yet decided. A `[retro]` key listing the questions that are off is the alternative: easier to find, but one more key.
- **May a question read the failed output lines?** Not at first (R4). Also the notes' recommendation, not yet decided.
- **How does a question ask about the window?** Through `:window`, the exact names of the changes `retro` counts, plus `:since` and `:today` (R8). Dates alone go wrong where a retrospective counted only to an earlier commit (`sdlc.window_start()`).
- **Read from the base branch, or the main checkout?** The base branch's commit (R1), as the notes recommend. An uncommitted question never shows up in the report.

Left for you:

- **What counts as "a recorded review" in `bugs-past-review`.** I took it to mean a `review` row with `state` `file`, because only then are the findings there to read. A review recorded only by its `Sdlc-Findings` counts (`trailer`) holds no dispositions. So a bug from such a change stops at `traced`. The other reading counts `trailer` in `reviewed` too. That makes `left_unfixed` a lower bound over a larger `reviewed`.
- **Sums, not medians, in `stops-by-stage`.** SQLite has no median, and `measured` sits beside the sums so a reader can divide. If you want medians, the query gets longer and harder to read.
- **Stage order.** Stages are ordered by the first time the records list each one. That follows the `Close` commits' trailer order and names no stage in the query.
- **The limits.** 10 seconds a question and 20 rows a question are my choices. They are constants, not keys.
- **Cost.** Every retrospective now reads the records, rebuilding them when they're stale, even with `retro.test_times` unset. The alternative is shipping the plugin's questions off.

Notes, nits and gaps:

- **The nit on offer:** 2027-01-01-15 (S, perf, in `scripts/retro.py`, which this design edits) is taken in as R17. No other nit was on offer.
- **The notes haven't changed since the first draft**, and every decision in them is still covered:
  - "generic, with hooks": R1, R12 and R13;
  - name, line and query, committed, read from the base branch: R1;
  - the same guard and one reading: R4 and R9;
  - failed lines not readable by default: R4;
  - a failure says why and the retrospective carries on: R6;
  - nothing of this repo's in plugin code: R13;
  - the *Looked up* point: under *Contracts touched*.

  The notes and the intent don't contradict each other.
- **Unread:** seed 2027-01-01-3, which this change follows. It isn't in this checkout, because the register is on GitHub issues. R9 adds its own single reading per run. If 2027-01-01-3 lands first with a shared reading, R9 should use that instead. The notes name no image or file I couldn't read.
