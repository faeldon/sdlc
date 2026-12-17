
Resolved:
- Read a missing `serves:` line as `none` everywhere, or have the question say it's missing? The design reads it as "serving no outcome" at the question, in `status`, in `vet` and on the board. The question already says that (`factory.py` passes `meta.get("serves") or ""` to `serving_clause()`), so only `sdlc.py`'s `serves_errors()` changes. `retro` is the exception on purpose: it keeps a missing line in `unlinked`, apart from `none`. That reads a host's history more truly, since folding it in would count every change from before the product doc as a deliberate "serves nothing" and group it by theme in `_none_themes()`.
- Does the intent or build skill still need to require the line? Neither does today. `skills/intent/SKILL.md` lines 142-151 and the factory build skill's S2 only propose it. Only `skills/setup/SKILL.md` Step 6 and `skills/setup/drafts.md` line 185 call it required, and R7 fixes both.
- The "key a host can set today": there is no `ids` or `ids_from` config key. `ids_from` is a computed output of `ids_mode()`, set by `archive.target` alone, so the refusal names `[archive] target`.
- Nits: I took in 2026-12-15-1 (R9). The intent's Problem names it, it costs S, and the design edits its path. The prompt offered no other nits.

Left for the person:
- Wording of the refusal: I proposed ``Keep `[archive] target` off "github" until those changes are closed`` and changed "archived" to "closed", because under `target = "none"` close removes a folder rather than archiving it. Keep "archived" if you prefer the old word.
- Should the build question add anything for a missing line, such as "serving no outcome (no `serves:` line)"? Leaving it as it is keeps the question and `status` saying the same thing. Adding the note would tell you before the yes that `retro` will list the change as `unlinked` rather than `none`.
