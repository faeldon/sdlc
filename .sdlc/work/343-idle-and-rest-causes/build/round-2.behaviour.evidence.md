# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 3075c981-8733-49a1-8647-68be38ab2b46
Task: review

### Call 1

Command:
    ls .sdlc/work/343-idle-and-rest-causes .sdlc/work/343-idle-and-rest-causes/build .sdlc/work/343-idle-and-rest-causes/reviews .sdlc/work/343-idle-and-rest-causes/reviews/round-1; git log --oneline -6; git status --short
Exit: 0
Output:
    docs.md
    security.md
    test.md
    verified.md
    6e470b1a Close 339-tests-pruned-1-14
    35ebb7ac The slow and drifted tests are pruned again
    1336e984 Close 338-holding-module
    75ed319b The factory's hold and wait code has its own module
    62449782 File 2026-12-12-1
    fe2f2ed6 File 2026-12-11-17
     M docs/REFERENCE.md
     M scripts/closing.py
     M scripts/factory_records.py
     M scripts/metrics.py
     M scripts/retro.py
     M tests/test_archive.py
     M tests/test_metrics.py
     M tests/test_modules.py
     M tests/test_retro.py
    ?? .sdlc/work/343-idle-and-rest-causes/

### Call 2

Command:
    ls .sdlc/work/343-idle-and-rest-causes/checks.md .sdlc/work/343-idle-and-rest-causes/decisions.md; cat .sdlc/work/343-idle-and-rest-causes/build/round-2.md; git diff scripts/
Exit: 0
Output:
    -        n = next(iter(causes.values()))["changes"]
    -        by = ", ".join(f"{READY_NAMES[k]} {round(v['share'] * 100)}%" for k, v in causes.items())
    -        text += f" Ready and waiting by cause (of {n}): {by}."
    +    for title, key, names in (
    +        ("Ready and waiting by cause", "ready_causes", READY_NAMES),
    +        ("Idle by cause", "idle_causes", IDLE_NAMES),
    +    ):
    +        causes = lead.get(key) or {}
    +        if causes:
    +            # The count most causes share heads the sentence; a cause counted over fewer says so.
    +            n = Counter(v["changes"] for v in causes.values()).most_common(1)[0][0]
    +            by = ", ".join(
    +                f"{names[k]} {round(v['share'] * 100)}%"
    +                + (f" (of {v['changes']})" if v["changes"] != n else "")
    +                for k, v in causes.items()
    +            )
    +            text += f" {title} (of {n}): {by}."
         n = lead["unmeasured"]
         if n:
             text += f" {n} change{' has' if n == 1 else 's have'} no lead time recorded."

### Call 3

Command:
    git diff tests/test_archive.py
Exit: 0
Output:
    +    monkeypatch.setattr(sdlc.factory_records, "idle_waits", boom)
    +    errors: list[str] = []
    +    line, missing = sdlc.closing._lead_line(root, name, folder, text, True, events, errors)
    +    assert missing == "idle_split=failed" and errors == ["lead: RuntimeError: no records"]
    +    assert line == " ".join(w for w in good.split(" ") if not w.startswith("idle_")), line
    +    line, missing = sdlc.closing._lead_line(root, name, folder, text, True, events)
    +    assert missing == "idle_split=failed" and line.startswith("Sdlc-Lead:")
    +
    +
     def test_a_hand_built_change_without_transcripts_records_lead_and_its_wait(
         tmp_path, gh, monkeypatch
     ) -> None:
    @@ -2596,7 +2722,8 @@ def test_a_factory_change_from_before_the_times_reads_its_sessions(tmp_path, gh,
         }  # fmt: skip
         # 308 R3: with events and a ready mark, the wait is split too, all of it the rest here.
         assert {k: v for k, v in lead.items() if k.startswith("wait_")} == {
    -        "wait_checks": 0, "wait_asked": 0, "wait_train": 0, "wait_slot": 0, "wait_rest": 165,
    +        "wait_checks": 0, "wait_asked": 0, "wait_train": 0, "wait_gate": 0, "wait_slot": 0,
    +        "wait_rest": 165,
         }  # fmt: skip

### Call 4

Command:
    uv run --group dev pytest -q tests/test_archive.py -k "idle or ready_wait or no_split_without_events or before_the_times"
Exit: 0
Output:
    ......                                                                   [100%]
    6 passed, 183 deselected in 45.23s

