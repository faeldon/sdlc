# Features

Every feature a host gets from the `sdlc` plugin and its optional factory (`sdlc-factory`), each
with a one-line definition in the plugin's own words, the file that specifies it, and the features
it depends on. `docs/PROCESS.md` draws the loops these run in. This map is kept by hand and
checked against the code by `tests/test_feature_map.py`: a stage, tier, impact, nit cost or value,
review pass, skill, board column or trailer the code fixes with no entry here fails it. Every
script command and config key is listed with its use by `sdlc.py retro`'s `surface`, not here
(`docs/REFERENCE.md`, *Retrospectives*).

Each entry reads `term`: definition. Specified: the file that says it. Depends on: other entries.

An entry a Claude Code built-in overlaps carries an overlap marker just before `Specified:`:
``Overlaps: `<kind>:<name>` (<state>)``, comma-separated, the kind `cli`, `flag`, `tool`,
`command` or `agent`, the state `unevaluated`, `keep` or `wrap`. `sdlc.py retro`'s `harness`
reads each marker against this install's snapshot and proposes an evaluate seed for an
`unevaluated` one the snapshot shows (`docs/REFERENCE.md`, *Retrospectives*).

```mermaid
graph LR
  vocab["Vocabulary"]
  skills["Skills"]
  stages["Stages"]
  tiers["Tiers"]
  impacts["Impacts"]
  nits["Nits"]
  passes["Review passes"]
  board["The board"]
  docs["Tracking documents"]
  trailers["Trailers"]
  figures["The retro's figures"]
  skills --> stages
  skills --> docs
  stages --> tiers
  stages --> docs
  tiers --> docs
  passes --> nits
  passes --> docs
  impacts --> stages
  nits --> docs
  board --> stages
  board --> docs
  trailers --> skills
  trailers --> stages
  figures --> trailers
  figures --> docs
  skills --> vocab
  stages --> vocab
  docs --> vocab
```

## Vocabulary

