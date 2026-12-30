---
name: ship
description: Close out a change — run the repo's gate and any slow gate it configures, review the diff against the repo's review passes, including the change's own folder, then commit the code and the folder together (Stage 5 of the repo's process doc). Use when work on a change to this repo's code, config or tooling is finished and ready to land. It never pushes and never deploys; use /sdlc:status to find the change id first if you don't have it.
argument-hint: "[change id, e.g. 003]"
allowed-tools:
  - AskUserQuestion
  - Read
  - Write
  - Edit
  - Grep
  - Glob
  - Agent
  - 'Bash(cd *)'
  - 'Bash(git rev-parse *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py status *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py config *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py preflight *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py next-entry *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py findings *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py base *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py resolve *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py vet *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py ship *)'
  - 'Bash(uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py sync *)'
  - 'Bash(git status *)'
  - 'Bash(git diff *)'
  - 'Bash(git log *)'
  - 'Bash(git commit *)'
  - 'Bash(grep *)'
disable-model-invocation: true
---

# Ship — review and land a change

Stage 5 of the repo's change process. Shipping means: the gate passes, the slow gate passes when
the diff calls for it, the diff has been reviewed against the repo's review passes, and it lands as
one commit referencing its change folder. It deploys nothing; anything past the commit is the
repo's own path, named in its process doc.

**The review is the point, not the commit.** With one author and one reviewer, this skill is the
only thing standing between a change and `main`. Running the gate and skipping the review passes
defeats it entirely.

## Step 0 — Establish what's shipping (mechanical, no confirmation needed)

```bash
cd "$(git rev-parse --show-toplevel)" && \
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py status && \
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py config && \
git status --short && \
git diff --stat HEAD 2>/dev/null || git diff --cached --stat
```

The fallback is not defensive clutter: `git diff HEAD` fails outright on a repo with no commits,
and the first change a repo ships is exactly when that is true. Then every staged file is the
diff, which is what `--cached` shows. Shipping the change that *adopts* this process is the first
thing anyone does with it, so without the fallback the skill breaks on its own first use. It is two
plain `git diff` calls rather than an `if`, so the skill's allowed tools cover it exactly.

`config` gives the commands Steps 1 and 2 run and the review Step 3 works through. Keep its output
in view; nothing below names the repo's tools any other way. Its `git.base` is the branch a change
lands on, `main` unless the repo's is another; where this skill says `main`, it means that branch.

**Then bring the branch up to date with `git.base`**, before anything is checked or reviewed:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py base <NNN> --shipping
```

`/sdlc:close` only fast-forwards, so a gate and a review run on a base `main` has moved past are
spent on code that never lands, and run again after the rebase. This is one of three writes this
skill makes before its WAIT, without asking (with a conflict's resolution and Step 3's
`findings.md`), because it touches nothing unless it is clean: a fast-forward that carries the
uncommitted work, or a rebase of the branch's own commits from a clean tree, after it pulls the
base only forward, to the remote's, from a clean main checkout that has it out. `--shipping`, here
and on each script step below, marks the step for the board and `status`: state in the git common
dir, like the CI cache, never in a checkout, and not one of those writes. Its `pull`: `pulled`,
one line with `commits`; `ahead` or `left`, its `why` and any `command`, and carry on. `current`,
of either, needs no mention. `fast-forwarded` or `rebased`: say so, with `behind` (the commits
that came in) and the `undo` line, and carry on. **`refused`, `resolvable: true`: resolve
it now, by `conflict.md`;** otherwise **stop,** with its `reason`. Never stash, merge or reset.

**`.sdlc/work/` in this skill is `work.dir` from `config`**: this checkout's. The change's folder,
`.sdlc/work/NNN-slug/`, is part of the diff and of the commit: the review reads the artifacts alongside
the code they describe, and `/sdlc:close` takes the folder off `main` once the change lands.

Read `.sdlc/work/NNN-slug/intent.md` and, if Tier 2, `spec.md` — you're about to check the diff against
them.

Then everything else this skill looks up about the change, in one call that writes nothing:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py preflight <NNN> --shipping
```

Keep its output in view; the steps below read its parts by name, and run none of them again:

