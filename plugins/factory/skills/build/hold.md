# Build — a hold and its release

Read when `start` gives a `hold`, or a `released` that isn't null, or when the person answers
`hold.answer` or `hold.plain`. Its Step 0 adds to `SKILL.md`'s *What the change waits on*; its Step
3 is what runs on the hold's answer.

## Step 0 — the hold

A change no builder has started (Tier 1 at `plan`, Tier 2 at `plan` or `design`, with no `restart`,
`upgraded` or `reask`) that waits on anything also gets `hold`: `on`, the numbers it waits on;
`answer`, the hold's answer, which approves the run (`yes, build once 288 land`, or `yes, draft the
spec once 288 land` for a seed held with no spec); `plain`, the hold that approves nothing and asks
again (`hold until 288 land, then ask me`); `typed`, each answer the four-answer dialog leaves out,
`plain` last; `first`; `approves`, `build` or `spec`; and `run`, the digest of the run the question
names. `hold.first` is true only for a `depends_on:` wait (or a path git couldn't read), and then
its `question` and `preview` put the hold first; with `hold.first` false (overlaps alone, the same
code included) the landing train absorbs the overlap, and the hold is offered typed only. The
question says when an overlap is in the same code, so the person can still type the hold on a real
clash.

**A hold whose yes approved the run.** On a change held by `hold.answer`, `start` also gives
`released`: `approves`, `on`, `since`, `starts` and `why`; null for a change not held this way, a
plain hold, or one already released. `released.starts` is true only when every change it waited on
has closed and nothing changed since the yes: the record is the script's, unspent, no new
`depends_on:` wait (a new overlap stops nothing: it is shown in the preview as the run starts),
the same run (the base branch's factory config and gate), and the change still before any
builder. **With `released.starts` true, ask no question:** that yes approved this run. Spend it,
then bring the change up to date:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py hold <NNN> --release && \
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py fresh <NNN>
```

`hold <NNN> --release` adds `RELEASED:` to `runs/held.md`, so one yes starts one run, and refuses,
naming why, when anything changed since `start` read it. If either refuses, show the refusal, naming
the change, and stop: the next `/sdlc-factory:build NNN` asks. Otherwise, with `released.approves`
`spec`, run Step 1's spec-writer, and show its draft and ask Step 2's question as always: nothing
builds on a spec the person hasn't read. With `build`, say `NNN-slug: <the changes> landed; starting
the run the hold approved`, show the change and the run as Step 1 does, and go to Step 3 as after a
yes without a spec draft: `stage <NNN> build`, then the run. **With `released.starts` false and
`released.why` saying only `still waits on`,** the hold is only still waiting: `start` wrote nothing
and its yes still stands (no `released.voided`). Ask no question; report `NNN-slug: still held until
<numbers> land, then its run starts`, and wait for them as after `hold.answer`, below (`hold <NNN>
--wait`). **With `released.starts` false for any other reason,** show each of `released.why`, naming
the change, then go on with `SKILL.md`'s Step 0, from `fresh`, and ask `start`'s question. `start`
has spent the earlier yes (`released.voided`, its stamp), so say so: this answer is the one that
counts, and a no leaves nothing approved.

## Step 3 — on the hold's answer

**On the hold's answer** (`hold.answer`, chosen or typed, or `hold.plain`, typed), open and hold the
change, and start no agent yet. For a seed, run `open-seed` first, as `seed.md` says. With a spec
draft, run `write-spec` and `stage <NNN> design`, as `SKILL.md`'s Step 3 says, and never `stage
<NNN> build`. For a seed asked with `hold_only`, run `open-seed` and `hold` only, with no
`write-spec` and no `stage`: the change stays a Tier 2 at `stage: plan`, and its spec is drafted
once the hold is released. Then, on `hold.answer`:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py hold <NNN> --on <hold.on> --approves <hold.approves> --run <hold.run>
```

or, on `hold.plain`:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py hold <NNN> --on <hold.on>
```

`--on` takes `hold.on`'s numbers joined by commas. `hold` adds them to the change's
`depends_on:` and writes `runs/held.md`; with `--approves`, it also records what the yes approved
and the run's digest, vouched by the records ledger. It starts nothing. It refuses, writing
nothing, for an id that no longer waits (a change closed since `start` asked), or a run that
changed since it was shown: show the refusal, and run `start` again for the question as it now
stands.

After `hold.plain`, report `NNN-slug: held until <numbers> land`, and that `/sdlc:status` and the
board name `/sdlc-factory:build NNN`, which asks again, once they have. That ends the run for
this change. After `hold.answer`, report `NNN-slug: held until <numbers> land, then its run
starts`, and that it starts by itself only while this session stays open; if it ends first, they
run `/sdlc-factory:build NNN` once those have landed, which starts the approved run and asks no
question. Then wait for them, with `run_in_background` and `timeout: 7200000` (a background
command is otherwise stopped after ten minutes):

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py hold <NNN> --wait
```

It reads what the hold waits on every half minute and writes nothing. It returns once none is
open, the hold is gone, or the change has moved on, or after nearly two hours with the hold still
waiting, and prints `start`'s `released`. When it exits, read that `released` first. When its
`why` still says `still waits on`, and names nothing else, the hold is only still waiting: run
`hold <NNN> --wait` again, the same way, with no Step 0, no `fresh` and no question. Otherwise
run Step 0 again for this change: its `released` says whether the run starts with no question,
or shows why it stops and asks. If this session ends first, nothing waits: the landing that
closes the last of them reports the release, and `/sdlc:status` and the board name
`/sdlc-factory:build NNN`, which starts the approved run with no question.
