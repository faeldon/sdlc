# How the factory shares the machine

This page explains how parallel changes share one machine, for someone new to the plugin. It
doesn't define any rule. Each rule is stated exactly once, in the factory's [README](README.md)
(the *One machine budget*, *Per-command slots* and *The gate queue* bullets) and in
[REFERENCE.md](../../docs/REFERENCE.md)'s *The machine's share: `SDLC_CPUS`*. Each part below
explains in plain words first, then points to where the rule is stated. Where this page and those
two disagree, they are right, and this page needs fixing.

## The model

**Slots are a booking ledger, not a CPU fence.** The machine has one pool of slots: the base
branch's `[machine] slots` in `.sdlc/factory.toml`, which defaults to the number of usable
cores. Before a heavy step starts, it books some of those slots, and it gives them back when it
ends. Nothing stops a step from using more CPU than it booked, and nothing stops work outside
the factory (another app, a container's VM, the operating system's own indexing) from using
cores that nobody booked. The ledger only decides *who may start*. The CPU belongs to whoever is
running.

**Each kind of step has a weight**, the number of slots it books. A gate (the repo's check), a
`factory.py check`, a `precheck` and an `accept` weigh a large share of the pool. An agent weighs
one slot, and a UI reviewer two. These weights belong to the plugin, and no key sets them. The
exact shares are in `step_weight()` and the README's *One machine budget*.

**A hold lasts while the step runs.** A gate holds its slots from the moment its check starts
until it exits. An agent is different: by default it holds its slot **per command**. Each Bash
call the session runs books the slot for as long as that call runs, and lets it go when the
call returns. A **slot-free read** books nothing and never waits: a call that only reads files in
the checkout, or a regular file outside it, with `grep`, `cat`, `sed -n`, `ls`, `git diff` and the
like, uses too little of the machine to be worth queueing for; one naming `/dev`, a FIFO or a
directory outside the checkout still books its slot. While the session is thinking (waiting on the
model), it holds nothing. So a long agent session doesn't sit on a slot, and a gate waits only behind commands that are actually
running. Where per-command holds can't be relied on, the session holds its slot for its whole
run. The README's *Per-command slots* lists those cases, and says exactly what a slot-free read
is.

**Agents keep to the top of the pool.** Agents may book only the top slots, the *agents' room*:
the pool less a gate's weight, plus one (6 of 18 slots). An agent can run a `check` from inside
its session, and that check waits for its slots while the agent's own slot is still booked. If
agents could book the whole pool, a few such checks could each wait on the others forever, so
the rest of the pool is kept for them. Where the base branch's round gates run on another machine
first (`[commands] round_check` and `round_remote` both set), those kept slots mostly sit idle,
so an agent's `small` command (a lint, one test) may also book them: the *wide room*, every slot
but the gate turn (17 of 18). A small command never runs a check inside it, so it can't wait on
one. While a gate or an accept waits in the queue, no new small command books below the agents'
room, so a gate that does run here waits only for the small commands already running. The
README's *One machine budget* states the rule.

**Each step is told its share.** A step runs with `SDLC_CPUS` set to its share of the machine:
the usable cores times its fixed weight over the pool. A check can read it
(`pytest -n "${SDLC_CPUS:-auto}"`) or ignore it. REFERENCE.md's *The machine's share* has the
arithmetic and examples.

## The admission path

A step that wants to start goes through these checks in order, and starts at the first point
where all of them pass. If any check fails, it waits and tries again on the next poll.

1. **Its slots are free.** Its place in the queue (below) must give it enough free slots for its
   weight. A gate on its fixed weight also needs slot 0, called its *turn*, so gates on their
   fixed weight run one at a time and don't pile up. (`gate_jobs`, which once counted the turns,
   is no longer read: `[machine] slots` replaces it.)