- **`undone`**: the unticked `- [ ]` lines in `notes.md`. Step 4 proposes what happens to each.
  `sdlc.py ship` refuses while one is still unticked: a shipped folder isn't read again.
- **`nits`**: the open `[nit]` entries this diff touches, findings an earlier ship approved
  unfixed. Step 4 proposes retiring the ones it fixed or made moot.
- **`closes`**: the issues the intent's `closes:` line names, which Step 4 asks about one by one.
- **`checks`**: the change's acceptance checks, which Step 1 shows and runs.
- **`findings`**: what an earlier run of this review found, from the change's `findings.md`, which
  Step 3 builds on.
- **`risk`**: the paths this diff touches that `config`'s `review.sensitive` and
  `review.irreversible` name, and `deep`, true when a sensitive one is touched. A deep diff gets
  the slow gate whatever `build_when` says (Step 2) and the fresh-context reviewer (Step 3); an
  irreversible one gets `How to recover:` in its commit (Step 4). Risk never changes the tier: it
  deepens the review, nothing else. The script reads `[review]` from the base branch's checkout,
  so a change can't lighten its own review by editing it.
- **`context`**: the docs the context pass weighs in Step 3.
- **`cases`**: the cases this diff calls for (`scope`, or a host's `unread`), from `evals/` or a
  host's `[cases]`, run when `branches` names `cases.md`; `available: false` when there's neither.
- **`branches`**: the files beside this skill this change calls for: `factory.md` (a change built
  by agents, with a `decision.md`), `assumed.md` (an open line in `decisions`), `undone.md`,
  `closes.md`, `recover.md`, `fresh.md`, then `security.md`, `behaviour.md`, `ui.md` and `docs.md`
  as `passes` applies, `cases.md`, `conflict.md`.

Empty is the usual answer for the first three, and for `branches`. A non-empty `problems` names the
part that has one; a problem in `checks` stops Step 1, and one in `nits` is said in Step 4.

**Read each file `branches` names now,** at `${CLAUDE_PLUGIN_ROOT}/skills/ship/<file>`, and no
other: whether a branch applies is the script's call, never this skill's. A file's `## Step N`
sections belong to that step, where this skill names the file.

**Check the working tree for unrelated work.** If the diff mixes something else in with this
change, say so plainly and ask whether to commit them separately: never bundle them silently. Ask
the same of each path in `preflight`'s `untracked`, an untracked file outside the change's folder
that `ship` refuses until named. Step 6 passes `--add <path>` for each one the human keeps with
the change, and `--leave <path>` for each path they choose to commit separately.

## Step 1 — Run the gate

Run `commands.check` from `config`, from the repo root. That is the whole step, and it must exit 0.
Don't enumerate what it runs here: the repo defines its gate, and adding a check there is an edit
to the repo, not to this skill.

If `commands.check` is null, the repo has configured no gate. Say so plainly in the report: "no
check configured" is an answer, and a green report with nothing behind it is not. Then run
`sdlc.py vet --strict` at least, which vets the change folders:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py vet --strict
```

**Report the test count the gate printed, if it ran tests,** and what they cover. Say what ran; a
green gate is evidence about what it checks and silence about everything else.

**Then the change's own acceptance checks,** the `## ` sections of its `checks.md`: proof that
only a revert could break, kept out of the suite and rerun here because review fixes and a rebase
may have touched what they check. They are `preflight`'s `checks` part from Step 0, which ran
nothing.

With none listed, say "no acceptance checks" and go on. Otherwise show each check's name and its
command, as listed, with its limit when its own line sets it (`timeout_set`: `limit <timeout>s`) and each line of the part's `warnings` naming it, and only then run `sdlc.py accept <NNN> --shipping`, the same way (in the background when their `timeout`s add up past ten minutes). It has no rule here on
purpose: an agent may have written those commands, so the person sees them above and answers the
prompt it raises. It runs each from the checkout root and must exit 0. A check fails when its
command exits non-zero or leaves the working tree changed (`left`). **A failure stops
here, as a failing gate does:** report each failing check's name, `output` and `left`. A problem in
`checks.md` itself, which the `checks` part reports, stops here too. **So does a check with `timed_out` true, reported as timed out at its limit, never as failed,** with its two ways on: run `accept` again, never unasked (a check can be a paid build), or raise the limit, by a `Timeout: <seconds>` line in its section or `checks.timeout` in the base branch's config (at most 1800).

**Then the skills' own cases,** in `cases.md`, when `branches` names it.

## Step 2 — If the diff calls for it, run the slow gate

If `config` sets `commands.build`, run it when any changed path matches `commands.build_when` (a
regex; with none set, always):

```bash
git diff --name-only HEAD | grep -qE '<build_when>' && <build>
```

**On a deep diff (`risk.deep`), run `commands.build` whatever `build_when` says:** a sensitive path
is reason enough. With no slow gate configured, say so, as below.

The gate is meant to be fast, so it can't tell you everything; the slow gate is the repo's slower
answer to the questions only a real build can settle. The process doc says what it covers.

Three things to say in the report rather than paper over:

- **Whether it ran at all.** "Not run, the diff touched nothing `build_when` matches" and "no build
  check configured" are fine answers, and better ones than silence.
- **Its results, by name.** Which tests ran and passed, as it reported them.
- **Anything it built that has no tests.** If the repo's policy says what must carry a test, check
  it here; the review's contract pass decides how serious a gap is.

If the slow gate reports building nothing when the diff clearly changed something it covers, say
so and find out why. Silently building nothing and reporting success is the failure mode here.

## Step 3 — Review the diff — all four passes

Work the review in order: the plugin's guide (`docs.review.guide` from `config`, when it gives
one), then the repo's review doc (`docs.review`), whose blocks stand in for the guide's of the
same heading or lead and add the rest, its own failure classes. Read them if they aren't in
context; when `docs.review`'s `source` is `plugin`, the repo has no review of its own and the
guide stands alone, which is worth saying. Do not skim the diff; read it.

