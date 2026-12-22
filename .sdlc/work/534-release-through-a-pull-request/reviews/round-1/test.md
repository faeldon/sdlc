VERDICT: CHANGES

- CHANGE: tests/test_release_pull_request.py:551: R9 asks for a test that `--unit` naming another release gives a different plan, and there is none. Only `--version` is tried (line 524), and the `--unit` test only checks that a bare run keeps it, so code that ignored a `--unit` given while waiting would pass. Add one: in `_units`, `_yes(unit="writer")`, then `_check(unit="reader")` gives `asks` true. A run with `--unit reader` and no `--approved` is refused with nothing pushed. With the new key, the same pull request is retitled `Release reader 0.5.0`.
- CHANGE: tests/test_release_pull_request.py:617: nothing tests the spec's "Always: tag only a commit the remote's base holds". Neither refusal in `_release_landed()` (`which … doesn't hold`, `isn't on <base>'s own line`, scripts/closing.py:3640-3652) has a test, so removing that guard would leave the new tests' assertions as they are. Add one: merge the release, `git fetch` here so the merged commit is held, then `update-ref` the remote's `main` back to the recorded base. The run must be refused, with no tag made, the local base unmoved and the record kept.

## Notes

- NIT: scripts/closing.py:3595: no test reaches the finish's file check (`doesn't hold the files … proposed`), the design's fourth shape condition; a rebase onto a base that changed `pkg.json` compatibly, or a stubbed `_replayed`, would cover it {tests S med}
- NIT: tests/test_release_pull_request.py:1011: the auto-merge-off wording, both `status`'s and the report's `then`, is never asserted {tests S low}
- NIT: tests/test_release_pull_request.py:932: the question's wording for several units, and for finishing when `git.push` leaves release out, is never compared {tests S low}
- NIT: tests/test_release_pull_request.py:833: `--check` on a closed pull request isn't compared with `_all()`, so a fetch or an object written in that state would go unseen {tests S low}

**Well covered**
- R1 to R8 and R10 to R22 each have a test or check that would fail without the code. R9 is covered apart from the `--unit` case above.
- The stop-and-rerun cases for R7 cover both the proposal and the finish, before and after each write.
- R6 tries refused names and wrong leases against a real bare remote.
- The lifecycle tests read the guards from `RELEASE_LIFECYCLE`.

**`checks.md`, *The docs say release lands this way*** (read, not run)
- I expect it to pass on this tree and fail without the change.
  - The removed sentence, "A release still pushes the base branch", is in `HEAD`'s `REFERENCE.md`.
  - `sdlc-release` and "A release goes the same way" fall inside the sections its `awk` cuts out.
  - The function names and the `CONTRIBUTING.md` table row are new.
- It joins lines before matching prose, so a rewrap won't break it, and it writes nothing.

**The run**
- I ran no tests.
- `build/round-1.gate.md` reads `GATE: PASS`, `Command: ./check.sh --round`, `Scope: round`, `Exit: 0`.
- Its saved last 80 lines hold only the plugin validation output, so it gives no test count.