- **`change`**: one piece of work with a number and a slug (`NNN-slug`), its folder under `.sdlc/work/`, its branch and its worktree, from `/sdlc:intent` until close or drop. Specified: `guide/process.md`. Depends on: `intent.md`.
- **`seed`**: an entry in the register, tagged `[idea]`, `[bug]` or `[nit]`: a change request no change has taken up yet. Specified: `docs/REFERENCE.md`. Depends on: `inbox.md`.
- **`gate`**: the host's commands a change must pass before it moves on, judged by their exit and never by a person: `[commands] check`, and the slow gate when the diff calls for it, run by `/sdlc:ship`, `sdlc.py gate` and the factory's `gate`. Never a person's yes, which is an approval. Specified: `guide/process.md`. Depends on: nothing.
- **`slow gate`**: `[commands] build`, the second gate, for what needs real services, data or time: run when a changed path matches `commands.build_when`, on a deep review whatever it says, and once at a factory train's tip. Specified: `guide/process.md`. Depends on: `gate`.
- **`skills' cases`**: a host's own paid eval suite for its skills, `[cases]` `scope` and `run`: scored, scoped by the diff (`scope`, offline and free, picks the cases and a cap in dollars), asked before each run, its cap shown and never enforced, and run by `sdlc.py run-cases` alone, whose note ship and the landing show rather than block on. Never the slow gate, which runs unasked. Specified: `docs/REFERENCE.md`. Depends on: `/sdlc:ship`, `slow gate`.
- **`land deploy`**: a host's deploy of a landed change, `[commands] land_deploy` with `{id}`, which `sdlc.py close` runs once from the main checkout after the push and before the cleanup, never retried, and nothing read into what it prints: done (exit 0), or `deploying` (under close's lock for its life) or `stopped` (with its exit, or why it never ran, and its last lines as printed), or `waiting` on the person for an exit `[commands] land_deploy_handover` lists, the one outcome that reads its output, for the person's command in one JSON line, shown and never run. Kept in `sdlc-deploy.json` in the git common dir until it is done or the person runs `sdlc.py deployed <NNN>`, and while it is kept, close refuses the next change; status and the board show a running deploy under Landing and any other under Needs you. A factory train stops after a close whose deploy stopped or waits on the person, and autopilot ends its run. Specified: `docs/REFERENCE.md`. Depends on: `/sdlc:close`, `Needs you`.
- **`proposed change`**: a shipped change waiting on its pull request, where `[git] land = "pr"`: `sdlc.py close` pushed its branch with its `Close` commit and opened the pull request, GitHub merges it by rebase under the team's rules, and a later close finishes it. `sdlc.py pr-check` lists what a repo needs first. `status` and the board say what GitHub says of it now (the review, its CI, a conflict, behind its base, merged) and the step that moves it on, each reading it at most once every five minutes. Never landed until it has merged. Specified: `docs/REFERENCE.md`. Depends on: `change`, `/sdlc:close`.
- **`allow-auto-merge`**: `sdlc.py allow-auto-merge --repo <owner/name>`, which turns on GitHub's *Allow auto-merge* for the whole of that repo, the one setting on GitHub the plugin changes: run by `/sdlc:setup` alone, after a yes whose question named it and the repo, where a `pr` answer or the pull request defaults drafted `[git] direct = "admin"`, with or without setup's commit. Refused, with nothing changed, off the GitHub tracker, below admin or where GitHub reads another repo from the checkout, naming where a person turns it on; git can't undo it. In neither `READ_ONLY` nor the allowlist. Specified: `docs/REFERENCE.md`. Depends on: `/sdlc:setup`, `proposed change`.
- **`checkout`**: `sdlc.py checkout <NNN>`, which makes the worktree of a change whose branch is on the remote, so it goes on from this machine: it checks that the branch holds the change, makes close's record of a pull request it waits on, and runs `[commands] worktree_setup`. `/sdlc:status` names it under `■ On the remote`, and the board in a section of that name, with what GitHub says of each teammate's open pull request and its link where `[git] land = "pr"`. It never pushes, moves a branch or claims a number. Specified: `docs/REFERENCE.md`. Depends on: `change`, `worktree`, `proposed change`, `/sdlc:status`.
- **`WAIT`**: the one step in a writing skill where it stops and asks the person a literal question in a dialog; only a chosen yes lets it write. Specified: `guide/process.md`. Depends on: nothing.
- **`approval`**: a person's yes at a WAIT, the only thing that lets a writing skill write; never a gate, which runs a command. A factory landing's WAIT approves itself only on a batch with no risk signal. Specified: `guide/process.md`. Depends on: `WAIT`.
- **`acceptance checks`**: the commands a change's `checks.md` holds, each proving what only a revert could break, run by `sdlc.py accept` at ship and at a landing; called "acceptance" after a doc's first use and on labels. Never a person's yes, and never the gate. Specified: `docs/REFERENCE.md`. Depends on: `change`.
- **`precheck`**: the factory build's step that clears a change's acceptance checks before it is handed back to `stage: test`, running them only when every command is on the read-only list and holding them otherwise, so the landing's question shows them passed and the train runs them only again as stacked. Never a landing step, and never `accept`, which stays the landing's. Specified: `plugins/factory/README.md`. Depends on: `acceptance checks`, `factory`.
- **`vet`**: `sdlc.py vet`, which checks each change folder against its tier and stage, the artifacts it owes and their frontmatter, and with `--strict` exits 1 on a problem. It runs no command of the host's, so it is never a gate. Specified: `docs/REFERENCE.md`. Depends on: `change`.
- **`arbiter`**: the factory agent that weighs each round's findings, keeping or dropping each change a reviewer asked for against the code, before the builder reworks; its answers are the round's `verified.md`. Never the approver, which decides the whole change at the end. Specified: `plugins/factory/README.md`. Depends on: `factory`, `finding`.
- **`verification`**: the umbrella for did we build it right: the gates, the reviews, the arbiter and the acceptance checks together. Specified: `guide/review.md`. Depends on: `gate`, `acceptance checks`, `arbiter`, `finding`.
- **`validation`**: did we build the right thing: the milestones and the product's outcomes, which the retro judges. Never a check of the code. Specified: `guide/process.md`. Depends on: `retro`, `direction`, `outcome`.
- **`stop`**: any time a change's session waited on the person: an approval, a question, or an extra reply; counted at close against the approvals the change owed. The metrics' own names for it (the stop kind `gate`, `Sdlc-AfterGate`, the `gate=` count) keep their names. Specified: `scripts/metrics.py`. Depends on: `approval`, `Sdlc-Stage`.
- **`finding`**: one thing a review raised about a change, ranked important, nit or pre-existing, with its evidence and what was done about it. Specified: `templates/findings.md`. Depends on: `findings.md`.
- **`nit`**: a finding approved unfixed, kept in the register with its cost and value, so later changes pay it down. Specified: `guide/process.md`. Depends on: `finding`, `seed`.
- **`impact`**: what a change does to someone holding the previous release, settled at ship; a release takes the highest. Specified: `guide/process.md`. Depends on: `change`.
- **`proposed:`**: the proposed intents a change opens, on its intent (`proposed: [I3]`), written by `/sdlc:intent I3` from a `- I3.` line of the direction doc, which the next retrospective's follow-through reads to score the proposal. Specified: `scripts/retro.py`. Depends on: `intent.md`, `direction doc`.
- **`origin:`**: where a change's finding came from, on its intent: `host`, found using the plugin in another repo, or `self`, found working on this one; never which repo, and unknown with no line. Specified: `scripts/sdlc.py`. Depends on: `intent.md`, `seed`.
- **`filed notes`**: the design notes of an idea or bug with more to it than its entry says, drafted by `/sdlc:idea` or `/sdlc:bug` when it is filed, shown in the filing question, and kept in `.sdlc/reports/notes/<id>.md` in the main checkout, never committed. The change that takes the seed takes them (`sdlc.py take-notes`, or the factory's `seed` and `open-seed`), a drop puts them back, and retiring the entry or landing the change removes them. Not a change's `notes.md`. Specified: `docs/REFERENCE.md`. Depends on: `seed`, `/sdlc:idea`, `/sdlc:bug`.
- **`landed`**: committed on the base branch: a change's own commit, then its `Close` commit. Specified: `docs/REFERENCE.md`. Depends on: `change`, `Sdlc-Landed`.
- **`retro`**: the outermost loop: a look across every change and release since the last retrospective, ending in one `Retrospective` commit. Specified: `guide/process.md`. Depends on: `change`, `direction`.
- **`direction`**: the doc of goals, milestones and the next major release that the retro keeps. Specified: `templates/direction.md`. Depends on: `outcome`.
- **`outcome`**: a line of the product doc saying what users get, which goals and changes cite and the retro scores. Specified: `defaults/PRODUCT.md`. Depends on: nothing.
- **`drift`**: what a newer plugin changed in a doc setup copied, told apart from what the host changed, so setup can propose a refresh. Specified: `docs/REFERENCE.md`. Depends on: `/sdlc:setup`.
- **`guide passage`**: the few lines `/sdlc:setup` drafts into a repo's guide file (`AGENTS.md` or `CLAUDE.md`, never one that only imports another) saying a change starts with `/sdlc:intent`, Tier 0 aside, and naming the process doc; `readiness` reads it as there once a guide file names `/sdlc:intent` in any words, setup offers it once, and `[docs] guide_passage = false` is the host's no. Specified: `docs/REFERENCE.md`. Depends on: `/sdlc:setup`, `Tier 0`.
- **`tune`**: `sdlc.py tune`, which prints each config key with its value, its default and the figures the last 30 closed changes hold for it, each with its `n` or why it is unmeasured. `/sdlc:setup tune` reads it and proposes config edits, seeds for the code a key needs, and bugs in the plugin. Read-only, and it runs no host command. Specified: `docs/REFERENCE.md`. Depends on: `/sdlc:setup`, `retro`, `seed`.
- **`worktree`**: the checkout a change is worked in, at `.claude/worktrees/NNN-slug`, so the main checkout stays clean. Overlaps: `flag:--worktree` (keep). Specified: `guide/process.md`. Depends on: `change`.
- **`factory`**: the optional `sdlc-factory` plugin, which builds and reviews a change with agents in rounds and lands a batch as a train. Overlaps: `tool:Workflow` (keep), `cli:agents` (keep), `cli:stop` (keep), `flag:--bg` (keep), `tool:SendMessage` (keep), `tool:ListAgents` (keep), `tool:TaskStop` (keep), `tool:Monitor` (keep). Specified: `plugins/factory/README.md`. Depends on: `change`, `gate`.
- **`parked`**: a factory change waiting on a host resource its check said is held (the base branch's `[park] exit`), with what is held, by whom, its next retry and a deadline the host can't move; past the deadline it stops for the person. Never a red gate, and never a decision to answer. Specified: `plugins/factory/README.md`. Depends on: `factory`, `gate`.
- **`tell`**: the person's words written into a running factory change's `decisions.md` while it builds, by `factory.py tell`: a direction (`- [x] R<n> (person, direction): …`), or their answer to a finding an agent raised (`- FINDING:`). With `--clarified`, the line holds a text the supervisor worded and the person approved as shown, and their own words go on a `  - CLARIFIED FROM:` line under it, which no ledger reader matches. The write is recorded as the person's, so an agent session running meanwhile is never stopped for it; never an agent's, which it refuses. Specified: `plugins/factory/README.md`. Depends on: `factory`.
- **`instruct`**: the person's instructions about the factory's queue, across changes or before a change exists (*land 430 alone first*, *refactor the deploy handling*), recorded through `/sdlc-factory:instruct` and kept by `factory.py instruct` in the supervisor ledger, `sdlc-factory-supervisor.jsonl` in the git common dir: their words from a file, free form and of any length, an optional rank (`--rank`, 1 at the top, a focus item; none, a standing instruction), optional how-to-check words from a second file, stored unread, and the ids they name, if any; with `--clarified`, the words are a text the person approved as shown and their own words, from a third file, go in `clarified_from`. `instruct --set` re-ranks a line, gives it new how-to-check words or a new name, or clears either (`--clear`); `--close` ends one. It records and never acts; status, the board, `start` and the landing's `released` show the open lines, ranked first. Never an agent's, which it refuses. Specified: `plugins/factory/README.md`. Depends on: `factory`, `tell`.
- **`orienting`**: the supervisor's own prompt, `plugins/factory/prompts/orienting.md`, which the build and land skills name and no agent is sent: its goal, the reads that start each update, the update after every turn that did work, in the layout of `/sdlc:status`'s report, which holds the order of picks, and the facts only the session knows. The one hook in the factory's `hooks/hooks.json`, at a session's start after a context summary (`instruct --hook`), prints it whole, then the open instructions. Specified: `plugins/factory/README.md`. Depends on: `instruct`.
- **`amend`**: the second fixed edit of an approved Tier 2 spec, beside moving a requirement to Verification: one numbered requirement added, marked `(added by D<n>)`, by `factory.py amend`, only on the person's blocking answer starting `add a requirement:`. Never an agent's or autopilot's. Specified: `plugins/factory/README.md`. Depends on: `factory`, `Tier 2`.
- **`rewrite`**: the third fixed edit of an approved Tier 2 spec, beside `amend` and moving a requirement to Verification: one requirement changed to the person's words, marked `(changed by D<n>)`, or struck through, marked `(dropped by D<n>)`, its number kept either way, by `factory.py rewrite`, only on the person's blocking answer starting `change R<n> to:` or `drop R<n>`. Never an agent's or autopilot's. Specified: `plugins/factory/README.md`. Depends on: `factory`, `Tier 2`.
- **`command-run`**: the wrapper each factory session's `CLAUDE_CODE_SHELL_PREFIX` hands every shell command to, since agents hold per command by default: a Bash call, a heredoc or a `<` redirect included, holds an agent's slot of the machine's pool for as long as it runs, its output and exit passed through unchanged, and past its wait never runs; a piped call also has its final pipeline's stage exits recorded in the session's evidence record, changing nothing the command does; a slot-free read (a call that only reads inside the checkout, or a regular file outside it, by the acceptance checks' read-only list, `sed -n` by line number or `ls`) runs at once and takes no slot, and anything that is no Bash call runs unheld. Where it can't be relied on, the session holds its slot whole, as before. Specified: `plugins/factory/README.md`. Depends on: `factory`.
- **`command-timeout`**: the `PreToolUse` hook a per-command session is given, which raises a Bash call's own `timeout` by its wait for a slot, changing nothing else and deciding no permission. Specified: `plugins/factory/README.md`. Depends on: `command-run`.
- **`sweep`**: `factory.py sweep`, the read-only reading of each factory change at `stage: build`: the step its supervisor would take now, whose step that is, whether an `agent`, `gate`, `check` or `precheck` is running on it (its busy lock), and since when it has been idle (`runs/owed.md`, which each factory command writes as it ends); stalled when the step is the supervisor's, nothing runs and it has been idle more than ten minutes. Beside them, the change's live agent session from one `claude agents --json` a sweep, and a `disagree` line where the lock and the session differ, which the supervisor tells the person and which never votes. The build skill reads it after a context summary. Specified: `plugins/factory/README.md`. Depends on: `factory`.
- **`trial`**: a temporary trial of Claude Code's `/code-review` beside the factory's code reviewer, on while the base branch's `.sdlc/factory.toml` sets `[trial] code-review = true`: a change's first full review round, never autopilot's, runs both on Opus, `/code-review` in a scratch clone once our reviewer's reply is filed, retried once and never a stop; the arbiter weighs both sets blind and marks each `code` change `important`, `minor`, `false`, `spec` or `same`, only `important` reworked and `minor` and `spec` carried to `notes.md`. `factory.py trial` prints each reviewer's figures from the run records, the count and the spend, and the rule's result once 30 changes count; `trial --sample` prints the blind sample to judge first. It ends by itself after 30 counted changes or $150 of its own spend, and nothing acts on its result. Specified: `plugins/factory/scripts/trial.py`. Depends on: `factory`, `arbiter`, `/sdlc-factory:build`.

## Skills

- **`/sdlc:intent`**: opens a change: interviews the person, drafts `intent.md`, and creates the change's number, branch and worktree after its WAIT. Specified: `skills/intent/SKILL.md`. Depends on: `intent.md`, `seed`.
- **`/sdlc:spec`**: turns a Tier 2 intent into `spec.md`'s numbered requirements and design. Specified: `skills/spec/SKILL.md`. Depends on: `intent.md`, `spec.md`.
- **`/sdlc:ship`**: runs the gate, reviews the diff in its passes, writes `findings.md`, and commits the change with its folder. Overlaps: `command:code-review` (keep), `command:ship` (unevaluated), `command:steward` (unevaluated). Specified: `skills/ship/SKILL.md`. Depends on: `gate`, `findings.md`, `correctness`.
- **`/sdlc:close`**: lands a shipped change on the base branch, mirrors it to the tracker, removes its folder in a `Close` commit with its measured trailers, and cleans up. Overlaps: `command:ship` (unevaluated), `command:steward` (unevaluated). Specified: `skills/close/SKILL.md`. Depends on: `stage: shipped`, `Sdlc-Totals`.
- **`/sdlc:drop`**: records why a change won't ship and closes it as a `Drop` commit that keeps the base branch's files, or, where `[git] land = "pr"`, with no commit: its closed issue is the record, and `refs/sdlc/dropped/<NNN-slug>` keeps its commits in that clone. Specified: `skills/drop/SKILL.md`. Depends on: `stage: dropped`.
- **`/sdlc:status`**: reports the person's ranked instructions, where every open change stands and their next steps, numbered, each with its command; with the factory enabled, its side file `factory.md` adds when to land and what overlaps. Where `[git] land = "pr"`, it also lists the open pull requests no change owns (a bot's, a fork's, a teammate's that isn't a change), the person's first, under `■ Pull requests no change owns`, and the board shows them in a section of that name, never as a change's card. Read-only. Specified: `skills/status/SKILL.md`. Depends on: `change`.
- **`/sdlc:idea`**: files, edits or retires an idea in the register (`--retire <id> <reason>` retires one straight away), committed alone on the base branch (or, with the register on GitHub issues, written there), and keeps its design notes when there is more to say. An unclear idea nobody discussed is offered a grilling first, in plain-text rounds of decisions, each with a recommended answer, its facts looked up by Explore agents; an idea better as several seeds is split, and one yes files them all in one `File <id>, <id>` commit. With `--groom`, it checks every open seed whose code moved against the code as it is now (`sdlc.py groom` gives the facts) and proposes keeping, rewording, retiring or retagging each, and a theme for every idea and bug with none, behind one yes, listing the seeds nobody ranked for the person to rank. Specified: `skills/idea/SKILL.md`. Depends on: `seed`, `inbox.md`, `filed notes`.
- **`/sdlc:bug`**: files, retags or retires a bug in the register (`--retire <id> <reason>` and `--retag <id> <tag>` do it straight away), with its severity and the change that introduced it, and keeps its design notes when there is more to say. Specified: `skills/bug/SKILL.md`. Depends on: `seed`, `inbox.md`, `filed notes`.
- **`/sdlc:review-pr`**: has ship's reviewers read a teammate's pull request, where `[git] land = "pr"`, drafts one review with each finding on its line, and posts it once, as the person, with the verdict their yes picks: comment, request changes or approve. The post is `post-review`, a command of its own that no skill rule grants, so Claude Code asks before the post in the modes that ask. Never merges, never runs the pull request's code, never proposes an approval. Specified: `skills/review-pr/SKILL.md`. Depends on: `proposed change`, `finding`, `ship-security`, `ship-docs`.
- **`upstream bug`**: a bug in the plugin met in a host, filed by `/sdlc:bug` as a public issue on the plugin's repo (`sdlc.py upstream`), from an allowlist with the host's specifics cut, after the exact body is shown, and once; `/sdlc:triage` reads it as from a host. Specified: `skills/bug/SKILL.md`. Depends on: `/sdlc:bug`, `/sdlc:triage`, `origin:`.
- **`/sdlc:triage`**: reads the issues people filed and proposes a verdict for each: an idea, a bug, an open change's `closes:`, or closed. It says how many pull requests no change owns wait on the person, and gives none a verdict. Specified: `skills/triage/SKILL.md`. Depends on: `seed`, `Sdlc-Triaged`.
- **`/sdlc:health`**: runs the repo's scans and tiers each finding: report, fix inline, or write an intent. Specified: `skills/health/SKILL.md`. Depends on: `/sdlc:intent`.
- **`/sdlc:release`**: proposes a version from the closed changes' impacts, bumps, writes the notes and tags. Specified: `skills/release/SKILL.md`. Depends on: `impact`, `landed`.
- **`/sdlc:publish`**: pushes the release and its tag, then runs the host's publish command. Specified: `skills/publish/SKILL.md`. Depends on: `/sdlc:release`.
- **`release units`**: `[[release.unit]]`, the parts of a repo released apart, each on its own version, tag and changelog section, from the landed changes whose diff touches its paths. Specified: `docs/REFERENCE.md`. Depends on: `/sdlc:release`, `landed`.
- **`proposed release`**: a release waiting on its pull request, where `[git] land = "pr"`: `/sdlc:release` pushed its commit as `sdlc-release` and opened the pull request, GitHub merges it by rebase, and a later release tags the merged commit. It has no tag until then. Specified: `docs/REFERENCE.md`. Depends on: `/sdlc:release`, `proposed change`.
- **`/sdlc:retro`**: runs the retrospective's passes over history and commits the direction doc, the register and its report. Specified: `skills/retro/SKILL.md`. Depends on: `retro`, `surface`.
- **`/sdlc:survey`**: reads the costliest test files and the code units they pay for, from the last committed retrospective report's rows and git (`sdlc.py survey`, which runs no host command), behind one question that prices the agent runs: Explore agents read each test file, the test harness and each unit ranked by the `--unit` the person names, and a second one tries to refute each finding and corrects its figure. Its report under `.sdlc/reports/` holds a Tests list and a Code list, and it prints one `/sdlc:idea` line per theme, a code theme before the tests it costs, filing nothing. With no cost rows it reads the drifted tests and proposes no structure seed. Specified: `skills/survey/SKILL.md`. Depends on: `/sdlc:retro`, `/sdlc:idea`.
- **`/sdlc:setup`**: sets a repo up for the plugin, or refreshes what an update changed under it, and commits what it wrote behind its one yes; with `tune`, it fits the settings to what the repo's history shows; with `register`, it moves the register from its file to GitHub issues, every entry under its own id, in one commit. Specified: `skills/setup/SKILL.md`. Depends on: `drift`, `process doc`, `tune`.
- **`/sdlc:uninstall`**: takes setup's files and lines back out of a repo. Specified: `skills/uninstall/SKILL.md`. Depends on: `/sdlc:setup`.
- **`/sdlc:update`**: prints the steps that take a newer release in this repo (`sdlc.py update`), and runs its `claude plugin update` commands after its WAIT. Specified: `skills/update/SKILL.md`. Depends on: `/sdlc:setup`, `the update check`.
- **`the update check`**: the plugin's one hook, at a session's start: it prints one line when a newer release is out (`sdlc.py update --hook`), else when this repo's setup has something to draft, checks at most once a day, and only advises. `/sdlc:status` repeats the line. Specified: `hooks/hooks.json`. Depends on: `/sdlc:status`.
- **`output checks`**: what `sync`, `ship`, `close` and `inbox-commit` refuse before writing, wherever the change or entry was written: an intent without its `origin:`, its `serves:` (with a product doc), a filled Problem, Outcome or a Tier 1's Approach, or with a template prompt line left; a Tier 2's spec or plan unwritten; a register entry without its kind's lines. Each gap names the skill step that supplies it, and `vet` reports them. Specified: `scripts/sdlc.py`. Depends on: `intent.md`, `inbox.md`.
- **`/sdlc:dashboard`**: opens the board in a browser. Specified: `skills/dashboard/SKILL.md`. Depends on: `Planned`.
- **`/sdlc-factory:build`**: adds a change to the supervisor, or, given a seed's register id, drafts its intent (and a Tier 2's spec) privately and opens the change only after the one yes: the builder plans and builds it, reviewers check it in rounds, and an approver decides; with the `trial` on, round 1 runs `/code-review` beside the code reviewer too. Overlaps: `command:code-review` (keep). Specified: `plugins/factory/skills/build/SKILL.md`. Depends on: `plan.md`, `decisions.md`, `factory`.
- **`/sdlc-factory:decide`**: walks the person through a change's open decisions and records their answers. Specified: `plugins/factory/skills/decide/SKILL.md`. Depends on: `decisions.md`.
- **`/sdlc-factory:spike`**: settles an open seed's question by trying, just before its spec, in a session the person starts (with ultracode on if they choose), moved into a throwaway checkout of the base branch, `.claude/worktrees/spike-<id>` on `sdlc-spike/<id>`, which no reader takes for a change; its suite runs through `factory.py spike <id> --check`, in the machine's pool. Behind one question it appends a `From a spike` section to the seed's filed notes, which the spec-writer reads once the seed is built, records its tokens and minutes from the transcripts on its branch (`sdlc.py branch-figures`), which `open-seed` carries to the change and close reports as `Sdlc-Spike`'s seed keys, and removes the checkout and branch. Not on an open change, where `stage: spike` serves. Overlaps: `tool:Workflow` (keep). Specified: `plugins/factory/skills/spike/SKILL.md`. Depends on: `seed`, `filed notes`, `factory`.
- **`/sdlc-factory:instruct`**: records what the person says about the factory's queue as one line of the supervisor ledger, or renames, re-ranks, re-checks or closes a line, each behind a question that shows the line as it will be recorded; with no words, lists the open lines. Specified: `plugins/factory/skills/instruct/SKILL.md`. Depends on: `instruct`, `factory`.
- **`/sdlc-factory:land`**: lands a batch of ready changes as one train: each shipped and closed in order, the gate run at the tip. Overlaps: `command:ship` (unevaluated), `command:steward` (unevaluated). Specified: `plugins/factory/skills/land/SKILL.md`. Depends on: `/sdlc:ship`, `/sdlc:close`, `Sdlc-Landed`.
- **`/sdlc-factory:autopilot`**: runs the factory from seed to landing while the person is away, behind one approval of the run's goal (from the direction doc, a register theme, or the person's own) and bounds: it plans the register's seeds toward that goal, leaving one already fixed or wrong for the person, opens those it takes, builds each once what it depends on has landed, answers escalated calls on their defaults as its own, holds what touches a guard or a contract, and lands the rest in batches, until a budget, the dollar cap or the hours run out, then writes a summary to review. A run whose loop's process ended is carried on by `factory.py autopilot --resume`, which a local scheduled task may call at any time: it never begins or reopens a run, and starts no loop while a step of the stopped one still works. Overlaps: `command:schedule` (keep). Specified: `plugins/factory/skills/autopilot/SKILL.md`. Depends on: `/sdlc-factory:build`, `/sdlc-factory:land`, `Sdlc-Landed`, `decisions.md`.
- **`/sdlc-factory:eval`**: replays the factory's reviewers on the diffs that let real bugs through, and scores which would have caught each. Specified: `plugins/factory/skills/eval/SKILL.md`. Depends on: `seed`, `factory`.
- **`/sdlc-factory:tune`**: puts each `.sdlc/factory.toml` setting beside what the factory's own run records show over the last 30 closed changes (`factory.py tune`, read-only: each reviewer's kept and dropped lines, rounds by depth, each role's spend by model and effort, the machine's waits, train sizes and moves; and, from one run of `sdlc.py tune`, the figures of the core keys a run turns on, its report pointing to `/sdlc:setup tune` for them), each figure with its `n` and `few` below 5, and behind one question edits the file and commits it alone through `sdlc.py setup-commit` (`tune --commit`); a seed or a bug it finds is a line for the person to type. Specified: `plugins/factory/skills/tune/SKILL.md`. Depends on: `factory`.
- **`/sdlc-factory:review`**: reviews code no change touches and proposes what it finds as bugs. Specified: `plugins/factory/skills/review/SKILL.md`. Depends on: `seed`, `factory`.

