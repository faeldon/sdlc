# Evidence: reviews/land-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: d946d412-7c1c-43b6-8dd8-1d3b0aa36870
Task: land-review

### Call 1

Command:
    ls .sdlc/work/665-gate-queue-says-which-wait .sdlc/work/665-gate-queue-says-which-wait/build; git diff 80af436e31add6c924b680247496801961ebee50...HEAD --stat; cat .sdlc/work/665-gate-queue-says-which-wait/intent.md; cat .sdlc/work/665-gate-queue-says-which-wait/checks.md
Exit: 0
Output:
    ## The docs name each kind of wait

    R16: the machine's doc, the reference and the factory README name the kinds of wait, `deciding`
    and the fallback step; only a deliberate edit of the docs could drop them.

    ```sh
    grep -qF 'cores booked' plugins/factory/MACHINE.md
    grep -qF 'behind' plugins/factory/MACHINE.md
    grep -qF 'deciding' plugins/factory/MACHINE.md
    grep -qF 'fallback' plugins/factory/MACHINE.md
    grep -qF 'cores booked' docs/REFERENCE.md
    grep -qF 'behind' docs/REFERENCE.md
    grep -qF 'deciding' docs/REFERENCE.md
    grep -qF 'fallback' docs/REFERENCE.md
    grep -qF 'cores booked' plugins/factory/README.md
    grep -qF 'behind' plugins/factory/README.md
    grep -qF 'deciding' plugins/factory/README.md
    grep -qF 'fallback' plugins/factory/README.md
    ```

### Call 2

Command:
    for w in MACHINE.md README.md; do for k in 'cores booked' behind deciding fallback; do grep -qF "$k" plugins/factory/$w && echo ok $w $k || echo MISS $w $k; done; done; for k in 'cores booked' behind deciding fallback; do grep -qF "$k" docs/REFERENCE.md && echo ok ref $k || echo MISS ref $k; done; head -30 .sdlc/work/665-gate-queue-says-which-wait/build/round-2.gate.md; cat .sdlc/work/665-gate-queue-says-which-wait/build/land-1.gate.md | head -20; ls .sdlc/work/665-gate-queue-says-which-wait/reviews
Exit: 0
Output:
    Verdict: PASS
    Command: ./check.sh --remote
    Remote: land_remote
    Build: 41cc2097c15bfb8b
    Exit: 0
    Python: <home>/.local/share/mise/installs/python/latest/bin/python
    Seconds: 622.8
    Waited: 0.0
    Tree: unchanged

    Last 80 lines of its output:

          ❯ skills: sdlc:retro
          ❯ skills: sdlc:review-pr
          ❯ skills: sdlc:setup
          ❯ skills: sdlc:ship
    land-1
    round-1
    round-2

### Call 3

Command:
    sed -n 1,200p .sdlc/work/665-gate-queue-says-which-wait/spec.md | grep -nE '^(#|- \*\*R)' | head -50; uv run --group dev pytest tests/test_gate_queue.py tests/test_board.py tests/test_hand_gate.py -q -n 2 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
    9:# 665 — A wait in the gate queue says which kind of wait it is · spec
    16:## Requirements
    97:## Design
    153:### Boundaries
    160:## Contracts touched
    173:## Alternatives rejected
    181:- **Rename the fallback's `step`.** That would split `MACHINE_HISTORY`'s measure, which `measured_cores()` keys by step. A flag says the same thing without that cost.
    182:- **Rewrite the ticket at every poll.** A slots poll runs every 0.25 s, which would be four writes a second per waiting step for words that haven't changed.
    187:## Verification
    ........................................................................ [ 81%]
    ........................................................................ [ 88%]
    ........................................................................ [ 95%]
    ...............................................                          [100%]
    968 passed, 87 skipped in 86.95s (0:01:26)

### Call 4

Command:
    grep -n "def read_ticket\|def wait_words\|def queue_words\|WAIT_KINDS\|def wait_line" scripts/run_records.py scripts/sdlc.py | head; sed -n 1,40p .sdlc/work/665-gate-queue-says-which-wait/reviews/round-2/behaviour.md
