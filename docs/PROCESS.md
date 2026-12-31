# Process

The plugin's three loops as maps, in `docs/FEATURES.md`'s terms: the **change loop** that takes one
change from a seed to the base branch, the **release loop** that takes landed changes to users,
and the **retro loop** that looks across both and sets what comes next. Each stage shows its
skill, the `sdlc.py` (or `factory.py`) commands the skill runs, what it checks, and what it writes.
A `WAIT:` node is the skill's one approval: nothing it writes is written before the person's
yes. `guide/process.md` says why each step is there; `tests/test_feature_map.py` fails when a
skill, a stage or a WAIT is missing from these maps. After the loops, *Lifecycles* draws the states
that a change, its patch round, a landing train and a deploy each go through.

## The change loop

A Tier 1 change skips design; a Tier 0 change has no folder and is committed directly. Either way
of building, by hand or by the factory, ends at the same ship and close. `/sdlc:status` and
`/sdlc:dashboard` read every open change at any point and write nothing.

```mermaid
flowchart TD
  update["/sdlc:update, when a session says a release is out<br/>calls: config, update<br/>runs: claude plugin update, per install"] --> wupdate["WAIT: /sdlc:update"]
  wupdate -->|restart Claude Code| setup
  setup["/sdlc:setup, once a repo<br/>calls: config, readiness, drift, update --installed, pr-check --setup, record, setup-commit, allow-auto-merge, reset, vet, tune, next-entry, inbox-commit, register<br/>writes: .sdlc/config.toml, the process and review docs, with tune seeds in the register; with register, moves the register to GitHub issues; with the auto-merge clause, GitHub's Allow auto-merge"]
  setup --> wsetup["WAIT: /sdlc:setup"]
  uninstall["/sdlc:uninstall<br/>calls: config, uninstall<br/>removes what setup wrote"] --> wuninstall["WAIT: /sdlc:uninstall"]
  seeds["inbox.md: seeds"] --> intent
  seeds -.->|before its spec| fspike["/sdlc-factory:spike, in a session of its own<br/>calls: config, spike<br/>tries it in a throwaway checkout of the base branch"]
  fspike --> wfspike["WAIT: /sdlc-factory:spike"]
  wfspike -.->|a From a spike section in the seed's notes; its cost, Sdlc-Spike seed keys at close| fbuild
  intent["/sdlc:intent<br/>calls: config, status, entries, next, lookup, groups, nits, new, take-notes, sync"]
  intent --> wintent["WAIT: /sdlc:intent"]
  wintent --> plan["stage: plan<br/>writes: intent.md, the branch and its worktree"]
  plan -->|Tier 2| spec["/sdlc:spec<br/>calls: config, mark-spec, vet, lookup, nits, status, sync"]
  plan -->|Tier 2, factory| fbuild
  spec --> wspec["WAIT: /sdlc:spec"]
  wspec --> design["stage: design<br/>writes: spec.md"]
  plan -->|Tier 1| build
  design --> build["stage: build<br/>plan mode writes plan.md, then the code, test first"]
  build -->|factory| fbuild["/sdlc-factory:build<br/>calls: config, start, fresh, seed, open-seed, agent, gate, verdicts, carry, decisions, stage, hold, tell, instruct, move, amend, rewrite<br/>builder, reviewers, arbiter and approver in rounds"]
  fbuild --> wfbuild["WAIT: /sdlc-factory:build"]
  instruct["/sdlc-factory:instruct, at any time<br/>calls: config, instruct<br/>writes: a line of the supervisor ledger"] --> winstruct["WAIT: /sdlc-factory:instruct"]
  winstruct -.->|what the supervisor picks next| fbuild
  build -.->|any stage| spike["stage: spike<br/>thrown away; back to the stage it left"]
  build --> test["stage: test<br/>the gate: the host's check; the hand gate: sdlc.py gate"]
  wfbuild --> test
  test -->|factory decisions| decide["/sdlc-factory:decide<br/>calls: config, ask<br/>writes: decisions.md"]
  decide --> wdecide["WAIT: /sdlc-factory:decide"]
  test --> ship["/sdlc:ship, stage: ship<br/>calls: config, preflight, vet, findings, base, resolve, ship, next-entry, sync<br/>checks: the gate, acceptance checks, review passes"]
  ship --> wship["WAIT: /sdlc:ship"]
  wship --> shipped["stage: shipped<br/>writes: findings.md, the change's commit"]
  test -->|factory batch| land["/sdlc-factory:land<br/>calls: config, train, land-check, accept, cases, sdlc-path, instruct<br/>ships and closes each change in a train, the gate at its tip"]
  land --> wland["WAIT: /sdlc-factory:land"]
  shipped --> close["/sdlc:close<br/>calls: config, close<br/>writes: the Close commit and its Sdlc trailers; mirrors to the tracker"]
  close --> wclose["WAIT: /sdlc:close"]
  wland --> landed["landed on the base branch"]
  intent -.->|away| autopilot["/sdlc-factory:autopilot<br/>calls: config, autopilot<br/>opens seeds, builds and lands them unattended, its calls its own"]
  autopilot --> wautopilot["WAIT: /sdlc-factory:autopilot"]
  wautopilot --> landed
  wclose --> landed
  wclose -.->|git.land is pr| proposed["a pull request, waiting on review<br/>GitHub merges it by rebase; a later close finishes the change"]
  proposed --> landed
  plan -.->|won't ship| drop["/sdlc:drop<br/>calls: config, drop, close<br/>writes: stage: dropped, the Drop commit<br/>(git.land is pr: none, its closed issue)"]
  drop --> wdrop["WAIT: /sdlc:drop"]
  status["/sdlc:status and /sdlc:dashboard<br/>calls: status, vet, board<br/>read-only"]
```