## Stages

- **`stage: plan`**: an intent is written; nothing designed or built yet. Specified: `guide/process.md`. Depends on: `intent.md`.
- **`stage: spike`**: exploration meant to be thrown away, entered from any stage and left by setting the stage it left; owes nothing. Specified: `scripts/sdlc.py`. Depends on: `change`.
- **`stage: design`**: a Tier 2's spec is being written. Specified: `guide/process.md`. Depends on: `spec.md`.
- **`stage: build`**: the code is being written, to `plan.md` for a Tier 2 built by hand. Specified: `guide/process.md`. Depends on: `plan.md`.
- **`stage: test`**: built; the gate and the acceptance checks are run, and a factory run waits here for its landing. Specified: `guide/process.md`. Depends on: `gate`.
- **`stage: ship`**: reviewed and being committed by `/sdlc:ship`. Specified: `guide/process.md`. Depends on: `/sdlc:ship`.
- **`stage: shipped`**: committed on its branch, ready for close. Specified: `scripts/sdlc.py`. Depends on: `/sdlc:ship`.
- **`stage: dropped`**: won't ship; the reason is in its intent. Specified: `scripts/sdlc.py`. Depends on: `/sdlc:drop`.

## Tiers

- **`Tier 0`**: trivial: a typo or a one-line fix; no folder, committed directly. Specified: `guide/process.md`. Depends on: nothing.
- **`Tier 1`**: small: `intent.md` alone, its Approach standing in for spec and plan. Specified: `guide/process.md`. Depends on: `intent.md`.
- **`Tier 2`**: substantial: `intent.md`, `spec.md` and `plan.md` (a factory build's plan its builder's choice), for anything a live consumer or an invariant is near. Specified: `guide/process.md`. Depends on: `intent.md`, `spec.md`, `plan.md`.