Exit: 0
Output:
    scripts/run_records.py:3667:def read_ticket(text: str) -> dict | None:
    scripts/run_records.py:3714:WAIT_KINDS = {
    scripts/run_records.py:3800:    a kind not in `WAIT_KINDS`, a fact it must carry missing, or any fact of the wrong type. An
    scripts/run_records.py:3802:    if not isinstance(value, dict) or value.get("kind") not in WAIT_KINDS:
    scripts/run_records.py:3805:    _, required, optional = WAIT_KINDS[kind]
    scripts/run_records.py:3825:    if written is None or WAIT_KINDS.get(wait["kind"], ("",))[0] not in ("slots", "any"):
    scripts/run_records.py:3839:    every one, and each other kind to the cause `WAIT_KINDS` gives it. Pure."""
    scripts/run_records.py:3841:    if not isinstance(wait, dict) or wait.get("kind") not in WAIT_KINDS:
    scripts/run_records.py:3843:    owner = WAIT_KINDS[wait["kind"]][0]
    scripts/run_records.py:4046:def wait_words(wait: dict) -> str:
    VERDICT: PASS

    The rework made the kept change. `docs/REFERENCE.md:2033` now describes a Gate queue row as "its place, change number, kind and step, which wait it is and how long it has waited, its weight, level (with why it is urgent), dependents and fol

    ## Notes
    - **`## The docs name each kind of wait`** (the only check in `checks.md`): I expect it to pass. The check greps for `cores booked`, `behind`, `deciding` and `fallback` in `MACHINE.md`, `REFERENCE.md` and the factory `README.md`. I counted
    - **Not run:** I ran no code path this round. The rework touched only `docs/REFERENCE.md`, and round 1's behaviour evidence still covers the code.

    ## Evidence
    I read `docs/REFERENCE.md` lines 2028–2040 and confirmed the new description. I read lines 1995–2000, and the `status` paragraph there agrees with it. The round-2 gate record, `build/round-2.gate.md`, says `GATE: PASS`: `./check.sh --round`

### Call 5

Command:
    uv run --quiet python -I - <<'E'
    import importlib.util,sys
    s=importlib.util.spec_from_file_location("rr","scripts/run_records.py");m=importlib.util.module_from_spec(s);sys.modules["rr"]=m;s.loader.exec_module(m)
    for w in [{"kind":"deciding"},{"kind":"bogus"},{"kind":"cores-booked"}]:
        try: print(w, repr(m.wait_words(w)))
        except Exception as e: print(w,"ERR",e)
    print(sorted(m.WAIT_KINDS))
    E
Exit: 0
Output:
    {'kind': 'deciding'} 'deciding'
    {'kind': 'bogus'} ERR 'cores'
    {'kind': 'cores-booked'} ERR 'cores'
    ['behind', 'cpu-behind', 'cpu-booked', 'cpu-busy', 'cpu-stalled', 'deciding', 'mem-outside', 'mem-own', 'mem-unread', 'pool-full', 'room-full', 'short', 'turn-held', 'turn-kept']

### Call 6

Command:
    sed -n 3795,3830p scripts/run_records.py; sed -n 4040,4060p scripts/run_records.py; grep -n "wait_words(" scripts/*.py | head
Exit: 0
Stages: 0 0
Output:
    def wait_words(wait: dict) -> str:
        """A wait in the words `status` and the board say (665 R13): a change by its leading digits,
        a step by its words, GB of 2³⁰ and cores to one decimal, the usable cores whole. One renderer,
        so the two never differ. Pure."""
        kind = wait["kind"]
        if kind == "deciding":
            return "deciding"
        if kind == "turn-held":
            holder = wait.get("holder")
            return "gates' turn held" + (f" by {_named(holder)}" if holder else "")
        if kind == "behind":
            ahead = wait["ahead"]
            why = {"memory": ", which waits for memory", "cpu": ", which waits for cores"}
            return f"behind {_change_number(ahead['change'])} in line{why.get(ahead.get('cause'), '')}"
        if kind == "turn-kept":
    scripts/run_records.py:4046:def wait_words(wait: dict) -> str:
    scripts/sdlc.py:5316:    """Which wait a ticket is, in words (665 R2, R13): its wait's (`run_records.wait_words()`)
    scripts/sdlc.py:5321:        return run_records.wait_words(wait)

### Call 7

Command:
    uv run --quiet python -I - <<'E'
    import importlib.util,sys
    s=importlib.util.spec_from_file_location("rr","scripts/run_records.py");m=importlib.util.module_from_spec(s);sys.modules["rr"]=m;s.loader.exec_module(m)
    for w in [{"kind":"cpu-booked","need":10.2,"holders":[{"change":"660","step":"check","cores":10.2}],"total":18,"load":3.0},{"kind":"cpu-booked"},{"kind":"bogus"}]:
        v=m.valid_wait(w) if hasattr(m,"valid_wait") else None
        print(w,v)
    E
Exit: 0
Output:
    {'kind': 'cpu-booked', 'need': 10.2, 'holders': [{'change': '660', 'step': 'check', 'cores': 10.2}], 'total': 18, 'load': 3.0} None
    {'kind': 'cpu-booked'} None
    {'kind': 'bogus'} None

