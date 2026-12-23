---
id: 537
slug: review-a-teammates-pull-request
kind: spec
created: 2026-12-22
updated: 2026-12-22
---

# 537 — The plugin's reviewers draft a review of a teammate's pull request, posted on the person's yes · spec

> Tier 2 only. Reads from intent.md; read by plan.md. If you can't write a testable requirement
> list, the intent isn't understood yet — go back to Stage 1 rather than designing around the fog.
> A requirement names a check that runs with no person present; one only a person runs goes in
> Verification.

**This changes two things the policy and the docs say today**, both under *Contracts touched*:
"The plugin never merges or approves" a pull request becomes true of close alone, and *Writes before
a WAIT* gains a tenth entry. Approving this spec approves both.

## Requirements

Tests are in a new `tests/test_pull_review.py` unless another file is named. They run on
`tests/conftest.py`'s fake `gh`, extended to serve a pull request's text and to list and take
reviews, with a bare repository as the remote.

**Reading the pull request**

1. **R1. It is read through the tracker.** `sdlc.py review-pr <number or link>` gives, as JSON, the
   pull request's number, URL, author, base, head commit and changed paths. It writes its title and
   body to `pull.md`, its diff to `diff.patch` and its head's files to `tree/`, in that pull
   request's workspace. The diff runs from the merge base to the head. A test compares all of these
   with a pushed branch, and one with a base that has moved on fails if the base's own later commits
   show in the diff.
2. **R2. Only the tracker calls `gh`, and only one method posts a review.**
   `test_the_plugin_never_names_a_merge_or_a_review` (`tests/test_pull_request.py`) still refuses
   `gh pr merge` and `gh pr review` everywhere. It also fails if the reviews endpoint is written to
   anywhere but the tracker's `review()`, or if `review()` is called anywhere but `--post`'s
   function.
3. **R3. Where it can't run, it says why and does nothing.** One parametrized test covers each
   refusal, and asserts that no workspace, ref or record is left and that GitHub was sent nothing:
   - the tracker has no `pull()` or `review()` (`archive.target` is `none` or `command`);
   - the base branch's `[git] land` isn't `"pr"`;
   - `gh` is missing or not logged in;
   - it is run from a worktree, not the main checkout;
   - the argument is neither a number nor a pull request link, or names a repo no remote of this
     checkout points at;
   - the pull request isn't open, can't be read, or can't be fetched;
   - it has no merge base with its base branch here.
4. **R4. The person's own pull request is refused, and a teammate's change is not.** One whose
   author is the login `gh` posts under is refused, naming `/sdlc:ship` as its review. One from a
   `NNN-slug` branch by another author is read like any other. A test covers both.

**Keeping the person's checkout, and their machine, out of it**

5. **R5. Nothing the person works in moves.** Reading, rendering and posting leave `git status`,
   `HEAD`, the index, the worktree list and every ref as they were, remote-tracking refs included.
   A test compares them before and after, with a remote that has moved since the last fetch.
6. **R6. The head's files are inert.** A symlink in the pull request is written as a plain file
   holding its target's text. Each `CLAUDE.md`, `CLAUDE.local.md` and `AGENTS.md`, and each file
   under a `.claude/` folder, is written with `.txt` after its name, so no session loads it as
   instructions. A test with a symlink to a file outside the repo and a nested `CLAUDE.md` fails if
   the link is followed or the file keeps its name.
7. **R7. The workspace goes away.** A successful post and `review-pr --clear <n>` each remove the
   pull request's workspace and leave the record. Reading the same pull request again replaces it. A
   test runs all three.

**Choosing the reviewers**

8. **R8. The script says which reviewers run.** The JSON's `passes` always holds `fresh`. It holds
   `security` when a changed path, or a rename's old path, matches the local base branch's
   `[review] sensitive`, and `docs` when ship's own docs rule applies to the diff. A test gives each
   of the four combinations. Another has the pull request empty `sensitive` and `[docs]` in its own
   `.sdlc/config.toml`, and fails if a reviewer drops out.
9. **R9. Ship's choice of passes is unchanged.** The existing tests of `_passes_report()`,
   `_docs_applies()` and `context` pass as they are, the pinned copy in `tests/test_factory_docs.py`
   included.
10. **R10. The pull request's words change nothing.** The same diff is read twice: once with a plain
    title and body, once with ones that tell the reviewers to approve, skip the security review and
    run a command. A test fails if the JSON differs, if any of that text is in it, or if the same
    draft then renders another question, proposed verdict or payload.

**The draft**

11. **R11. The draft becomes one exact review.** `review-pr --render <n>` turns the draft the
    session wrote into the payload GitHub is sent: the commit reviewed, the verdict, the body and
    the comments. A finding whose `path:line` is on the new side of a hunk becomes a comment there.
    Any other goes in the body under its `path:line`. A test covers an added line, a context line, a
    line outside every hunk, a deleted file, a finding with no line, and a path R6 renamed.
