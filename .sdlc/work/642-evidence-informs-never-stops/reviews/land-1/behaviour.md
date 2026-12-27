Checking is nearly done. I ran the tests and read the checks, and one check looks wrong.

VERDICT: CHANGES

- CHANGE: .sdlc/work/642-evidence-informs-never-stops/checks.md (section *The citation judge is gone*, first line): the pattern includes `CITED_[A-Z_]+` and searches `scripts/`. `scripts/sdlc.py:13118-13154` defines `CITED_EXTS`, `CITED_TOKEN_RE`, `CITED_NAME_RE` and `CITED_LINE_RE`, which belong to the context-doc citation reader and have nothing to do with the evidence judge. Under a regex engine that supports `\b` (GNU, `-P`), `git grep` matches them, so the `!` fails and the check exits 1. On this macOS `git grep -E`, `\b` after the group matches nothing, so the check passes without testing anything. Either way it can't be trusted. Narrow it to `plugins/factory/scripts` plus the names that are really the judge's, and drop the `\b`.

## Notes

The line counts and test results below were measured on this checkout. I only read the `checks.md` sections and did not run any of them.

- *No prompt asks for a citation*: I expect it to pass. `builder.md` and `resolver.md` carry the prose `## Evidence` rule, and the gate and the unit tests agree.
- *The reviewers and the approver read the record*: I expect it to pass. `reviewer-code.md` lines 35-39 hold the pointer and the "weighed like any other … never a refusal of how the report is worded" text.
- *The citation judge is gone*: the first line is the problem above. `evidence.py` is 870 lines, under the 1,200 limit. I found no definition of the judge's names in `plugins/factory/scripts`.
- *The docs drop the citation judge*: I expect it to pass. I did not read each phrase separately. The gate ran `./check.sh` and the docs tests it includes passed.

## Evidence

The landing gate (`build/land-1.gate.md`) and the round gate (`build/round-1.gate.md`) both record PASS, so I did not run the gate again. I ran `tests/test_evidence_record.py`, `tests/test_patch_round.py`, `tests/test_retro.py` and `tests/test_modules.py` with the cores I was given. The run reported 797 passed. `wc -l` on `evidence.py` gave 870.

I grepped `plugins` and `scripts` for the judge's names: `cited_commands`, `never_ran_findings`, `replaced_digest`, `READ_NOT_RUN`, `EVIDENCE_NO_SECTION`, `CITED_*`. The only hits were the unrelated `CITED_*` constants in `sdlc.py`. I then ran the check's own `git grep -E` pattern and got exit 1 with no output. The same pattern without the trailing `\b` listed `CITED_EXTS` and three more, and `-P` with `\b` listed them too.
