
**For you to decide**

1. **The factory's own reads of `inbox.md`.** The intent says nothing but the file backend reads the register's bytes. This spec meets that for `scripts/` and the skills, but not for `factory.py` and `autopilot.py`, which read the file directly in a few places (open nits, open bugs, a seed's entry, the register's ids).
   - **Leave them for 2026-12-24-18 (drafted):** this change stays out of autopilot, but that one must edit the factory as well as add a backend.
   - **Move them now:** the constraint is met in full, at the cost of a larger change, a process per read, and edits to autopilot.
2. **The questions still say `.sdlc/work/inbox.md`.** The intent asks for the same WAIT questions, and also for a GitHub backend that needs no skill edit. Those conflict, because an issue isn't filed in `inbox.md`. I kept the questions, so 2026-12-24-18 will have to reword them.

**Please check these: they go slightly past "no behaviour change"**

- **New refusals.** Text that wouldn't read back whole is refused (R5), which replaces the rule about lines starting with `#` or `Word:`. Someone else's uncommitted register edit is refused too (R7). A retrospective's seeds now pass the same entry checks as an idea's.
- **Filing by id from a worktree is removed (R16).** Only the skills used it, and `--from` replaces it.
- **`/sdlc:idea --themes` works from a worktree**, because the reason it stopped there is gone.
- **Close removes an entry whole** when it holds a fenced `## ` example. Today it leaves the tail behind.
- **Two commands' worth of change, not one:** `inbox-commit` is widened, and a read-only `entries` is added so the skills needn't open the file. `/sdlc:intent` uses it too, though the intent names only four skills.

**The intent's open questions, resolved**

- **New command or widened?** Widened: `inbox-commit --from <file>`. One committer, as the notes ask.
- **What file shape?** One file per run, in the shape a change's `entries.md` already has, plus `Update` and `Set` lines.
- **Do `--themes` and the re-rank go through as one batch?** Yes, both use the same file. `--themes` is one `inbox-commit`. The re-rank goes through `retro-commit --from`, because it lands inside the `Retrospective` commit.
- **Where does the interface live?** In a module loaded by path, `scripts/register_file.py`, chosen in one function, so the GitHub backend is a sibling file.

**Nits**

- Taken: 2026-12-24-11 (cost S, `docs/REFERENCE.md`, in the section this change rewrites). I widened it to the same false sentence in the bug and intent skills.
- Left: none were offered beyond it.

**Design notes**

- Every decision in them is in the spec. The turned-down register designs are under *Alternatives rejected*.
- Not taken here: making GitHub issues required where `[git] land = "pr"`, and designing for a solo repo that turns on pull requests later. Both belong to 2026-12-24-18 and 2026-12-24-21. This change only leaves room for them.
- The notes name no image or file, so nothing is unread.