1. **Correctness** — the repo's failure classes, then per requirement (`spec.md` R<n>, or Tier 1's
   Outcome), name its code and its test, with the line whose removal fails it, or its `checks.md`
   check: no code or test, or a test that passes without the code is a `[correctness]` finding.
2. **Contract** — every invariant the policy doc (`docs.policy`) declares that the diff comes near.
3. **Cost & simplification** — as the review defines it.
4. **Context** — whether the docs that give a session its context still tell the truth after this
   diff. This pass is the skill's, not the review's, so it runs whatever review the repo has.
   `preflight`'s **`context`** part from Step 0 lists the docs to weigh (`docs.context`, the base branch's with the change's, plus any `CLAUDE.md` above a changed
   path, each with why) and `stale`: their lines naming a path this diff deletes or renames. Read
   each listed doc, then ask of it (when `branches` names `docs.md`, its `sdlc:docs` reviewer
   answers the first, and this pass asks only the other two):

   - Does it now say something false? Every `stale` line is a yes until shown otherwise.
   - Does the diff add something a future session needs and couldn't find quickly in the code: a
     command, a convention, an invariant a test now enforces, architecture only several files show?
   - Is it already said in another context doc, or in the docstring of the code it is about? Then
     propose a pointer there, never the line: a rule said twice goes wrong where it isn't edited.

   The bar is high on purpose. Not a list of files, not a generic practice, not a restatement of
   what the code plainly says: a context doc that grows with every change stops being read. The
   result is a **proposed edit**, shown as a diff of the doc, or **"no update needed"** with one
   sentence on why. A repo with no context doc gets one proposed only when the diff meets the bar.

Rank findings **Important**, **Nit** or **Pre-existing**, tag each with its pass, cite its
`path:line` and name its class, as the guide's reporting rules say, and **cap nits at 5** — more
than that means the change is too big, and that's the finding. A Pre-existing finding, a fault in
lines this diff neither adds nor changes and doesn't newly reach, never blocks the commit: it is
proposed as a bug of its own in Step 4.

Weigh each Nit under the rubric in the process (`docs.process.guide`, then `docs.process`), its
section on nits, and give
it a theme, the paths it touches, a cost and a value. One whose value is high was never a nit: rank
it Important. One that costs a design call (L) is an idea for `.sdlc/work/inbox.md`, not a nit. One that
is cheap and worth it (S and med) is the one to recommend fixing now, as `fix` below. The rest are
proposed as `[nit]` entries in `.sdlc/work/inbox.md`.