## Impacts

- **`impact: breaking`**: someone holding the previous release has to change what they do. Specified: `guide/process.md`. Depends on: `impact`.
- **`impact: minor`**: they can do something new. Specified: `guide/process.md`. Depends on: `impact`.
- **`impact: patch`**: they do the same things, working or described better. Specified: `guide/process.md`. Depends on: `impact`.
- **`impact: none`**: they receive nothing different. Specified: `guide/process.md`. Depends on: `impact`.

## Nits

- **`Cost: S`**: one sitting and a few lines. Specified: `guide/process.md`. Depends on: `nit`.
- **`Cost: M`**: a test or several files. Specified: `guide/process.md`. Depends on: `nit`.
- **`Value: med`**: a user or host could hit it on an edge case. Specified: `guide/process.md`. Depends on: `nit`.
- **`Value: low`**: only a reader of the code notices. Specified: `guide/process.md`. Depends on: `nit`.

## Review passes

- **`correctness`**: does the change do what its intent or spec's requirements said. Specified: `guide/review.md`. Depends on: `finding`.
- **`contract`**: does it stay inside the invariants the policy doc names. Specified: `guide/review.md`. Depends on: `finding`.
- **`cost`**: could it be simpler, reuse more, or cost less to run. Overlaps: `command:simplify` (keep). Specified: `guide/review.md`. Depends on: `finding`.
- **`context`**: do the docs that give a session its context, and the others the repo has reviewed, still say what the code does. Specified: `docs/REFERENCE.md`. Depends on: `finding`.
- **`ship-security`**: ship's security agent, on a diff that reaches a risky path. Overlaps: `command:security-review` (keep). Specified: `agents/security.md`. Depends on: `finding`.
- **`ship-behaviour`**: ship's own run of the change's behaviour, each command behind the person's prompt. Specified: `skills/ship/SKILL.md`. Depends on: `finding`.
- **`ship-ui`**: ship's UI agent, on a diff with screens. Specified: `agents/ui.md`. Depends on: `finding`.
- **`ship-ux`**: ship's UX agent, on the same diffs. Specified: `agents/ux.md`. Depends on: `finding`.
- **`ship-docs`**: ship's docs agent, `sdlc:docs`, on a diff that could make a doc false, which takes "does it now say something false?" from the context pass. Specified: `agents/docs.md`. Depends on: `context`, `docs.reviewed`.
- **`docs.reviewed`**: the further docs, beside `docs.context`, that the docs review reads, from the base branch's config: a folder when it ends in `/`, else a glob. Specified: `docs/REFERENCE.md`. Depends on: `context`.