## The release loop

`/sdlc:status` says a release is due from the changes closed since the last tag. The two WAITs
keep what can be undone (the tag) apart from what can't (the push). With `[[release.unit]]`, the
loop runs once per unit, from the changes whose diff touches its paths, and one release commit and
its one question carry every unit, with a tag for each.

```mermaid
flowchart TD
  landed["changes landed since the last tag, each with its impact"] --> release
  release["/sdlc:release<br/>calls: config, unreleased, release<br/>proposes the version from the highest impact"]
  release --> wrelease["WAIT: /sdlc:release"]
  wrelease --> tagged["writes: the version files, the changelog, a Release commit and its tag"]
  wrelease -.->|git.land is pr| prrelease["a pull request, waiting on review<br/>GitHub merges it by rebase; a later release tags the merged commit"]
  prrelease --> tagged
  tagged --> publish["/sdlc:publish<br/>calls: config, publish"]
  publish --> wpublish["WAIT: /sdlc:publish"]
  wpublish --> users["pushes the base branch and the tag, never forced; runs the host's publish command"]
```

## The retro loop

What the change and release loops leave in history comes back as seeds. The retrospective is due
after two releases or one major; the skills that file seeds run whenever something is found.

```mermaid
flowchart TD
  history["history since the last Retrospective commit: Close and Drop commits, releases, trailers"] --> retro
  retro["/sdlc:retro<br/>calls: config, retro, entries, next-entry, retro-commit<br/>five passes: cost, architecture, process, product, direction"]
  retro --> insights["retro --insights<br/>one sdlc:insight agent per synthesis question, all at once"]
  insights --> wretro["WAIT: /sdlc:retro"]
  wretro --> written["writes: the direction doc, the product doc's outcomes, seeds, the insights draft and the experience draft, the report with its Insights and Experience; one Retrospective commit, never the drafts"]
  retro --> survey["/sdlc:survey<br/>calls: config, survey, survey-report<br/>when tests are due: Explore agents read the costliest tests and the code they pay for, a second one tries to refute each finding"]
  survey --> wsurvey["WAIT: /sdlc:survey"]
  wsurvey --> idea
  health["/sdlc:health<br/>calls: config, vet<br/>tiers each finding"] --> idea
  idea["/sdlc:idea<br/>calls: config, entries, next-entry, inbox-commit, groom<br/>offers a grilling: Explore agents look facts up"] --> widea["WAIT: /sdlc:idea"]
  groomdue["status: ■ Groom due, from history alone"] --> groom["/sdlc:idea --groom<br/>calls: groom, then Explore agents on the seeds whose code moved<br/>keep, reword, retire or retag each; a theme for every idea and bug with none; the unranked listed for the person to rank; build groups as commands"]
  groom --> widea
  bug["/sdlc:bug<br/>calls: config, bugs, entries, next-entry, inbox-commit"] --> wbug["WAIT: /sdlc:bug"]
  triage["/sdlc:triage<br/>calls: config, entries, intake, bugs, next-entry, inbox-commit, mark-triaged, needs-info, sync"] --> wtriage["WAIT: /sdlc:triage"]
  pull["a teammate's pull request, where changes land through them"] --> reviewpr
  reviewpr["/sdlc:review-pr<br/>calls: config, review-pr, post-review<br/>ship's reviewers on its diff"] --> wreviewpr["WAIT: /sdlc:review-pr"]
  wreviewpr --> posted["posts: one review, as the person"]
  feval["/sdlc-factory:eval<br/>calls: config, escapes, score, report-dir<br/>replays reviewers on escaped bugs"] --> wfeval["WAIT: /sdlc-factory:eval"]
  freview["/sdlc-factory:review<br/>calls: config, slice, report-dir<br/>reviews code no change touched"] --> wfreview["WAIT: /sdlc-factory:review"]
  ftune["/sdlc-factory:tune<br/>calls: config, tune<br/>each factory.toml setting beside what its runs show"] --> wftune["WAIT: /sdlc-factory:tune"]
  wftune --> tuned["writes: .sdlc/factory.toml, one commit through setup-commit"]
  written --> seeds["inbox.md: seeds"]
  widea --> seeds
  wbug --> seeds
  wtriage --> seeds
  wfreview --> seeds
  wfeval --> report["writes: a report under .sdlc/reports/"]
  seeds --> next["the next /sdlc:intent, or /sdlc-factory:build with the factory on"]
```