**On a deep diff, a fresh-context review too,** in `fresh.md`, which `branches` names then, and the
security review in `security.md`; the spec's path run end to end in `behaviour.md`; the UI and UX
reviews in `ui.md`; the docs review in `docs.md`; and **the skills' cases' line in the note,** in
`cases.md`, each when named.

**Then write the findings down,** as `.sdlc/work/NNN-slug/findings.md`, from `templates["findings.md"]`
in `config`: one `## F<n>. [<rank>] [<pass>] <title>` section a finding (`important`, `nit` or
`pre-existing`; `correctness`, `contract`, `cost` or `context`), with its `Evidence:`, `Class:` and
`Disposition:` lines, and the `By:` line a branch file names on its reviewer's. This is one of the writes beside `base` and `resolve` this skill makes before its WAIT, by a
named exception to confirm-before-writing, on every run, a run that stops included: it writes
only the change's own uncommitted folder, decides nothing (the WAIT approves every disposition
in it), and the next run rewrites it. It is how a finding fixed between two runs is counted.

- **When `preflight`'s `findings` part holds an earlier run's,** build on it: keep every id, mark
  one this diff no longer shows `fixed`, never raise again one the person answered `wrong`,
  `intentional` or `minor` (they have heard it), and number a new one after the highest id.
- **Each new finding's disposition is the one this skill proposes:** one you recommend fixing
  before the commit, Important or Nit, is `fix`, with a `Fix:` line saying the exact change, when
  that change costs S and touches only files the diff already changes (the review guide's
  reporting rules); an Important one too big for that is `open`, until it is fixed; a Nit
  proposed as a `[nit]` entry, or a Pre-existing one proposed as a bug, is `recorded`; a Nit not
  worth recording is `minor`, with a `Reason:` line. A Pre-existing one is never `fix`: it is
  filed.
- **With no findings at all,** the file is the title and note alone, and says nothing to fix.

## Step 4 — Present findings and the draft commit

Read the file back the way the commit will count it:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py findings <NNN> --shipping
```

A `problems` entry is a section Step 3 wrote wrong: fix the file and run it again. Open with its
`counts` (`2 important, 1 nit, 1 pre-existing`, or "nothing to fix"), then show each finding with
its id, rank, pass, evidence, class and disposition. **The person answers each one:** a
disposition they change (a finding they say is `wrong`, `intentional` or `minor`, with why) is an
"edit the message" answer, and the file is rewritten and read back before the question is asked
again. Then the exact commit message you propose. Match the repo's style, read from
`git log --oneline -10`. When that style names a change's type (`fix: …`), use the words the
process doc's "Seeds, and the changes they become" gives (`feature`, `fix`, `refactor`…, or the
host's own list there). Absent a clear style: imperative, no Conventional Commits prefix, reads
like a changelog entry, with the change folder named in the body:

```
Let a saved draft be reopened from the list

Add the reopen action to the drafts list, and the test that a second
save keeps one draft. See .sdlc/work/003-reopen-drafts/.
```

When `config` says `archive.ids_from: github`, the change's number is its GitHub issue: end the
body with `Refs #NNN` (the number without its padding), so the commit and the issue that will hold
its artifacts link to each other once pushed. `Refs`, not `Closes`: `/sdlc:close` closes the issue
after it has archived into it, through the `Closes #N` its `Close` commit carries.

End the message with this review's findings as a trailer, a line in its last paragraph (beside
`Refs #NNN` when there is one): the `trailer` line `findings` printed, exactly, which reads
`Sdlc-Findings: important=<n> nit=<n> preexisting=<n> correctness=<n> contract=<n> cost=<n>
context=<n>` and then each disposition's count by pass. Never count it by hand. History keeps it,
so `/sdlc:retro` can count what ship catches and what the person made of it; `/sdlc:close` records
the rest of the change's numbers on its own commit.

