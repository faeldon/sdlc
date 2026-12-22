# Decisions

- [x] D1 (builder round 1, finding): R11 says dropping either flag at either handoff makes the child refuse. That's wrong for `--approved` at the second handoff: the first script has already recorded the yes, so the second finds it there. Close behaves correctly, and the test compares the arguments each script receives, so it still catches a lost flag. → decided: seen at landing
- [x] D2 (code round 1, default): (R1) For `fixes [#12](https://github.com/o/r/issues/12)`, only the link text is quoted and the issue URL stays as the link target. Assume that's enough, and check it by hand on GitHub. → settled by the approver: spec R4 sends prose unchanged when no keyword stands directly before a reference, and the Design's list of what may sit between them has no link text, so quoting `#12` and leaving the link target is what the spec asks; whether GitHub follows that target is not proved, and belongs to the throwaway-repo check below.
  - OPTION: leave it, and add this exact form to the throwaway-repo check beside the word-link one — no code change; issue 12 could close on merge if GitHub follows the link
  - OPTION: also defuse a markdown link to an issue that follows a keyword — closes the gap without waiting for GitHub's answer; it means rewriting the link, which changes what a reader can click
  - WHY: whether GitHub closes an issue through a link can't be told offline, and the builder's note and PERSON line cover only link text made of words
  - REASON: spec
