I've finished checking all five changes against the code, and my answers follow.

- KEPT: code: C1: plugins/factory/scripts/evidence.py:513: a call whose exit is an echoed non-zero code is read as failed, though the shell call exited 0, so its move is wrongly ignored
- KEPT: code: C2: plugins/factory/scripts/evidence.py:469: `_inside()` accepts `..\..` and `C:/other` as paths inside the checkout, against R3
- KEPT: test: C3: tests/test_evidence_record.py: no test covers a reply's own session running a cited command only as a part of a chain, or only bare where the citation leads with a `cd` home
- KEPT: test: C4: tests/test_evidence_record.py: no test shows that a move inside the checkout by a call with no exit still takes the session away
- KEPT: test: C5: .sdlc/work/337-evidence-cwd-per-call/checks.md: R11's docs have no acceptance check, and one is needed that checks each file separately

## Notes

- **C1:** `_read_result()` replaces a successful call's exit 0 with the echoed code, and `_home_calls()` reads that as `failed`. D1's rule rests on the shell call itself failing.
- **C2:** a probe printed `['....']` for `shlex.split(r"..\..")` and `['C:/other']` for the drive path, and `_inside()` accepts both. D3 asks whether the rule applies to PowerShell calls at all; it doesn't settle these path shapes.
- **C3 and C4:** I settled these by reading the tests and didn't rerun the reviewer's broken versions of the code. No copied-reply test depends on a part run or a `cd`-home match. None of the new `cd` tests has a moving call with no exit.
- **C5:** `checks.md` doesn't exist. `builder.md` says a requirement like added documentation lines is proved by an acceptance check there.
- **What I ran:** `git status` and `git diff`, file reads and greps, and the one `shlex` probe. I read the gate record, which shows PASS for `./round-check.sh` at round scope. I ran no tests.