2. **No memory pressure.** If its slots are free but the machine reports memory pressure, it
   lets the slots go again and waits. A machine that gives no memory reading never waits here.
   What counts as pressure on each platform: REFERENCE.md, *The machine's share*.
3. **Its cores fit. This check applies only to a step admitted by measured fit.** Each step that
   held its slots long enough to measure records the cores it actually used in
   `sdlc-factory-machine-history.jsonl` in the git common dir, by step and level. A round's gate
   and a landing's gate are kept apart. An agent's commands are kept apart by their size, too
   (`command_kind()`): a `suite` runs the whole suite (`check.sh`, `factory.py check`, or `pytest`
   given no test path or more than one worker by `-n`), and every other command is `small`. So a
   quick `ruff check` books what small commands have used, about a core, and a full run what full
   runs have used. A suite also counts the history's `command` rows written before commands had a
   size, so it keeps the conservative estimate from its first run; a small command with too
   little history of its own falls back to its fixed weight. Once a step's step and level have enough runs there, and
   the machine gives a CPU reading (`cpu_reading()`: the load average, and on Linux CPU pressure
   too), the step is **admitted by measured fit**:
   - it books only the slots its measured cores need (`measured_cores()`, then `fit_weight()`),
     never more than its fixed weight;
   - it starts only once those cores fit under the usable cores (`usable_cores()`) beside what
     is already busy. *Busy* is the larger of two numbers: the load average, and the cores the
     other live holds declare (`_reserved_cores()`). Cores owed to a step ahead of it in the queue are
     added on top (`_waiting_cores()`).

   A step with no history, too little history, or no CPU reading (Windows has none) is admitted
   on its **fixed weight**, with no cores check, as the fallback. A reading that fails partway
   through a wait switches the step to its fixed weight for good. A step that is alone in the
   pool never waits on cores, unless a step ahead of it in line is waiting for them. Neither does
   a check run from inside an agent's session, since the agent's slot already covers it.

All three checks share one clock, `SLOT_WAIT`, shown as an hour in the README. An agent's single
command has its own shorter clock, `COMMAND_WAIT`. What happens when a wait runs out depends on
the step: README, *One machine budget*. The code is `machine_slots()` in
`plugins/factory/scripts/machine_pool.py`.

## The queue

Steps don't race for freed slots. Each waiting step leaves a ticket in the git common dir, and
freed slots go to tickets in queue order (`queue_order()`):

1. **level first:** `land` (a landing's steps), then `urgent` (a change you marked with
   `factory.py urgent`, or a `normal` step that has waited long enough), then `normal`;
2. **then dependents:** the change that more open changes wait on (by `depends_on:` or a hold)
   goes first;
3. **then the longest wait.**

Each step ahead in line claims the free slots it may take, up to its weight (`take_plan()`). This
is what stops a stream of light steps from starving a heavy one: a 1-slot agent command can't
grab a slot that a 7-slot gate ahead of it is collecting. The same idea applies to cores. While a
step ahead in line waits for cores, the cores it needs count as **in use** for every step behind
it. Without that, a light step would always fit under the load where the heavy one doesn't, would
start, and would push the load up again, and the heavy step would never run. Owed cores make a
light step wait its turn on CPU just as it does on slots.

Nothing pre-empts a step that is already running. The README's *The gate queue* states the order
exactly.

## Reading what you see

**The board's Machine strip** (from `machine_use()` and `gate_queue()` in `scripts/sdlc.py`,
drawn by `scripts/board.html`) is one row under the page's header, in three parts. The first,
Machine, opens with one heading line, `Machine` on the left and, right-aligned to the slot
meter's right edge, its two figures read the same way, each what the machine wants over what it
has, as in `Machine cpu 1.2× · mem 1.1×`:

- `cpu 1.2×` is the last reading's load average over the cores, shown only when the reading holds
  both, never a stand-in. A step admitted by measured fit reads the CPU, as it entered or as its
  last wait for cores decided; one admitted by its fixed weight, or on Windows, reads none, so the
  line says `mem` alone. Its hover gives the units, `42.7 threads runnable on 10 cores`, then when
  it was read, and `stalled` when Linux's CPU pressure says so.