## Lifecycles

What stands between two commands is in one of a few states, each declared once in
`scripts/run_records.py` with the moves between them and the guards that ask which state it is in.
Each diagram below is drawn from its table, and `tests/test_lifecycles.py` fails when the two
differ, printing the one to paste. A start or an end (`[*]`) is no record of it at all. Some
states are stored: a change's stage on its `stage:` line, a deploy's `deploying`, `stopped` or
`waiting` in its record, a train member's `landed` or `ejected` in the train's file. The rest, a
deploy's `running` included, are worked out on each read from the records and locks named here.

### A change's stages: `STAGE_LIFECYCLE`

The `stage:` line of the change's `intent.md` is the state. `plan` is a change opened, `design` a
Tier 2 whose spec is approved, `build` and `test` one being built and one built and reviewed,
`ship` one a person marks as being shipped. `spike` is a throwaway, set and left by hand, and
nothing records which stage it came from. `shipped` is one ship stamped and `dropped` one drop
stamped, each until close removes its folder. An arrow marked `by hand` is an edit of that line. A
change built by hand may ship from any stage before `shipped`, since nothing moves its line on the
way. `upgrade` also runs at `plan`, and leaves the stage there. `drop` takes a `shipped` change
only while it waits on a pull request that hasn't merged.

```mermaid
stateDiagram-v2
    plan
    spike
    design
    build
    test
    ship
    shipped
    dropped
    state "plan, design or spike" as any_1
    state "plan, design, build, test or ship" as any_2
    state "plan, spike, design, build, test or ship" as any_3
    state "plan, spike, design, build, test, ship or shipped" as any_4
    [*] --> plan: new
    plan --> design: stage, by hand
    spike --> design: stage, by hand
    any_1 --> build: stage, by hand
    build --> test: stage, by hand
    spike --> test: stage, by hand
    spike --> plan: stage, by hand
    test --> ship: by hand
    spike --> ship: by hand
    any_2 --> spike: by hand
    build --> plan: upgrade
    test --> build: restart
    any_3 --> shipped: ship
    any_4 --> dropped: drop
    shipped --> [*]: close
    dropped --> [*]: close
```

