
Resolved from the code:
1. **Can the tree rule answer for every untracked file the snapshot rule answers for?** Not quite as it stands, and the spec closes each gap:
   - A set-aside round's file (A): no tree rule reads aside rounds today, so R5 extends it to `ASIDE-TREE:`.
   - Files from a round with no `DONE-TREE:` (D): the snapshot rule's one check moves into the module for those records alone (R7).
   - A file there before a round opened (C): this needs the ask's `UNTRACKED:` list, which the module keeps (R6).
   - Where the two rules disagree (B, E, F), the spec picks an answer for each. None of them lets an edit land unnamed.
2. **Should paired rounds be compared by what each made once it ended?** Yes, for a round recorded done (R11). A round whose verdicts say done but whose end isn't recorded is still running, so its build is the worktree, which is the intent's exception.
3. **Does `_round_diffs()` move?** No. It carries a round's content and decides no owner. It stays in `train.py`, and R13's list names it with that reason.

Left for you:
- **Case F** (a stop record with a `STOP-TREE:` and no snapshot). The draft lets the file land, named unreviewed, because the stop tree proves what the round changed. Refusing it instead would match 752's test as written, but the module would then check a snapshot for every stopped round, which keeps part of the rule it is meant to remove.
- **Case C on a put-back.** A file that was there before a round opened, which the round then edited, is refused from now on. Today it lands with the round, named unreviewed. This is stricter, and it matches 733. Say if you'd rather it kept landing there.
- **The module's name**, `round_edits.py`. Any name works as long as the README, `CONTRIBUTING.md` and `[review] sensitive` all use it.
- **Where the seed and the intent disagree.** The seed's entry says to move `_patch_item()`; the intent only lists it among the files that change. The draft keeps it in `landing.py` (see Alternatives rejected), so the intent's reading wins.
- **Nits.** The prompt offered none and the intent names none, so none is taken in and the Requirements carry no `Nits taken in:` line.
- **Design notes.** The prompt named none, so none were read.
