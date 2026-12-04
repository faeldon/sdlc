VERDICT: CHANGES

- CHANGE: plugins/factory/scripts/factory.py:1931: `evidence_run_text()` writes every Bash call the session ran, not only the cited ones, with the last 20 lines of each call's output, into `build/*.evidence.md`. That file is tracked, so it lands in the change's commit and in base-branch history, and gets pushed wherever `git.push` names. Before this change, an agent's reply held only the output it chose to copy. Now any debugging call by a builder, resolver or behaviour reviewer is committed as it printed. That includes calls like `env`, `printenv | grep TOKEN`, `gh auth token`, `cat .env` and a failing `curl -v` showing an `Authorization:` header. `_placeholders()` and `_defused()` only swap paths, the login name and the repo's refused terms. Nothing redacts credentials, so a secret printed once in a session ends up in public history, and removing it means rewriting history. Fix: before `_placeholders()` in `write_evidence_record()`, pass the command and output text through a secret-shape redactor and replace each hit with a mark such as `<redacted>`. It should cover:
  - `KEY=value` lines whose name contains `TOKEN`, `SECRET`, `PASSWORD`, `PASSWD`, `API_KEY`, `PRIVATE` or `CREDENTIAL`
  - `Authorization:` and `Bearer …` values
  - `gh[pousr]_…` and `github_pat_…`
  - `sk-…` and `sk-ant-…`
  - `AKIA[0-9A-Z]{16}`
  - `xox[abpr]-…`
  - `-----BEGIN … PRIVATE KEY-----` blocks

  Pin it with a portable test (an `env`-shaped call whose token never reaches the record) in `tests/test_evidence_record.py`. If you'd rather drop the stored output for calls that aren't cited, that changes the spec's R4, so it is the person's call. Raise it as a decision instead of making it here.

## Notes

**Medium: the agent being checked can trigger the old-rules fallback.** File: factory.py:2014 (`evidence_problems()`) and :2057 (`write_evidence_record()`). During its session, an agent can make the next record write fail, for example by creating a directory at `build/round-<N>.evidence.md` or making `build/` unwritable. It can also edit an earlier run's section, and D3 then refuses to append. Either way the reply is judged by `read_evidence()`, where a typed `exit: 0` passes again.
- An edited file is caught at `land` (`forged_records()`).
- A directory, or a missing file, is not: `forged_records()` only globs files, and git doesn't track an empty directory.
- This is within the documented model ("guards against a write in a worktree, never one into the git common dir"). An agent with Bash could also append ledger lines itself.
- The gate still runs `[commands] check` on its own, so this weakens a guard on top of the gate, not the gate.

Fix: when this run's `out["evidence"]` reports a problem for a role that owes evidence, record it under `runs/` and have `evidence_problems()` add a problem when that run's record is missing. Today the reply is silently judged by the weaker rule. That also matches the intent's outcome that "a hand-typed `exit: 0` no longer passes".

**Low: a citation that only matches printed output passes silently.** File: factory.py:2033 (`printed`). A cited `$ <cmd>` that the session never ran is skipped whenever any call printed that line, for example `echo '$ ./check.sh'`. The reply then shows `$ ./check.sh` as evidence, and the arbiter and reviewers reading it may trust it. This is D2's default. It adds nothing an agent couldn't already do by not citing at all, but the reply misleads its readers. Consider skipping only output lines from `cat`/read-like calls (`is_read()`), or listing the skipped lines in the record's verdict. That is for the decision ledger, not a CHANGE.

**Info: echoed exits.** `ECHO_EXIT_RE` only takes `$?`, so `cmd; echo "exit: 0"` isn't rewritten. A cited command like that, or `cmd || true`, still passes with exit 0, but the citation text shows it. Judging the real exit of compound commands is out of scope by the spec's *Alternatives rejected*.

**What's done well:**
- The calls are read from the stdout pipe of the `claude` subprocess, not the on-disk transcript the agent could write. Output is JSON-escaped inside one event line, so a command can't forge a `tool_use` or `tool_result` event.
- Exit 0 comes only from `is_error: false`, and a non-zero exit only from the leading `Exit code <n>` that Claude Code itself adds.
- Calls carrying a `parent_tool_use_id` (a sub-agent's) are left out.
- The record is vouched before it is written, added to `RECORD_GLOBS`, and never appended to while unvouched (D3). That rightly refuses to vouch for forged runs.
- Matching is whole-command after whitespace collapse, never a prefix.
- A behaviour check's red is kept as its finding, not turned into a stop.
- No new subprocess, shell or dependency. Writes use `encoding="utf-8", newline="\n"`.
- The two exit regexes are now identical and pinned by a test.

**What I checked:**
- Intent, spec, `decisions.md` (D1–D4 are open defaults, none of which I supersede), and the diffs of `factory.py`, `landing.py`, `run_state.py` and `sdlc.py`.
- `vouched()`, `_vouch()`, `forged_records()`, `_placeholders()` and `_defused()`.
- That `build/*.evidence.md` isn't gitignored: `git check-ignore` exited 1.
- The gate record `build/round-1.gate.md`: `GATE: PASS`, exit 0.

I ran no tests.
