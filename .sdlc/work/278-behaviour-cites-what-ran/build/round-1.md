I built change 278 and left it uncommitted. The touched tests pass: 606 across three files, and lint and format are clean. I didn't write a `plan.md` because this is a Tier 1 change touching only a few files.

**What was causing the mends:** the behaviour brief told the reviewer to "Read" the gate record and also to cite it as `$ cat .sdlc/work/NNN-slug/build/round-N.gate.md`. A reviewer that read the file with the Read tool and then cited that `cat` was refused with "the session never ran it", which cost a mend on 262–276.

**Slice 1, the refusal** (`plugins/factory/scripts/factory.py`):
- When a cited `cat`, `head`, `tail` or `sed -n` of a file was never run, the refusal now adds: "if you read it with Read, it is no command: cite what you ran, or name the file in prose".
- A new helper, `_reads_a_file()`, recognises that shape: one command on its own, with a file named.
- What passes is unchanged. A cited command must still be one the session ran, and all other wording stays as it was, including 263's.

**Slice 2, the brief** (`plugins/factory/agents/reviewer-behaviour.md`):
- The gate-record paragraph now says to run `cat …round-N.gate.md` in a shell and cite it as it ran, or name the record in prose.
- Both that paragraph and the `## Evidence` paragraph now say: "cite only a command you ran in a shell … A file you read with the Read tool is no command: name it in prose, never as a `$ ` line".
- The review prompt doesn't name the gate record, so it needed no change.

**Tests:**
- New `test_a_cited_file_read_never_run_says_so`: each of the four shapes gets the new wording; the same command that did run still passes; other commands never run (a bare `cat`, a `sed` without `-n`, a piped `cat`) keep the old wording.
- New `test_the_behaviour_brief_cites_only_what_ran_in_a_shell`: the sentence appears both where the brief names the gate record and where it asks for `## Evidence`.
- Both failed first for the expected reasons: the old refusal had no read wording, and the brief lacked the sentence.
- I updated two existing pins to match: the 249 test's expected text for `cat other.md` in `tests/test_evidence_record.py`, and the old "as you cite any command" check in `tests/test_factory_depth.py`.

Nothing was added to `notes.md`.

- DECISION: [default] Word the refusal by the shape of the cited command, not by whether the session read that path with Read. Going ahead with shape unless told otherwise.
  - OPTION: by shape — no change to the evidence record's format; the wording says "if you read it with Read", so it stays true when the session never read the file either
  - OPTION: record Read calls — exact, but `session_calls()` keeps only Bash calls (the Approach assumed it already held Reads), so the record's format and its reader would both change
  - WHY: the change's constraints keep what passes and the record unchanged, and the hint is correct either way
- DECISION: [default] Leave the builder's brief without the sentence (the intent's open question). Going ahead unless told otherwise.
  - OPTION: leave it — no builder has hit this, and the new refusal wording already covers any role
  - OPTION: add it — matching briefs, but text added to fix something that has never happened
  - WHY: the refusal now explains the case for every role, so a builder that hits it is fixed in one mend

- UNTESTABLE: none

## Evidence

$ uv run --group dev pytest -q tests/test_evidence_record.py tests/test_factory_depth.py tests/test_skills.py
$ uv run --group dev ruff check plugins/factory/scripts/factory.py tests/test_evidence_record.py tests/test_factory_depth.py
$ uv run --group dev ruff format --check plugins/factory/scripts/factory.py tests/test_evidence_record.py tests/test_factory_depth.py
