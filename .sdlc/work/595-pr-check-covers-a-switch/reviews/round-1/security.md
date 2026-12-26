VERDICT: PASS

## Notes

I found no security problem. The change adds two read-only lines to `pr-check` and does not change how input is checked, who can do what, secrets, dependencies or anything that deletes.

**Trust boundaries and STRIDE:**
- **GitHub's newest issue number.** It comes through the existing `next_guess()` (`scripts/trackers/github.py:674`), which reads one number using `gh api … --jq '.[0].number // 0'`. `int()` parses it, and anything that isn't a number gives `None`, which shows as `unknown`. The value only reaches an `int` comparison and an f-string in JSON output. Nothing passes it to a shell, a path or a template.
  - Tampering: a hostile or mistaken response can only change what the line says.
  - Spoofing: it cannot be faked to `met` when GitHub can't be read, because `None` and `unread` both give `unknown`. That meets the "never guessed met" rule.
  - Information disclosure: nothing new is sent. The call uses the existing `gh` session through the tracker, so core still never calls `gh` itself.
- **Local history.** `_history_highest` (`git log --all` subjects), `_highest`, `_worktree_highest` and `read_last_id` are existing readers. Each change number is pulled out with a fixed regex and turned into an `int`, so no shell or path is built from it.
- **Config.** `cfg["register"]["backend"]` is compared with `"issues"`. A bad value hits `backend_problem()` and shows as `unmet` with its reason, not a crash.
- **Repudiation and elevation of privilege:** none. `pr-check` writes nothing, which the test checks through refs, status and `prs` before and after. It is still outside `READ_ONLY`, and this change adds no write or push.

**Low / Info:**
- **Info:** `_history_highest` reads `--all`, so remote-tracking refs count. If a fetched branch has a commit subject like `Close 99999-x`, the `numbers above history` line would tell the person to "open and close" a very large number of issues. This is only advice: `pr-check` files nothing, and a person reads it before acting. A bound or a sanity cap on `short` could be added later if this ever happens, but it is not a risk.
- **Info:** the REFERENCE.md *Its limits* bullet about commits only the local base branch has was removed. That is right for the register path, because the new `register` prerequisite now blocks a file register under `land = "pr"`. This is a docs-accuracy point, not a security one, and belongs to the docs reviewer.

**What's done well:** the `unknown` state is real. Both a failed read (`FAKE_GH_FAIL`) and having no tracker that opens pull requests are tested as `unknown`, so neither passes as `met`. The way on tells the person what to do and the plugin never pads GitHub's numbering itself, which keeps `pr-check` free of side effects on GitHub.

**What I checked:**
- Read: `intent.md` (Tier 1, so there is no `spec.md`), the uncommitted diff (`scripts/closing.py`, `scripts/sdlc.py`, `docs/REFERENCE.md`, two test files), `cmd_pr_check()` in full, `next_guess()`, `backend_problem()` and the used-number readers.
- The gate record `build/round-1.gate.md` is `GATE: PASS` (Scope: round, exit 0 on both attempts).
- I did not run the gate. Beyond reading files I ran nothing but `git status` and `git diff`.