A finding still `open` (an **Important** one too big to fix inside a yes) means no commit is
offered: Step 5's question asks to fix it and review again, and `sdlc.py ship` refuses while one is
`open` or `fix`. Show each `fix` finding's `Fix:` line with it: that is what a yes approves. When
every `fix` finding is a Nit, the question also offers to commit without fixing them, so show the
`[nit]` entry each would become, its id taken in the `next-entry` call below.

**Pre-existing findings.** Propose each as the bug entry it becomes, with an id from the
`next-entry` call below: `## [<id>] [bug] <title>`, a line or two on what's wrong and its evidence,
then its `Severity:` (one of the process doc's words, as `/sdlc:bug` asks) and `Paths:` lines, and
a first body line `Found by the review of <NNN-slug>.` No `Introduced by:`: that line is for one
confirmed.

**How to recover** (`recover.md`), **agent verdicts** (`factory.md`), **assumed decisions**
(`assumed.md`), **undone items** (`undone.md`) and **issues it closes** (`closes.md`): each when
`branches` names its file.

**Ids.** Take an id for every entry this ship would file in `.sdlc/work/inbox.md`, the new nits, the
pre-existing bugs, the seeds undone items are carried to and the seeds issues are split off as,
all in one call, `<N>` being how many, so no two share one:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py next-entry --count <N>
```

**Nits.** Show the nits proposed, each as the entry it becomes: `## [<id>] [nit] <title>`, a line
or two on what's wrong, then its `Theme:`, `Paths:`, `Cost:`, `Value:` and
`Raised by: <NNN-slug> (<pass>)` lines. Then each nit Step 0 listed that this diff fixed or made
moot, proposed for retirement with a one-line reason, and a `Retired nits:` paragraph in the commit
message after the body, one `- <id>: <reason>` line each. A listed nit the diff doesn't settle
stays, and needs no mention.

**Bugs fixed.** When the intent has a `fixes:` line, name each bug it lists, by id and title from
`.sdlc/work/inbox.md`: `/sdlc:close` deletes those entries in its `Close` commit, and records
each as an `Sdlc-Fixes:` trailer. A listed bug the diff doesn't fix is an **Important** finding:
the line comes out, or the fix goes in.

**Context update.** Show the context pass's result under the findings: each proposed edit as a
diff of its doc, or "no update needed" and why. A doc left saying something false is an
**Important** finding, not a nit.

**Release impact.** Propose the change's `impact:` (`breaking`, `minor`, `patch` or `none`) with
one line of reason, judged from the diff by the process doc's account of releases, if it has one:
what someone holding the previous release has to do differently, can newly do, or merely gets
better. `none` when nothing anyone receives in a release changed. Never infer it from the tier.
Show it under the commit message as `Impact: <part>, because <reason>`.

## Step 5 — WAIT for explicit approval

The script words the question from Step 4's decisions and `findings.md`, and the preview from the
diff and `findings.md`, reading for itself the sensitive paths the diff touches, whether it needed
`How to recover:`, whether the fresh review ran and which findings you recommend fixing, so none is
left out. Pass `--context` when the context pass proposed an edit, `--nits` when nits are added or
retired, `--bugs` when pre-existing findings are filed as bugs, and each issue on `closes:` once,
`--closing N` when this change resolved it, `--split N` when it is split off as a seed:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py preflight <NNN> --question --context --nits --bugs --closing <N> --split <K> --shipping && \
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py preflight <NNN> --preview --shipping
```

Ask exactly what it prints for `--question`. **Its first option, `yes`, is always your
recommendation.** With every clause in and two findings proposed `fix`, it reads:

> `Fix F2 and F4, then commit this, touching sensitive paths <a> and <b>, without the fresh review (<why>), with assumed decisions D2 and D3 confirmed as shown and D4 changed as shown, with how to recover it shown, with the context update shown, the nits shown recorded in .sdlc/work/inbox.md, the bugs shown filed in .sdlc/work/inbox.md, closing #N and #M when it lands and splitting #K off as a seed, and .sdlc/work/NNN-<slug>/ stamped shipped, then update its issue? (yes / fix all 5 first / commit without fixing, recording F2 and F4 as nits / edit the message)`

With nothing proposed `fix`, it opens `Commit this, …`. With a finding still `open`, it offers no
commit: `Fix F1 and F2, then review again? (yes / fix all 3 first / edit the findings)`. `fix all N
first` appears only when more findings could be fixed than you recommend, and `commit without
fixing` only when every `fix` finding is a Nit. From review round 2 (the script counts rounds), when every `fix` finding is a Nit and the round raised no Important, or at round 3, it winds down: `Commit this after review round 2, filing F5 as a nit, …? (yes / fix F5 first / edit the message)`. A refusal names an issue left out, given twice, or
not on `closes:`, or a problem in `findings.md`: settle it in Step 4, then run it again. Never word
the question by hand, nor the preview.

What each answer does (one that fixes runs `sdlc.py preflight <NNN> --shipping` before any edit,
so the board no longer shows ship's question open):

- **`yes` to `Fix …, then commit this`:** Step 6 makes each `Fix:` change, reruns the gate and this
  review, and commits only if all of it comes back clean.
- **`yes` to `Fix …, then review again`, `fix <ids> first` or `fix all N first`:** make the fixes (every finding the
  option names, its size whatever it is), run the gate, rerun Step 3, and ask this question again.
  Nothing commits on this answer.
- **`commit without fixing`, or `yes` to `Commit this after review round …`:** each `fix` finding becomes `recorded`, its `[nit]` entry as shown,
  and Step 6 lands it as it stands.
- **`edit the message`** or **`edit the findings`:** a different set to fix, a disposition changed,
  or the message reworded; the file is rewritten and the question asked again.

Ask it with `AskUserQuestion`: the text before its parentheses as the question, each answer in them
an option in that order, labelled as written, `header` the skill's name, and the commit message
exactly as it will be committed, then `preflight <NNN> --preview`'s output as printed as the
`preview` of each yes option. A preview past 40 lines keeps its approving part and ends "… <k> more
lines in <path>", or "… <k> more lines, shown above" when no file holds them yet. Only a chosen
`yes` (or `yes, …`), or a yes typed in Other, approves; dismissed, empty, timed out or refused is a
no. If the tool is unavailable or refused, ask the same text, answers in parentheses, right after
what the preview holds, and stop.

**Do not commit until the human says go.** Approval is per-invocation, never standing. Never
`git push`, under any circumstances. The approval covers the assumed decisions as shown, the undone
items' dispositions, every finding's disposition, the `Fix:` changes it names, the nits, the bugs,
the context update, `How to recover:` and the release impact too: changing one is an "edit the
message" answer, asked again.

## Step 6 — Land it

**After a yes to `Fix …, then commit this`, fix first** (`fix <ids> first` fixes and asks again, Step 5). Make each `Fix:` change exactly as its line
says, run the gate (Step 1, the acceptance checks too), and rerun Step 3 on the new diff, which
marks each one `fixed` and raises anything new after the highest id. Read it back with `sdlc.py
findings <NNN> --shipping`; its new `trailer` line replaces the one in the approved message, and nothing else
in the message changes. Then, in the landing block below, `ship` takes `--fixed <the ids> --through
<the highest id the question was asked over>`, and refuses unless each reads `fixed` and nothing new
was raised. A failing gate, that refusal, or a fix that needs any other change to the message
(its body, `How to recover:`, an entry) is a stop: show what happened and ask Step 5's question
again. The yes approved the fixes described, not whatever they turned into.

**The change's branch never edits the register** (`config`'s `work.register`,
`.sdlc/work/inbox.md`), and `sdlc.py ship` refuses an uncommitted edit to it. Every entry this ship
files goes, whole, into the change's `.sdlc/work/NNN-slug/entries.md`, committed with it, which
`/sdlc:close` files in its `Close` commit: a `# NNN-slug — entries` title, then a `Retire <id>:
<reason>` line per retired nit, then each `## [<id>] [<tag>] <title>` entry as the register will
hold it. The seed `idea:` names and the bugs `fixes:` names are never listed: close reads them.

First the assumed decisions (`assumed.md`), the undone items (`undone.md`), then the issues it
closes (`closes.md`), each exactly as approved, when `branches` names its file.

Then the nits and the pre-existing bugs, exactly as approved, into `entries.md` (`Write` it first
with its title when missing). `findings.md` is already as approved: nothing here edits it.

Then make the approved context edits, exactly as shown, in this checkout: they land in the same
commit as the code they describe.

Then set the approved impact on the `impact:` line of `intent.md`'s frontmatter. `sdlc.py ship` refuses without one.

If the change came from a `.sdlc/work/inbox.md` seed and the built thing deviated from the sketch, say
how in `notes.md`, starting it from `templates["notes.md"]` in `config` if the change has none.
`Write` is for those files only, `findings.md` in Step 3, and `entries.md`'s first time: everything else this step
changes already exists, and is edited in place. Never delete the seed's entry by hand: close does.

**When `config`'s `git.attribution` is `false`**, the commit carries the approved message and
nothing more: no `Co-Authored-By:` line naming an agent and no "Generated with" line, whatever the
harness's own guidance says. The host chose that at setup, and a `.claude/settings.local.json` can
still turn the harness's lines back on.

Then, with a `--leave <path>` for each path Step 0 set apart, an `--add <path>` for each untracked
one it kept, `--confirmed D2,D3` for the defaults the yes confirmed (`assumed.md`), and
`--fixed F2,F4 --through F5` after a yes that fixed:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py ship <NNN>   # stamps and stages
git status --short                                                           # confirm nothing unrelated got staged
git commit -m "<approved message>"
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py sync <NNN>   # the issue, as committed
```

`sync` rewrites the change's issue from the committed folder: `stage: shipped`, the impact, the
commit. "Nothing to sync" is fine. A failure never undoes the commit: report what it printed, and
that `sdlc.py sync <NNN>` can be rerun; `/sdlc:close` renders the issue a last time anyway.

`ship` stamps the folder shipped, says what close will retire (the seed `idea:` names, each bug
`fixes:` names) and file from `entries.md`, and stages what the change owns but the paths left
out: its tracked edits, the untracked files `--add` names, its folder (`entries.md` with it), the
context docs it edited, and any `.sdlc/last-id` its `new` wrote (the counter, which reaches `main` this way). It prints each path it staged, and never commits. The
commit message names `NNN-slug`, which is how the commit and its folder find each other.

If `ship` refuses over an undone item or a ledger line, one was missed: give it the disposition the
human approved. If there isn't one, stop and ask; never tick it to get past the refusal. The same
goes for the impact: set the one approved, never one picked to get past it. Two seeds sharing the
`idea:`'s title, a left-out path already staged, or an untracked file neither flag names, is a
refusal before anything is written: say which and stop, and ask about an untracked file as Step 0
does.

**Read what was staged before committing.** Confirm everything Step 0 flagged as unrelated is still
unstaged. A generated or ignored file in the staged list means the ignore file lost a rule: say
so rather than commit it.

## Step 7 — Report and stop

Report: the commit sha and subject, which checks ran and their results, each acceptance check by
name and its result, passed, failed or timed out (or that the change has none), whether the slow gate ran and what it said, how many findings there were by rank and pass and what became of each, the fixes made inside the yes and what the rerun said of them, whether the diff was deep and the fresh reviewer ran (and how many of its findings held), which passes `branches` named (security, behaviour, UI, UX) ran or were skipped and why, the bugs filed by id, which context docs were updated (or
that none needed it), the release impact recorded, each undone item and where it went (the seed's
title, or dropped and why), the nits recorded and retired by id, and anything else deliberately
deferred. Be explicit that nothing was pushed and nothing was deployed.

Say what ran and what didn't. A report that implies more was verified than was is worse than
useless.

If the change was built in its own worktree (`git rev-parse --git-dir` differs from
`--git-common-dir`), end the report with the next step: **`/sdlc:close NNN`**. It brings the
session back to the main checkout, fast-forwards `main`, mirrors the change to the tracker, takes
its folder off `main` in a commit, removes the worktree and branch, and hands over whatever
cleanup the repo names for a closed change. This skill never merges.

## Out of scope

- `git push`, opening a PR, tagging a release, merging into `main`. Never.
- Deploying anywhere. Whatever path the process doc names for that is separate from this skill.
- Fixing findings. This skill surfaces them; fixing is the human's call and a separate turn.