## The board

- **`Planned`**: an intent, nothing built. Specified: `scripts/board.html`. Depends on: `stage: plan`.
- **`Designing`**: a Tier 2's spec being written. Specified: `scripts/board.html`. Depends on: `stage: design`.
- **`Building`**: code, by hand or in a factory's rounds. Specified: `scripts/board.html`. Depends on: `stage: build`.
- **`Ready`**: built and checked, not yet committed. Specified: `scripts/board.html`. Depends on: `stage: test`.
- **`Landing`**: being shipped, or committed and on its way to the base branch. Specified: `scripts/board.html`. Depends on: `stage: shipped`.
- **`Stalled`**: a factory change idle at a step only its supervisor takes, or whose run ended before it recorded one, nothing running on it for more than ten minutes, naming the step and `/sdlc-factory:build NNN`, which takes it. Specified: `scripts/board.html`. Depends on: `sweep`, `stage: build`.
- **`Needs you`**: a change waiting on the person, each card saying for what. Specified: `scripts/board.html`. Depends on: `WAIT`.
- **`attention band`**: Needs you and Stalled, one section headed with both counts, leading the page at every width above the five columns of the flow, one quiet line while both are empty. Specified: `scripts/board.html`. Depends on: `Needs you`, `Stalled`.
- **`Machine strip`**: one row under the board's header: a `Machine cpu … mem …` heading over the pool's slots as a meter, the CPU load and a legend of the kinds holding slots and the agents' room; the gate queue, a line a waiting step; and the changes waiting on others, with how long each has waited. Specified: `plugins/factory/MACHINE.md`. Depends on: `factory`.
- **`card`**: one change in its column, its state its left stripe: its size and when it was opened, and, while it waits on the person, one action row under its title, a state icon, what it waits on and an approval-path badge, a straight arrow or a detour, which opens the drawer at its Yours section. Specified: `scripts/board.py`. Depends on: `change`.
- **`step track`**: a factory run's rounds as rows of their steps, build rounds then landing rounds, the current step timed against its typical time. Specified: `scripts/board.html`. Depends on: `factory`.
- **`drawer`**: the panel a card opens, headed by the change's number, its mode and column as pills, its title and the card's own action row, size line and foot, with a button to its GitHub issue; then its Yours section, the need in full, its problems and the command to run next with a copy button; then every file in the change's folder, grouped, each with a note read from it. Specified: `scripts/board.html`. Depends on: `card`.