- `mem 1.1×` is memory wanted over memory the machine has, from the same reading: on macOS the
  wired, anonymous and compressed pages plus swap used, over the RAM; on Linux what's not
  available plus swap used, over the total; on Windows the commit charge over the RAM. Memory in
  use never passes the total, since the machine compresses and swaps the excess, so wanted is the
  figure that shows the overflow. Its hover gives the parts, as in `36.0 GB wanted of 32: 16.5 in
  use, 19.3 compressed into 10.5, 0.2 swapped`, then when it was read. With no figures (before the
  first reading, or a reading from an older factory) it reads `mem –`.

Each figure is muted at or under 1× and in the wait colour past it. Memory's is in the wait colour
too while the kernel reports memory pressure, which is what a step waits on, never the ratio, and
in the stop colour, bold, at the kernel's critical level; its hover then says `the kernel reports
memory pressure` or `the kernel reports critical memory pressure`. A step takes a reading only as
it waits for slots, so between steps none is taken: a fresh reading shows no age, and past five
minutes the figures read `cpu stale · mem stale · 2h 0m ago`, muted and slanted, with no ratio and
no bar, so an old reading never passes for a live one.

Under the line is a meter of the pool's slots, one cell a slot, each booked cell coloured by the
kind of step holding it. Assistive tech reads it as `8 of 10 slots used`: **booked** slots, the
weights of the live holds, not the CPU in use, so a machine can be fully busy with one slot
booked (see the worked cases). Hovering it gives the same slots by how each step was admitted
(`slots by measured fit 0, by fixed weight 8`). Under the meter, one thin bar, exactly as wide as
the meter at any slot count, fills to the higher of the two ratios, full at 1×, coloured by the
resource that binds (memory on a tie); its hover names it, as in `memory binds at 1.1×: the meter
is what the factory handed out to its steps, by weight; this bar is what the machine carries,
every process included`. The two disagreeing is the signal: 6 of 10 slots booked under a full bar
is load the factory didn't book. A legend then names each kind holding slots in its meter colour,
`gate 7`, `agent 1`, and last the agents' room as `status` words it, `agents 1 of 4` (with
`, small commands 1 of 9` where the wide room is open).

The second part, `Gate queue · N`, has one line per waiting step, in the order freed slots go to
them: its place, its change's number, its kind and step, which wait it is (*Which wait it is*,
below) and how long it has waited, like `1. 003 gate · memory pressure · waited 2m`. Its weight,
level (with why it is urgent), the open changes waiting on it, the change's folder name and the
wait in full are on the row's hover. With nothing waiting it says so. A waiting change's card shows
the same on one line, an hourglass, `#1 · 3 slots ·`, the cause's icon and the wait, with `waiting
for the machine: place … · … · … · <which wait>` on its hover.

The third part, `Waiting on others · N`, is there only while a change waits on another: one row
per such change, `018 waits on 005`, then why in plain words: `paused · starts when they land`
when its build is held on a yes that approved the run, `paused · asks when they land` for any
other hold, and `lands after` when only its `depends_on:` keeps it; then how long it has waited,
since its hold, else since it was opened (in days, from a `created:` date). Its next step is on
the row's hover.

**`sdlc.py status`** prints the same two things: a `Gate queue` section while anything waits,
and a `Machine` line while any step holds slots. After the slots by kind it names the agents'
room, `agents <used> of <size>`, and where the wide room is open, `small commands <used> of
<size>` beside it, so an agent's `slots full` wait can be checked against it; the board's legend
says the same. The line ends with the last reading's figures,
each only when read, `, stalled` after the CPU's when Linux says so and `, pressure` or
`, critical` after memory's while the kernel says so, then the reading's age:

```text
■ Machine: 1 of 10 slots in use (agent 1); agents 1 of 4; slots by measured fit 1, by fixed weight 0
■ Machine: 1 of 10 slots in use (agent 1); agents 1 of 4; slots by measured fit 1, by fixed weight 0 · cpu 1.2× (11.7 on 10 cores) · mem 1.1× (36.0 GB of 32) · 3m ago
```

**The causes** on a ticket (`CAUSE_WORDS`):

- `slots full`: the slots it needs aren't free, because other steps have booked them or a step
  ahead in line is owed them.
- `memory pressure`: its slots are free, but the machine reports memory pressure.
- `cores reserved`: its slots are free, but it was admitted by measured fit and its cores don't
  fit beside the cores the other holds reserve, or beside the load, or cores owed to steps ahead.
  It says *reserved* because the reservation, not load you could find in `top`, is what usually
  holds it.
- `cause unknown`: a ticket from a writer that didn't say.

**Which wait it is.** Each cause hides several waits, so a waiting step also writes which one it
is beside its cause, with the numbers and who holds it up, and `status` and the board show that
in the cause's place. A ticket from an older writer, or one whose wait doesn't belong to its cause,
still shows the cause's words.

- `deciding`: the step's first quarter-second, before its first check.
- The slots: `gates' turn held by 657's round check`; `behind 661 in line` (with `, which waits
  for memory` or `for cores` when the step ahead does) when the free slots are owed to a step
  ahead; `behind 661's round check, which waits for cores` when they are the turn a fit gate ahead
  keeps; `agents' room full: 5 of 5 held` (`small commands' room` for the wide one); `slots full:
  18 of 18 held by 660's remote check (10), 657's round check (6) and 2 more`; `needs 13 slots, 5
  free`. A step behind in line reads `behind …`, never memory or cores, whatever they say.
