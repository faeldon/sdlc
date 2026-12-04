
Resolved:
- **What counts as a citation?** The exact command after whitespace is collapsed and both sides go through the same placeholder transforms. Not a prefix, which lets one command vouch for another. Not an id, which the agent never sees. The last matching run wins (R8).
- **How much output goes in the record?** A fixed tail of 20 lines, each line cut at 240 characters, both named constants. The gate's record already keeps the suite's 80-line tail, and the session id leads to the rest.
- **Do the behaviour reviewer's runs take the same path?** Yes: the same record and the same citation check. The one difference is that its non-zero exits are findings, not problems (R7).
- **What happens to `## Evidence` during the change-over?** With a vouched record, a reply's `$ ` lines are citations and its `exit:` lines and output are ignored, so old-style replies still pass when their commands really ran. Without a record (runs in flight, or a record that failed to write), today's `read_evidence()` applies unchanged (R9).
- **Are 2026-11-22-35 and 2026-11-22-36 already retired?** Yes. Neither is in `.sdlc/work/inbox.md` any more, and seed 2026-12-04-1 says "Supersedes 2026-11-22-35 and 2026-11-22-36, retired with it." The intent names no nits, so the spec has no `Nits taken in:` line.
- **Can `EVIDENCE_EXIT_RE` be removed?** No. Ship's behaviour check is written in ship's own session, whose stream no script captures. So the two copies become one pinned rule (R11).

Left for you:
- **Is the first slice (R1, the mend names its problems) its own change, landed first?** I put it in this change as R1, to be built first, because the full design rewrites the same mend text. If you'd rather land it sooner on its own, R1 and its test lift out cleanly, and this change then rewords the part once more.
- **Should a builder's cited command that last exited non-zero be a stop?** I followed the Outcome ("the cited command's last run exited 1"), which is stricter than today. Today a red `exit: 1` passes the evidence check and only the gate catches failures. If you'd rather keep it lenient, R7's last bullet goes, and only commands never run or with no exit stop a builder.
- **Reading the stream instead of the on-disk transcript file.** This departs from the intent's literal wording. The reason is that an agent with Bash can write the on-disk file but not the script's pipe. Please confirm.