### A patch round: `PATCH_LIFECYCLE`

The round's records in `build/`, each vouched for by the records ledger, put it in its state: it is
`running` once its ask record is written, `done` with a done record and `stopped` with a stop
record. The person opens one with `patch`; a landing train under a person's or an auto yes opens
its own with `train --patch`, in place, up to 3 a change, and stops for the person on a fourth
round, a loop or a patch that changes the terms the landing showed. Where the marshal's `FAULT`
proved two changes at fault, the train runs both changes' rounds side by side, and the upper
round is `aside` with an aside record, written by `train --aside` when it changed a path the lower
round changed too: its code put back, it never lands, and the next round opens for the same red.

```mermaid
stateDiagram-v2
    running
    done
    stopped
    aside
    state "done, stopped or aside" as any_1
    [*] --> running: patch, train --patch
    any_1 --> running: patch
    done --> running: train --patch
    aside --> running: train --patch
    running --> done: patch-verdicts --record
    running --> stopped: patch-verdicts --record
    running --> aside: train --aside
```

### The landing train: `TRAIN_LIFECYCLE`

The train's state file, `sdlc-factory-train.json` in the git common dir, puts it `under way`, and
it is `running` while a `train --run` holds the run lock. How a train ended is no state: both ways
remove the file. After `train --cancel` the step in flight finishes, and the loop ends then.

```mermaid
stateDiagram-v2
    state "under way" as under_way
    running
    [*] --> under_way: train --begin
    under_way --> running: train --run
    running --> under_way: train --run, train --cancel
    running --> [*]: train --run
    under_way --> [*]: train --stop, train
```

### A change in the train: `MEMBER_LIFECYCLE`

The change's own entry in that file: `live` while the train still has it to land, `proposed` once
its pull request is open where the base branch lands through pull requests, `landed` once it is on
the base branch, and `ejected` once it was taken out. A change the marshal adds mid-train
comes in `live`, and leaves the train again if it is refused before its commit (604). One a direct
train has handed to `sdlc.py close --way direct` stays `live`, marked, until close's record settles
it (686). One whose pull request's named checks went red goes back to `live`, its pull request
still open, to be patched and proposed again (708). No build starts on a live or proposed one.

```mermaid
stateDiagram-v2
    live
    proposed
    landed
    ejected
    state "live, landed or ejected" as any_1
    state "live, proposed, landed or ejected" as any_2
    [*] --> live: train --begin, train
    [*] --> ejected: train --begin
    any_1 --> [*]: train
    live --> landed: land --close
    proposed --> landed: land --close
    live --> proposed: land --close
    proposed --> live: land --close
    live --> ejected: train --eject
    any_2 --> [*]: train --stop
```

### A landed change's deploy: `DEPLOY_LIFECYCLE`

The change's entry in the deploy record, and its close's deploy lock. Both `running` and
`deploying` are an entry the close wrote as it began: it is `running` while the lock is held, and
`deploying` once that close ended before its deploy did, which running close again takes up.
`stopped` is a deploy that failed, and `waiting` one handed to a person. While a deploy is in any of
them, no other change closes.

```mermaid
stateDiagram-v2
    running
    deploying
    stopped
    waiting
    state "deploying, stopped or waiting" as any_1
    [*] --> running: close
    deploying --> running: close
    [*] --> stopped: close
    running --> stopped: close
    running --> [*]: close
    running --> waiting: close
    running --> deploying: close
    any_1 --> [*]: deployed
```

### A change's pull request: `PROPOSAL_LIFECYCLE`

Where the base branch's `[git] land` is `"pr"`, the change's entry in close's record, what GitHub
says of its pull request, and whether anything moved since close last pushed. It is `proposed` while
it waits on GitHub, and `stale` once another change landed first, the change was shipped again, a
teammate pushed commits to its branch that close can fold in, or a push stopped part way. `status`
and the board go by the record alone, so they don't show those commits until close runs. `merged`
and `closed` are GitHub's word, and a closed one reopened is proposed again. Close finishes a merged
change, and ends one in any other state only once it is dropped. Where `[git] direct` offers it,
`yes, land it directly` makes a change `direct` instead: its `Close` recorded, then pushed to the
base branch, and a rerun finishes it once the remote holds that commit, or forgets the record when
the remote doesn't.

