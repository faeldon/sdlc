
Resolved:
- **Where the given id is remembered:** in `sdlc-register-sends.json`, as `given:<change>:<old id>`, written before the first write, as the intent recommends. I added a text match for when there's no record (R5), because `register_file.plan_text()` already reads an entry filed word for word as `skipped`, and the plan's `before` is already read, so it costs nothing. You can cut it. Without it, a change finished on another clone after a stop files a second copy.
- **Finishing on another machine:** the text fallback covers it while the entry stands as filed. If someone edits or retires it on GitHub between the stop and the rerun on the other clone, that rerun files it again. I accepted that as the remaining gap. Whether that is acceptable is your call.
- **A local close with a file register:** yes, it gets the rename. The same `_branch_register_plan()` covers it as written, and it needs no record because the `Close` commit is the write (R2).
- **Reporting the backend's same-moment rename:** yes, alike, with the two composed (R9).

Left for you:
- **R11's `Filed … as …` line:** removing it from a PR or direct `Close` on issues is a fix (it can name the wrong id). Adding it to the local close's `Close` commit is for consistency only and wasn't asked. Keep or cut.
- **R6 refuses rather than re-renames** a recorded id someone took since, in a rare window (see *Alternatives rejected*). That leaves a hand fix in that case only.
- **Order with 737:** if this lands first, a same-moment rename stopped part way is refused by R6 until 737 lands, rather than filed a third time. Landing 737 first avoids that window.
- **Nits:** none were offered with the prompt and the intent names none, so none are taken in. 2026-12-30-50 is an idea, retired through `idea:`, and R12 covers it.
- **Design notes:** none were named, so none were read.
