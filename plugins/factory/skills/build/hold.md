# Build — a hold and its release

Read when `start` gives a `hold`, or a `released` that isn't null, or when the person answers
`hold.answer` or `hold.plain`. Its Step 0 adds to `SKILL.md`'s *What the change waits on*; its Step
3 is what runs on the hold's answer.

## Step 0 — the hold

`hold.answer` approves the run, or a seed's spec draft (`hold.approves`), to start once `hold.on` has
landed; `hold.plain` approves nothing and asks again then. `start`'s question words both, and
`hold.first` says whether a wait holds, the hold first; with overlaps alone, `yes` comes first, as
`hold.recommended` says, and the hold waits only on the overlaps in the same code, when any is.

**A hold whose yes approved the run.** `start` gives such a change `released`.

**With `released.starts` true, ask no question:** that yes approved this run, and nothing changed
since. Spend it, then bring the change up to date:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py hold <NNN> --release && \
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py fresh <NNN>
```

If either refuses, show the refusal, naming the change, and stop: the next `/sdlc-factory:build NNN`
asks. Otherwise, with `released.approves` `spec`, run Step 1's spec-writer, and show its draft and
ask Step 2's question as always: nothing builds on a spec the person hasn't read. With `build`, say
`NNN-slug: <the changes> landed; starting the run the hold approved`, show the change and the run as
Step 1 does, and go to Step 3 as after a yes without a spec draft.

**With `released.starts` false and `released.why` saying only `still waits on`,** its yes still
stands. Ask no question; report `NNN-slug: still held until <numbers> land, then its run starts`, and
wait for them as after `hold.answer`, below.

**With `released.starts` false for any other reason,** show each of `released.why`, naming the
change, then go on with `SKILL.md`'s Step 0, from `fresh`, and ask `start`'s question. `start` has
spent the earlier yes (`released.voided`, its stamp), so say so: this answer is the one that counts,
and a no leaves nothing approved.

## Step 3 — on the hold's answer

**On the hold's answer** (`hold.answer`, chosen or typed, or `hold.plain`, typed), open and hold the
change, and start no agent yet. For a seed, run `open-seed` first, as `seed.md` says. With a spec
draft, run `write-spec` and `stage <NNN> design`, as `SKILL.md`'s Step 3 says, and never `stage
<NNN> build`. For a seed asked with `hold_only`, run `open-seed` and `hold` only, with no
`write-spec` and no `stage`: its spec is drafted once the hold is released. Then, on `hold.answer`:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py hold <NNN> --on <hold.on> --approves <hold.approves> --run <hold.run>
```

or, on `hold.plain`:

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py hold <NNN> --on <hold.on>
```

`--on` takes `hold.on`'s numbers joined by commas. On a refusal, show it, and run `start` again for
the question as it now stands.

After `hold.plain`, report `NNN-slug: held until <numbers> land`, and that `/sdlc:status` and the
board name `/sdlc-factory:build NNN`, which asks again, once they have. That ends the run for
this change. After `hold.answer`, report `NNN-slug: held until <numbers> land, then its run
starts`, and that it starts by itself only while this session stays open; if it ends first,
`/sdlc-factory:build NNN` starts the approved run, with no question, once they have landed. Then wait
for them, with `run_in_background` and `timeout: 7200000` (a background command is otherwise stopped
after ten minutes):

```bash
uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py hold <NNN> --wait
```

When it exits, read the `released` it prints first. When its `why` still says only `still waits on`,
run `hold <NNN> --wait` again, the same way, with no Step 0, no `fresh` and no question. Otherwise
run Step 0 again for this change.