```mermaid
stateDiagram-v2
    proposed
    stale
    merged
    closed
    direct
    state "direct, merged, proposed, stale or closed" as any_1
    [*] --> proposed: close
    stale --> proposed: close
    [*] --> direct: close
    any_1 --> [*]: close
    proposed --> stale: by hand
    proposed --> merged: by hand
    stale --> merged: by hand
    proposed --> closed: by hand
    stale --> closed: by hand
    closed --> proposed: by hand
```

### A release's pull request: `RELEASE_LIFECYCLE`

Where the base branch's `[git] land` is `"pr"`, release's own record, what GitHub says of its pull
request, and whether anything moved since release last pushed. It is `proposed` while it waits on
GitHub, and `stale` once the base branch moved, another version or unit was asked for, or a run
stopped part way: release then makes its commit again. `merged` and `closed` are GitHub's word.
Release tags a merged one and is done with it. A closed one counts as none in flight, so the next
release starts afresh, and reopened it is proposed again.

```mermaid
stateDiagram-v2
    proposed
    stale
    merged
    closed
    [*] --> proposed: release
    stale --> proposed: release
    proposed --> stale: by hand, release
    proposed --> merged: by hand
    stale --> merged: by hand
    proposed --> closed: by hand
    stale --> closed: by hand
    closed --> proposed: by hand
    merged --> [*]: release
    closed --> [*]: release
```

### A retrospective's pull request: `RETRO_RECORD_LIFECYCLE`

Where the base branch's `[git] land` is `"pr"`, the record `retro-commit` keeps of the one
retrospective in flight, what GitHub says of its pull request, and whether anything moved since the
last push. It is `proposed` while it waits on GitHub, and `stale` once the base branch moved or a
run stopped part way: `retro-commit` then makes its commit again. `merged` and `closed` are GitHub's
word. `retro-commit` brings a merged one into the base branch here and is done with it. A closed one
counts as none in flight, so the next retrospective starts afresh, and reopened it is proposed
again.

```mermaid
stateDiagram-v2
    proposed
    stale
    merged
    closed
    [*] --> proposed: retro-commit
    stale --> proposed: retro-commit
    proposed --> stale: by hand
    proposed --> merged: by hand
    stale --> merged: by hand
    proposed --> closed: by hand
    stale --> closed: by hand
    closed --> proposed: by hand
    merged --> [*]: retro-commit
    closed --> [*]: retro-commit
```

### A setup refresh's pull request: `SETUP_RECORD_LIFECYCLE`

The same states and moves for what setup wrote, one at a time and beside any retrospective's, with
`setup-commit` in `retro-commit`'s place. It is `proposed` while it waits, `stale` once the base
branch moved or a run stopped, and `merged` or `closed` when GitHub says so.

```mermaid
stateDiagram-v2
    proposed
    stale
    merged
    closed
    [*] --> proposed: setup-commit
    stale --> proposed: setup-commit
    proposed --> stale: by hand
    proposed --> merged: by hand
    stale --> merged: by hand
    proposed --> closed: by hand
    stale --> closed: by hand
    closed --> proposed: by hand
    merged --> [*]: setup-commit
    closed --> [*]: setup-commit
```

### A register move's pull request: `REGISTER_RECORD_LIFECYCLE`

The same states and moves for a register moved to GitHub issues, one at a time and beside the
other two, with `register` in `setup-commit`'s place. It is `proposed` while it waits, `stale` once
the base branch moved or a run stopped, when `register` first brings the issues in line with the
base branch's register and then makes its commit again on it, and `merged` or `closed` when GitHub
says so.

```mermaid
stateDiagram-v2
    proposed
    stale
    merged
    closed
    [*] --> proposed: register
    stale --> proposed: register
    proposed --> stale: by hand
    proposed --> merged: by hand
    stale --> merged: by hand
    proposed --> closed: by hand
    stale --> closed: by hand
    closed --> proposed: by hand
    merged --> [*]: register
    closed --> [*]: register
```