- Memory: `memory pressure: the factory's steps hold 22.1 of 36.0 GB`; `memory pressure from
  outside: fseventsd holds 16.7 GB (factory 6.0 GB)`, which waiting won't clear; `memory pressure
  (whose can't be read)`, as the hand gate always says. Each starts `critical memory pressure`
  where the kernel names that level.
- Cores: `cores booked: needs 10.2, 660's remote check holds 10.2 of 18 (load 3.0)`, cores another
  hold declares rather than uses; `CPU busy: needs 10.2, load 15.4 of 18`; `CPU stalled: load 17.9
  of 18`; `behind 661, which waits for cores (needs 0.9)`.

Each row also names its step after its kind: `round check`, `landing gate`, `slow gate`,
`fallback after a remote` (the local run after a remote's exit 75), `remote check`, `check`,
`precheck`, `acceptance checks`, an agent's session (`review session`, or `agent session`),
`screenshots`, `small command`, `suite command`, `remote command`, `command` or `hand gate`. An
`urgent` row says why: `urgent (marked)` when the person marked its change, `urgent (aged)` when it
has waited 30 minutes.

**The `waiting for …` messages** a step prints, once each, on stderr:

- `NNN-slug: waiting for 7 gate slots (9 of 10 in use)`: slots.
- `NNN-slug: waiting for an agent slot (4 of the 4 slots agents may hold in use; 4 of 10 in the
  pool)`: an agent names its own room first, because agents may never hold the whole pool.
- `NNN-slug: waiting for memory (the machine reports memory pressure)`: memory.
- `NNN-slug: waiting for cores (1.0 of 10 reserved, load 9.5; this step needs 2.0)`: cores.
  `reserved` is the cores the other live holds declare plus those owed to steps ahead in line,
  and `load` the load average; the step waits while the larger of the two, plus what it needs,
  is over the usable cores. On Linux, while CPU pressure says the CPU is stalled, it ends `; CPU is stalled)`.
- `NNN-slug: no CPU reading now, so this step waits on its fixed weight: 7 gate slots`: a step
  admitted by measured fit that finds no CPU reading waits on its fixed weight from then on.
- `NNN-slug: place 2 in line for an agent slot (normal; 1 open changes wait on it; waited 40s)`:
  its place, printed again whenever the place or the level changes.

A gate run by hand (`sdlc.py gate`) prints the slots and memory lines with how long it will wait
added, like `NNN-slug: waiting for 7 gate slots (9 of 10 in use), up to 30 minutes`.

An agent's single command prints none of these. If its slot doesn't come free within
`COMMAND_WAIT`, it exits 75 with one line naming the machine's slots, like `NNN-slug: the
machine's slots stayed short for 301.4s, so the command didn't run`.

## Worked cases

**Free slots, and nothing starts.** The strip's meter shows one slot booked, and six agent commands
wait on cores, each `CPU busy: needs 1.0, load 13.0 of 10`. This is correct. The commands were admitted by measured fit, so each needs
its cores to fit under the 10 usable cores beside the load average. The 1-minute load average
was 12 to 15, for two reasons:

- it decays over minutes, so it still carried a burst of builds that had already ended;
- work outside the factory (a container's VM, file-system indexing, a malware scan) was using
  about three cores that no slot booked.

So *busy* was above 10, and no command fit. Nothing is stuck: as the load average decays, the
head of the line fits first and starts, and the others follow in order. Compare the stall with
`uptime` or a process monitor, not with the slot count.

**A gate admitted by fit beside agents.** A round's gate whose history says it uses about 4 cores
books the slots 4 cores need, not its full fixed weight. It takes no gate turn, because its cores
already bound it. Agent commands can keep running beside it. The gate waits only until its 4
cores fit beside the load and the agents' declared cores, and two such gates whose cores fit
together run at once.

**A memory veto.** A gate's slots are free, but the machine reports memory pressure. It lets
them go, prints `waiting for memory (the machine reports memory pressure)` once, and its ticket
says `memory pressure`. Steps behind it that find a slot of their own read memory too, and wait
on memory rather than on a slot. All of them start once the reading clears. The time is counted
in the gate record's `Waited:`, not in its `Seconds:`.

**A wait past `SLOT_WAIT`.** A build round's gate that can't start within `SLOT_WAIT` records no
attempt and parks the change on `gate slot` (or on `memory`), to be retried. A landing's gate
stops the train instead. A `check` exits 1. An agent session reports a problem naming the
machine's slots. README, *One machine budget*, has the full list. A wait that long usually means
the pool is sized too small for what you run at once, or work outside the factory is holding
the CPU.

## Tuning

`/sdlc-factory:tune` puts `[machine] slots` beside the window's waits for the machine, by cause,
and the cores each step used against its share, and proposes an edit behind one question.

- **`[machine] slots`** on the base branch is the pool's size, and the one bound. Raising it lets
  more start at once, and each step's `SDLC_CPUS` shrinks to match. Lowering it does the
  opposite. Size it from the evidence below, not by feel.
- **`[commands] round_check`** gives a build round's gate a narrower check (the round's changed
  paths) than the landing's full `check`. A round's gate is measured apart from a landing's, so
  a lighter round check soon books fewer slots by measured fit and starts sooner.
- **How many changes you run at once** is the biggest lever. Each running build's agent commands
  and gates draw from the same pool. More changes than the pool can feed only lengthen every
  queue.
- **The evidence:**
  - each change's `runs/machine-use.jsonl`: per step, the cores it used against the share it was
    given, and the slots it held;
  - `runs/machine-waits.jsonl`: per wait, its seconds on slots or cores and on memory;
  - the `Sdlc-Use` (and `Sdlc-Lead`'s wait) trailers close writes from those files onto each
    `Close` commit;
  - the retrospective's cores-used and wait figures, by step and by cause.

  A step that uses well under its share most of the time points to a pool that could be larger.
  Long `cores reserved` waits with low slot use point to load the factory doesn't book.
