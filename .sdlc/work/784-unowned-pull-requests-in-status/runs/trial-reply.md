4 findings:

1. `scripts/sdlc.py:3856`: Some open pull requests now appear in neither list. A teammate's PR is shown in neither `On the remote` nor `Pull requests no change owns` when its branch fits the change-name pattern but the change already has a `Close`/`Drop` on the base branch, or when it never started as a change. `_owned_branch()` counts any non-fork PR on a branch matching `DIR_RE` as owned, while `remote_proposals()` drops the ones that have ended on the base or have a folder here. Fix: treat a PR as owned only when `remote_proposals()` would list it or a local change folder or record matches it, and send the rest to the unowned list.

   Failure scenario: A teammate's dropped change `812-foo` still has its PR open, or a teammate opens a PR from a hand-named branch `120-hotfix`. `_ended_on_base` hides the first from On the remote, and `_owned_branch` hides both from the unowned section. `status`, the board and `intake` never show the open PR.

2. `scripts/trackers/github.py:483`: Fork PRs now use up the listing's limit, so the repo's own PRs can drop off the list. `open_proposals()` no longer filters forks, so the newest `limit` rows (100 for status, `OTHERS_LISTED` for land_record) include them. `land_record._say_others` never checks `more`, so a teammate's open retrospective PR can be dropped without a word. Fix: ask for more rows or filter forks per caller after a larger listing, and have `_say_others` report `more` as it does `others_unread`.

   Failure scenario: A public repo has many open fork PRs, newer than a teammate's `sdlc-retro-YYYY-MM-DD-xxxxxxx` PR. The listing is cut before it, so `others` is empty and nothing says some may be missing. The retrospective window logic proceeds as if no other retrospective were open.

3. `scripts/sdlc.py:15202`: `intake` used to read only issues. Now, before anything else, it makes a network listing of pull requests (up to `PR_TIMEOUT`, 10 s) and writes the PR cache. It also calls `remote_proposals()` just for its note, which walks the base branch's whole first-parent history whenever a teammate's change PR is listed. Fix: work out the note from the listing alone, without `remote_proposals`, and check that a READ_ONLY command writing the cache and blocking on GitHub is intended.

   Failure scenario: `/sdlc:triage` on a repo with `land = "pr"` and slow GitHub access waits up to 10 s on the PR listing. With a teammate's change PR open, it also walks `git log --first-parent` on the base and the remote base, only to throw the result away.

4. `scripts/sdlc.py:6157`: Status can tell the person to review their own pull request, and that command always refuses. `_unowned_step` marks every fork PR as the person's and gives it the step `/sdlc:review-pr N`, without comparing the author to the signed-in login. `pull_review.review_read` refuses an author's own PR ('#N is your own'). Fix: pass the person's login into `unowned_proposals()` and give their own PRs (fork or member) a 'waits on review' step, not a review-pr command.

   Failure scenario: A maintainer opens PRs from a personal fork (`isCrossRepository: true`). `status` lists '#57 … (fork) in review → /sdlc:review-pr 57' first under NEXT FOR YOU, triage counts it in `yours`, and running the command fails with '#57 is your own'.