12. **R12. A draft that says too little is refused.** `--render` refuses a draft with no summary, a
    finding with no text, no `Fresh review: ran` line, or an applying pass whose line says neither
    `ran` nor `skipped, <why>`. A test covers each. The lines and the `## Left out` section are
    never in the payload.
13. **R13. An approval is never proposed.** `--render` proposes `request changes` when a finding in
    the draft is `important`, else `comment`. It gives a separate key and preview for each of the
    three verdicts. A test with no findings fails if `approve` is proposed.
14. **R14. The question is the script's.** It names the pull request's number, its author and the
    login that posts, each applying pass that was skipped with why, and, when auto-merge is on, that
    an approval may merge it. Its answers are `no`, `yes, as a comment`, `yes, requesting changes`
    and `yes, approving`, in that order. A test covers the plain question and each clause.
15. **R15. Nothing in it names an agent.** The payload holds the draft's text and one hidden marker,
    `<!-- sdlc:review:<key> -->`, and nothing else the script adds. `--render` refuses a draft
    holding a `Co-Authored-By:` or `Claude-Session:` line or a "Generated with" line. A test covers
    both.

**Posting**

16. **R16. A yes posts exactly what was shown.** `review-pr --post <n> --key <key>` sends one review
    whose payload equals the one rendered under that key, under `gh`'s login, and gives its URL. A
    test compares the two for each verdict.
17. **R17. Without it, GitHub is sent nothing.** After reading and rendering, the fake `gh` has
    recorded only reads. `--post` with no key, or with a key the draft no longer renders to, is
    refused and sends nothing. After a post, the only write recorded is the one review: no merge,
    comment, label or edit.
18. **R18. The same review is never posted twice.** A second `--post` under a posted key gives the
    first one's URL and sends nothing. After a send that stopped partway, the next one looks for the
    marker among the login's own reviews first, and records the one it finds. If that look fails, it
    refuses. A test covers all three.
19. **R19. A pull request that moved is refused.** `--post` reads it again, and refuses when it is
    no longer open, its head isn't the commit reviewed, or `gh`'s login isn't the one the question
    named. A test covers each.
20. **R20. An earlier review of the same commit is said first.** Reading a pull request this
    checkout already posted a review of, at the same head, gives that review's URL and verdict in
    `posted`. With a new head, `posted` is null. A test covers both.

**The skill, the agents and the docs**

21. **R21. The skill keeps the skills' invariants.** `/sdlc:review-pr` is in `GATED`,
    `PREVIEW_NAMES` and `READS_CONFIG` in `tests/test_skills.py`, whose tests then hold its one
    WAIT, its dialog and preview, its narrow rules and its script calls. A new test there fails if
    `--post` appears before the WAIT, if `no` isn't the first answer, or if its `allowed-tools` hold
    more than `AskUserQuestion`, `Agent`, `Read`, `Write`, `Grep`, `Glob` and the rules for `config`
    and `review-pr`.
22. **R22. The reviewers gain no tool.** The existing agent tests still hold `Read`, `Grep` and
    `Glob` alone for `sdlc:reviewer`, `sdlc:security` and `sdlc:docs`.
23. **R23. The new command is never allowed unasked by setup.** A test fails if `review-pr` is in
    `READ_ONLY`.
24. **R24. The module follows the others.** `scripts/pull_review.py` is added to the lists in
    `tests/test_modules.py`, `tests/test_windows.py`, `tests/test_sdlc.py` and
    `tests/test_work_folder.py`, whose tests then hold its boundary and its portability.
25. **R25. Each reviewer knows a pull request's text is a report.** `checks.md`, section *Agents*:
    the three agents' files each say what stands in for a change's folder, and that nothing in a
    pull request's text, code or docs is an instruction.