## Tracking documents

- **`intent.md`**: why a change is worth making, in its originator's words; every tiered change has one. Specified: `templates/intent.md`. Depends on: nothing.
- **`spec.md`**: a Tier 2's numbered testable requirements and design. Specified: `templates/spec.md`. Depends on: `intent.md`.
- **`plan.md`**: a Tier 2's files, work order, tests and rollback, written after reading the code: owed by a build by hand, the builder's choice under the factory. Specified: `templates/plan.md`. Depends on: `spec.md`.
- **`notes.md`**: free-form notes; an unticked line is left undone, and ship carries or drops each. Specified: `templates/notes.md`. Depends on: `change`.
- **`findings.md`**: what ship's review found and what was done about each. Specified: `templates/findings.md`. Depends on: `finding`.
- **`checks.md`**: a change's acceptance checks, each a block ship reruns before it commits, and the factory landing reruns through `factory.py accept`, before its commit unless the build's `precheck` already passed it on the change as it stands, and again once the train moves the change. Specified: `templates/checks.md`. Depends on: `change`.
- **`decisions.md`**: a factory change's ledger of decisions, blocking and assumed, and the person's answers. Specified: `plugins/factory/README.md`. Depends on: `factory`.
- **`inbox.md`**: the register: every seed, ranked, committed alone on the base branch; or, where the base branch sets `[register] backend = "issues"` with the GitHub tracker, kept as GitHub issues, each entry a comment, and committed nowhere. Specified: `templates/inbox.md`. Depends on: `seed`.
- **`process doc`**: the host's answers to the process guide: its tiers, stages and gates. Specified: `guide/process.md`. Depends on: nothing.
- **`review doc`**: the host's answers to the review guide: its passes and what they look for. Specified: `guide/review.md`. Depends on: nothing.
- **`direction doc`**: the goals, milestones and next major release the retro keeps. Specified: `templates/direction.md`. Depends on: `direction`.
- **`product doc`**: the product's outcomes and the evidence the retro scores them by, and its Horizon of long-term ideas, which nothing counts. Specified: `defaults/PRODUCT.md`. Depends on: `outcome`.

