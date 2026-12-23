
**Resolved, each with its answer**

- **Core or the factory?** Core, as `/sdlc:review-pr`. The reviewers and the tracker are core's, and
  `tests/test_skills.py` stops a factory skill from calling `sdlc.py`.
- **How do the reviewers read the diff?** Both ways you named: a diff file and a checkout of the
  head, in the git common dir. I tried `Grep` there and it works. It finds nothing in
  `.sdlc/reports/`, which rules that folder out.
- **Is one of this repo's own changes refused?** Only when you are its author. A teammate's
  `NNN-slug` branch is the main case for this feature, so refusing by branch name would defeat it.
- **Can the person edit the body and the verdict?** Yes to both. You pick the verdict in the
  question, and anything else you type is an edit, shown and asked again.

**Yours to settle; approving the spec accepts what it says now**

1. **Two policy edits.** "The plugin never merges or approves" narrows to close, and *Writes before a
   WAIT* gains a tenth entry. Without the first there is no feature.
2. **`land = "local"`.** I read your constraint literally, so the skill refuses there, even in a
   GitHub repo where teammates open pull requests by hand. Dropping that one refusal in R3 would let
   it run there too.
3. **`no` comes first in the question**, as in publish, because a posted review can't be deleted and
   an approval may merge the pull request. Putting a yes first saves a keypress and risks a stray one.
4. **The proposed verdict is never `approve`**, even with no findings. If you'd rather see it
   proposed on a clean review, R13 changes, but your constraint says approval is never the default.

**Also worth knowing**

- The intent names two tracker methods. There are three: the third looks for a review that a stopped
  post may already have sent.
- The tracker fetches the pull request with git rather than reading `gh`'s diff, because the
  reviewers need the head's files as well.
- That reviewers can read the workspace without a permission prompt is my expectation, not something
  I could test. It is the first of your manual checks.
- No nits were offered, so none are taken in. No design notes were named.