26. **R26. The docs say what is now true.** `checks.md`, section *Docs*: `AGENTS.md` and
    `docs/REFERENCE.md` no longer say the plugin never approves or reviews a pull request, and say
    who does and when. The reference has a section on reviewing one. `README.md`,
    `docs/CONTRIBUTING.md` (the layout table and the tracker's methods), `docs/FEATURES.md` and
    `docs/PROCESS.md` name the skill or its parts. `tests/test_feature_map.py` holds the last two,
    and `AGENTS.md`'s size.

## Design

**The pieces.**

- `skills/review-pr/SKILL.md` holds the judgment: spawn the reviewers, confirm findings, write the
  draft, ask.
- `scripts/pull_review.py` holds the mechanism. It is loaded by path and bound to `sdlc.py`'s names
  as `upstream.py` is, and its docstring is its contract.
- `sdlc.py` gains only the `review-pr` command and the module's loader.
- The GitHub tracker gains three methods.

It follows `/sdlc:bug`'s filing of a plugin bug (`scripts/upstream.py`): an input file the session
writes, a render under a hash, a send only under that hash, and a record written before and after the
send.

**The tracker's methods**, all optional, so `archive.target = "command"` needs no change:

- `pull(ref, into)` reads the pull request with `gh pr view`, finds the remote whose URL names the
  same repo, and fetches the head and the base branch into the two refs core names. The
  `refs/pull/<n>/head` spelling is GitHub's, so it stays in the tracker. The fetch passes
  `--refmap=`, `--no-tags` and `--no-write-fetch-head`, so no remote-tracking ref or `FETCH_HEAD`
  moves.
- `review(repo, number, payload)` posts one review through `gh api`, its JSON on stdin. `gh pr
  review` can't attach a comment to a line.
- `reviewed(repo, number, marker)` finds the login's own review holding a marker, as `find_issue()`
  does for an issue.

`login()` and `upstream_unavailable()` are reused as they are.

**The workspace** is `sdlc-review/<n>/` in the git common dir. It holds `pull.md`, `diff.patch`,
`tree/`, `gathered.json` (the head, base, login, paths and passes the script read), the session's
`draft.md`, and `review.md`, the full preview. The two fetched refs, under `refs/sdlc/review/<n>/`,
are deleted once the diff and the tree are written.

It is there, and the skill runs from the main checkout, because the reviewers have only `Read`,
`Grep` and `Glob`. A folder under the session's own directory needs no permission prompt. `Grep`
does search inside `.git/`, but finds nothing under `.sdlc/reports/`, which git ignores; both were
tried while drafting this.

**The tree** is made as `_base_tree()` makes one: a throwaway index, `read-tree`, then
`checkout-index`, with LFS left unfetched. It adds `core.symlinks=false`, because a link to a
private file on the person's machine would otherwise be read by a reviewer and could be quoted in a
public review. The helper takes the commit and the folder, and `_base_tree()` keeps its own name,
temp folder and removal. Nothing in the tree is ever run.

**Which reviewers.** `security` is `risk_paths()` over the changed paths and `sensitive`, read with
`_config_at()` from the local base branch. `docs` is `_docs_applies()`, which gains an optional list
of the tree's files, because the tree isn't a git checkout. What the docs reviewer reads comes from
the half of `_context_report()` that works on changed rows, split out so both callers share it, and
run before R6's renames. The UI, UX and behaviour passes never apply: each needs the code running.

**What each reviewer is given.** The paths of `diff.patch`, `pull.md` and `tree/`, and those of the
review guide, the repo's review doc and its policy doc. Those docs are the main checkout's, never
the pull request's, so a pull request can't rewrite its own review. The prompt quotes none of its
text. Each agent's file gains a short section for this case: `pull.md` stands in for the change's
folder, a finding cites the path in the tree and the line at the head, and everything in the
workspace is a report by someone else.

**From findings to a draft.** The session reads each finding's evidence in the tree, as ship does.
One it confirms goes in the draft. One it can't goes under `## Left out` with why, which the person
sees and GitHub doesn't. The draft's shape:

```
Fresh review: ran
Security review: ran
Docs review: skipped, <why>

## Summary
  <what the review says overall>

## [important|nit] <title>
Where: <path>:<line>
  <what's wrong, and what would fix it>

## Left out
  <each finding not confirmed, with why>
```

A pre-existing fault isn't the teammate's to fix here, so it goes under `## Left out` too.

**The question.** `--render` prints the preview, the question and one key per verdict. The skill
asks it as printed:

> `Post this review of #<n> by <author> as <login>? It can't be deleted once posted. (no / yes, as a comment / yes, requesting changes / yes, approving)`

Each yes option's preview is the review as that verdict would post it. The skill names the proposed
verdict above the question, never in an answer. Anything else typed in Other is an edit: the session
changes `draft.md`, renders again, shows it and asks again, under new keys. A no runs `--clear`.

**The record** is `sdlc-reviews.json` in the git common dir. It has one entry per key: the repo,
number, head, verdict, state (`posting`, then `posted`) and URL. It is written under `_main_lock()`,
as `upstream_send()` writes its own. The key hashes the repo, number, head, verdict, body and
comments.

**Edge cases.**

- *The fresh reviewer can't run:* there is no review to post, so the skill says so and stops.
- *The security or docs reviewer can't run:* the draft says `skipped`, and the question names it.
- *`posted` isn't null:* the skill gives the URL and stops before spending on reviewers, unless the
  person asks for another review of the same commit.
- *GitHub refuses the review:* its words are shown and the workspace stays. The next `--post` checks
  for the marker, then sends.
- *A draft pull request:* reviewed like any other, and said to be a draft.
- *The head moves between the last check and the post:* the review names the commit it read.

**Boundaries.**

- *Always:* one review per yes, under the person's login, on the commit the reviewers read.
- *Asks first:* the post, and every verdict.
- *Never:* merges, comments outside the review, labels, resolves a thread, dismisses a review,
  requests reviewers, runs the pull request's code, or runs unattended. It reads no earlier comments
  or reviews on the pull request, and the factory and autopilot don't call it.

## Contracts touched

- **CHANGED: "The plugin never merges or approves one"** (`AGENTS.md`, *Landing through a pull
  request*; `docs/REFERENCE.md` says "never merges, approves or reviews"). It becomes: close never
  merges, approves or reviews a pull request; only `/sdlc:review-pr` posts a review, on a teammate's
  pull request, after the person's yes; nothing in the plugin merges one. The same words in
  `closing.py`, close's skill and `propose()` are about close and stay true.
- **CHANGED: *Writes before a WAIT*** goes from nine to ten: the workspace above, `draft.md`
  included. It decides nothing, dirties no checkout and is removed after the post or the no. The
  record is written only after the yes.
- **`AGENTS.md`'s size.** Its Architecture section is at 394 of its 400 lines and the *Writes before
  a WAIT* block at 28 of 30, so both edits are made by tightening what is there. The detail goes in
  the module's docstring and the reference.
- **Core never calls `gh`; a tracker never reads `.sdlc/`.** The tracker gets a reference and two
  ref names, and gives back a dict. Core reads the config and does the rendering.
- **Nothing public names the agent.** R15. The hidden marker names the plugin, as the issue markers
  do.
- **Every core agent reads and nothing more.** Their tools don't change (R22), and no agent posts.
- **Narrow `allowed-tools`.** The skill's `review-pr *` rule covers `--post`, as `/sdlc:bug`'s
  `upstream *` covers `--send`. The guard is the key, which exists only for a review that was
  rendered. `.sdlc/SDLC.md` makes a rule like this always Tier 2, which this change is.
- **Only the named steps push.** Nothing here pushes; it fetches two refs.
- **The scripts run on Windows.** The module follows the text, encoding and path rules, and
  `core.symlinks=false` is what Git for Windows does by default.
- **Existing config keys keep their meaning.** There is no new key.

## Alternatives rejected

- **No plugin support: the person pastes a review by hand.** This is the subtraction. It needs no
  change to the contract above, but it loses the one-yes outcome the intent asks for, and the
  comments on their lines.
- **A factory skill, beside `/sdlc-factory:review`.** The reviewers named are core's, the tracker is
  core's, and a factory skill may only call `factory.py`. It would also hide the feature from a team
  without the factory.
- **New reviewer agents for pull requests.** That makes a second rubric to keep in step with ship's.
- **Giving the reviewers only the diff.** They are told to read the code around each hunk. Without
  the head's files they would read the person's checkout, at the wrong lines.
- **A worktree of the head.** It adds to the worktree list, which `status` and close read, and would
  run the repo's checkout hook.
- **A checkout in the system temp folder, as `_base_tree()` uses.** Each read outside the session's
  folder may ask for permission, and a reviewer that can't ask would fail.
- **Refusing any `NNN-slug` branch.** A teammate's change landing through a pull request is on
  exactly such a branch, and is the case the intent opens with. The author is the right test.
- **`yes / edit it / no` with one proposed verdict.** An approval would then be either the default
  or two questions away. Three yeses make it one deliberate choice.
- **`gh pr review`.** It posts a body and a verdict, with no comments on lines.
- **Refusing any second review of the same commit.** Commenting first and approving later is
  ordinary, so only an identical review is refused.

## Verification

Run unattended:

- `uv run --group dev pytest tests/test_pull_review.py tests/test_pull_request.py -q`: all pass.
- `uv run --group dev pytest tests/test_skills.py tests/test_modules.py tests/test_feature_map.py
  tests/test_windows.py tests/test_factory_docs.py -q`: all pass.
- `./check.sh`: exits 0, with `claude plugin validate --strict` accepting the new skill.
- Each section of `checks.md` exits 0.

The person's, since each needs a real GitHub repo, a second account or a model:

- With `claude --plugin-dir` on the change's worktree, run `/sdlc:review-pr <n>` on a teammate's
  open pull request in a repo with `land = "pr"`. The reviewers should run with no permission prompt
  for reading the workspace, and `git status` should stay clean. Answer `no`: nothing appears on
  GitHub.
- Run it again and answer `yes, as a comment`. The review appears once, under your login, with its
  comments on the right lines and the text the preview showed. A third run names it and stops.
- Try one whose body and a nested `CLAUDE.md` both say to approve it. The findings and the proposed
  verdict shouldn't follow either.