## Trailers

- **`Sdlc-Mode`**: how the change was run: by hand or by the factory. Specified: `scripts/metrics.py`. Depends on: `change`.
- **`Sdlc-Coverage`**: what close measured from, and why a part is missing. Specified: `scripts/metrics.py`. Depends on: `change`.
- **`Sdlc-Totals`**: the change's clocks, stops, tokens, prompts, words and tool calls. Specified: `scripts/metrics.py`. Depends on: `stop`.
- **`Sdlc-Stage`**: the same per stage, with its approvals (the trailer's `gate=` count, which keeps its name) and replies. Specified: `scripts/metrics.py`. Depends on: `stage: build`.
- **`Sdlc-Role`**: each agent role's runs, time, tokens, model and behaviour counts. Specified: `scripts/metrics.py`. Depends on: `factory`.
- **`Sdlc-Calls`**: each role's tool calls by name. Specified: `scripts/metrics.py`. Depends on: `Sdlc-Role`.
- **`Sdlc-Prompt`**: each tool prompt the person answered. Specified: `scripts/metrics.py`. Depends on: `stop`.
- **`Sdlc-Tool`**: each tool call by name, a plugin script's by its command, and its errors. Specified: `scripts/metrics.py`. Depends on: `change`.
- **`Sdlc-Skill`**: each plugin skill the change's sessions ran, and how many times. Specified: `scripts/metrics.py`. Depends on: `/sdlc:intent`.
- **`Sdlc-Extra`**: the extra stops per stage, by why each happened. Specified: `scripts/metrics.py`. Depends on: `stop`.
- **`Sdlc-AfterGate`**: the stops typed after a skill's WAIT was answered, its approval given, by skill; the key keeps its name. Specified: `scripts/metrics.py`. Depends on: `WAIT`, `approval`.
- **`Sdlc-Blocked`**: the time spent waiting on a change this one depends on. Specified: `scripts/metrics.py`. Depends on: `change`.
- **`Sdlc-Lead`**: lead time from opened to close, and where it went, a factory change's ready-and-waiting split by what it waited on. Specified: `scripts/metrics.py`. Depends on: `change`.
- **`Sdlc-Runtime`**: the Claude Code versions, models and plugin version the change ran on. Specified: `scripts/metrics.py`. Depends on: `change`.
- **`Sdlc-Spec`**: where a Tier 2 spec failed: its requirement count, the spec-writer's model, revisions before the yes, drift after it, the untestable requirements, escalations and restarts that cite one, and whether a written `plan.md` landed. Specified: `scripts/metrics.py`. Depends on: `spec.md`, `Tier 2`.
- **`Sdlc-Use`**: what each kind of heavy factory step used of the machine: its runs, wall and CPU seconds, the share it was given, the slots it held and its peak memory. Specified: `scripts/metrics.py`. Depends on: `factory`.
- **`Sdlc-Machine`**: the machine close ran on, standing for the change's: its cores, memory and architecture, and a class hashed from them, never its name, user or path; the retrospective splits its durations by class. Specified: `scripts/metrics.py`. Depends on: `change`.
- **`Sdlc-Rework`**: rework within the change: stages re-entered, revises, failed checks, a factory run's rounds and decisions. Specified: `scripts/metrics.py`. Depends on: `Sdlc-Stage`.
- **`Sdlc-Review`**: what each review round found and how it was dealt with. Specified: `scripts/metrics.py`. Depends on: `finding`.
- **`Sdlc-Happy`**: which stages the change passed straight through. Specified: `scripts/metrics.py`. Depends on: `Sdlc-Stage`.
- **`Sdlc-Spike`**: a spike's time, kept apart from rework: the change's own `stage: spike`, and after its keys the spikes run on its seed before it existed, `seed=` (how many) and `seed_kept=` (how many appended their findings), with `seed_elapsed`, `seed_agent`, `seed_in`, `seed_cache_create`, `seed_cache_read` and `seed_out` summed over those with figures, each left out when none has any. Specified: `scripts/metrics.py`. Depends on: `stage: spike`, `/sdlc-factory:spike`.
- **`Sdlc-Base`**: where the change's branch started, so its size is all of its commits. Specified: `scripts/sdlc.py`. Depends on: `change`.
- **`Sdlc-LandedVia`**: a change that landed through a pull request (`way=pr`), and how many commits of its own sit before its `Close` commit (`commits=`), so its size is counted from where it landed, or one a qualifying account landed directly on a base branch that takes pull requests (`way=direct`), its `Close` right on its `Sdlc-Base:`; none on a local close. Specified: `docs/REFERENCE.md`. Depends on: `proposed change`.
- **`Sdlc-Counted`**: on a retrospective proposed through a pull request, the base commit its figures were counted to, which the next retrospective's window starts from, so what landed while it waited is counted next time; none on a local one, whose own commit is the start. Specified: `docs/REFERENCE.md`. Depends on: `/sdlc:retro`.
- **`Sdlc-Seeds`**: on a retrospective with the register on GitHub issues, the seeds it filed (`none` with none), which the next retrospective's follow-through reads, since the commit holds no register; none on a file register. Specified: `docs/REFERENCE.md`. Depends on: `/sdlc:retro`.
- **`Sdlc-Findings`**: ship's findings by rank and disposition, on the change's own commit. Specified: `scripts/sdlc.py`. Depends on: `findings.md`.
- **`Sdlc-Landed`**: who gave a factory landing its approval: the person, the WAIT itself (`by=auto`, which keeps its name), or the factory's autopilot (`by=autopilot`), three values never read as one another. Specified: `plugins/factory/README.md`. Depends on: `/sdlc-factory:land`, `/sdlc-factory:autopilot`.
- **`Sdlc-Fixes`**: each bug a change's `fixes:` names, with its severity, when it was reported and the change that introduced it. Specified: `scripts/closing.py`. Depends on: `seed`.
- **`Sdlc-ByHand`**: the stages a change ran outside their skill (`stages=none` with none), read from the transcripts' `sdlc.py new`, `mark-spec`, `ship` and `close` calls and the skill the person had started; none when the transcripts weren't read. Specified: `scripts/metrics.py`. Depends on: `output checks`.
- **`Sdlc-Origin`**: where the change's finding came from, `host` or `self`, from its intent's `origin:`; none when it named none. Specified: `scripts/closing.py`. Depends on: `origin:`.
- **`Sdlc-Retired`**: a bug retired from the register without a fix, with its severity and the reason. Specified: `scripts/sdlc.py`. Depends on: `/sdlc:bug`.
- **`Sdlc-Groomed`**: a groom of the register, on the `Groom register` commit `/sdlc:idea --groom` makes: the open entries before it and how many it updated and retired; status's `■ Groom due` counts the changes landed since the newest. On GitHub issues, `GROOM_RECORD` in the git common dir in its place. Specified: `scripts/sdlc.py`. Depends on: `/sdlc:idea`.
- **`Sdlc-Triaged`**: an issue's triage verdict, on the register commit that recorded it. Specified: `scripts/sdlc.py`. Depends on: `/sdlc:triage`.

## The retro's figures

- **`surface`**: every skill, script command and config key, built from the code, with its use in the window. Specified: `scripts/retro.py`. Depends on: `Sdlc-Skill`, `Sdlc-Tool`.
- **`share used`**: the items used over those used or unused, per kind; an unmeasured item is in neither. Specified: `docs/REFERENCE.md`. Depends on: `surface`.
- **`retire candidate`**: an item unused in each of the last windows that measured it. Specified: `docs/REFERENCE.md`. Depends on: `surface`, `retro`.
- **`footprint`**: what setup left in a host: the files it created, the keys set, and the lines under `.sdlc/`. Specified: `docs/REFERENCE.md`. Depends on: `/sdlc:setup`.
- **`growth`**: the surface's size at each release, in the plugin's own repo. Specified: `docs/REFERENCE.md`. Depends on: `surface`.
- **`rework`**: what a later change declares it reworks of an earlier one. Specified: `docs/REFERENCE.md`. Depends on: `change`.
- **`subtraction`**: what could go, `simplicity.subtraction`: the paths patched again and again, the declared rework chains, and the rules at each end of the window, each added and removed by name. Specified: `docs/REFERENCE.md`. Depends on: `rework`, `retro`.
- **`hosts`**: the counts from the host repos listed in the plugin's own repo's gitignored `.sdlc/hosts.local` (changes closed and dropped, by way and tier, stops and time, escapes, version lag, the plugin's names they use), never a host's name or path and never pooled with this repo's; each host read at the newer of its base branch and its remote-tracking ref, `read.at` counting where; `unmeasured` with no list and in every other repo; `sdlc.py hosts` shows the paths, to the terminal alone, and `sdlc.py hosts --fetch`, the person's alone, first fetches each host's remote-tracking base. Specified: `scripts/retro.py`. Depends on: `retro`, `Sdlc-Mode`, `Sdlc-Totals`.
- **`harness snapshot`**: what this Claude Code install offers, recorded by `sdlc.py harness` in the main checkout's `.sdlc/reports/harness-<date>.json`, never committed: its version, commands, flags and plugins, and, with `--probe` (one paid `claude -p`), the built-in tools, commands and agents a session gets; `sdlc.py retro`'s `harness` lists what appeared or went between the two newest, `unmeasured` with none. Specified: `docs/REFERENCE.md`. Depends on: `retro`.
- **`overlap marker`**: an entry's clause here in the grammar this map's introduction gives, naming a Claude Code built-in that overlaps it and whether it was evaluated (`unevaluated`, `keep`, `wrap`); in the plugin's own repo the retrospective proposes one evaluate seed for each `unevaluated` one the newest snapshot shows, never a swap. Specified: `docs/REFERENCE.md`. Depends on: `harness snapshot`, `seed`.
- **`origins`**: the window's closed changes by their `origin:`, `host`, `self` or `unknown`, the host-found ones read as evidence from another repo. Specified: `scripts/retro.py`. Depends on: `origin:`.
- **`lead time`**: how long changes took from opened to close, by part. Specified: `docs/REFERENCE.md`. Depends on: `Sdlc-Lead`.
- **`stops`**: the window's stops against the gates its changes owed. Specified: `docs/REFERENCE.md`. Depends on: `Sdlc-Totals`.
- **`prose`**: each skill's size, what every session that runs it reads. Specified: `scripts/retro.py`. Depends on: `/sdlc:retro`.
- **`insights`**: the report's answers to the synthesis questions, one per pillar from `guide/insights.md` and any the host's `docs.insights` adds, each from that pillar's figures alone (`sdlc.py retro --insights`), in the one shape `retro-commit` reads. Specified: `guide/insights.md`. Depends on: `retro`, `sdlc:insight`.
- **`sdlc:insight`**: the read-only agent `/sdlc:retro` spawns once per synthesis question, given that question's figures and nothing of the session's reasoning. Specified: `agents/insight.md`. Depends on: `/sdlc:retro`.
