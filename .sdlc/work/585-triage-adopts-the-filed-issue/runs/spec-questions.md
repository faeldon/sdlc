
Open questions resolved:
- **How an adopted issue carries the seed's marker:** from the entry comment's marker (R4), as recommended. The filer's body is never edited for it, and `view()` falls back to the comment only where the body holds no seed marker.
- **How the filer's text survives `sync`:** `adopt()` puts `<!-- sdlc:filed -->` above the filer's body, and `sync` and close's `archive` replace only the text above it (R7, R8). A dropped change gives the body back exactly as filed (R9).
- **Does the register read the filer's body or comments:** no. Only a member's entry comment is read (R4). The author's answers come back only through triage's `replied`.
- **The `triaged` label on an adopted issue:** not added (R5). The seed label already keeps it out of intake, and leaving `triaged` off also keeps it out of `dangling` and both withdraw paths.
- **Does "grills" mean more than `needs-info`:** no. `needs-info` is unchanged, and grilling at take-up stays with seed 2026-12-23-13.
- **The intent's Problem says `mark-triaged` sets the new issue as the filed issue's parent.** The code says otherwise: `recorded_issues()` gives the first issue on an `Issue:` line no parent (`"parent": first if k else None`) and only names the holder in its comment. Only later issues on the line get a parent. This doesn't change the design.

Left for the person:
1. **Scope beyond the intent's Affected list.** R10 and R11 touch `open-seed`, autopilot's `opened_intent()`, `preflight`'s `closes` part and `landing.py`. Without them, a change taken from an adopted seed would fail `vet` (`closes:` naming its own issue), and the landing would lose its `issue` signal. Keep them in this change (recommended), or narrow the change to the smaller alternative below.
2. **The smaller alternative.** Adopt at triage, but let a change open its own issue and keep the filer's on `closes:`. That drops R7 to R11 and R13 and keeps ship's per-issue question. It goes against the Outcome's "takes the filer's issue as its own", so it is the person's call.
3. **Ship's per-issue question.** With the filer's issue as the change's own, ship can't take it off `closes:`, and the filer's issue closes when the change lands, as a plugin-opened seed's does today. Recommended: no ship question; R11's landing signal keeps a person in the loop for the factory. The other choice adds an own-issue line to `closes.md`, and a "didn't resolve" answer would need a new path.
4. **The title.** R13 keeps the filer's title and never retitles an adopted issue. The other choice retitles it as any change's issue, which GitHub's timeline would still show. That is simpler but rewrites the filer's words.
5. **Adopting on every write path.** The design adopts wherever an idea or bug with an `Issue:` line is filed, so close's `Split from` seeds adopt their issue too. A triage-only rule needs a flag through `inbox-commit`.
6. **Accepted limits.** A filer who deletes the `<!-- sdlc:filed -->` line gets their body rewritten whole at the next `sync`, though GitHub keeps the history. An edit racing a `sync` can be lost. Confirm these are acceptable, or ask for a guard; one option is refusing a body edit when the change's `idea:` entry names the change's own issue and the mark is gone.
7. **Nits.** None were offered and none were taken.
