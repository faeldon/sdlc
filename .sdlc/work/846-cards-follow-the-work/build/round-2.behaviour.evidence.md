# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 09593562-57f0-497f-b05a-03f31312e7bf
Task: review

### Call 1

Command:
    cat .sdlc/work/846-cards-follow-the-work/build/round-2.gate.md | head -30; grep -n "standing" scripts/sdlc.py | head -40; cat .sdlc/work/846-cards-follow-the-work/checks.md
Exit: 0
Output:
    ```sh
    grep -qzE 'built[[:space:]]+and[[:space:]]+checked,[[:space:]]+waiting[[:space:]]+for[[:space:]]+its[[:space:]]+landing' docs/REFERENCE.md
    grep -czE 'nothing[[:space:]]+committed' docs/REFERENCE.md | grep -qx 0
    grep -qzE 'lasts[[:space:]]+only[[:space:]]+until[[:space:]]+a[[:space:]]+patch[[:space:]]+round[[:space:]]+opened[[:space:]]+after[[:space:]]+it' docs/REFERENCE.md
    grep -qzE 'A[[:space:]]+landing[[:space:]]+in[[:space:]]+flight[[:space:]]+is[[:space:]]+under[[:space:]]+Landing[[:space:]]+whatever[[:space:]]+its[[:space:]]+patch[[:space:]]+rounds[[:space:]]+say' docs/REFERENCE.md
    grep -qzE '`Fixed[[:space:]]+in[[:space:]]+patch[[:space:]]+round[[:space:]]+1[[:space:]]+·[[:space:]]+land[[:space:]]+it`' docs/REFERENCE.md
    grep -qzE '`<id>[[:space:]]+left[[:space:]]+the[[:space:]]+register`,[[:space:]]+`<id>[[:space:]]+taken[[:space:]]+by[[:space:]]+<change>`' docs/REFERENCE.md
    grep -qzE 'A[[:space:]]+put-back[[:space:]]+change[[:space:]]+with[[:space:]]+a[[:space:]]+patch[[:space:]]+round[[:space:]]+running[[:space:]]+is[[:space:]]+under[[:space:]]+Building[[:space:]]+unless[[:space:]]+its[[:space:]]+landing[[:sp
    grep -qzE 'PATCH-ROUNDS:[[:space:]]+<k>' plugins/factory/README.md
    ```

    ## The seed card names its gone seeds

    The page builds the gone line with `textContent`, never from a string of HTML, which only a revert
    of that line could change.

    ```sh
    grep -qF 'line.textContent = g.by ? `${g.id} taken by ${g.by}` : `${g.id} left the register`;' scripts/board.html
    grep -qF '(d.gone || []).map(goneLine)' scripts/board.html
    ```

### Call 2

Command:
    sed -n 13690,13720p scripts/sdlc.py; grep -n "standing" scripts/board.py scripts/run_records.py | head -20; grep -n "def nit_entries" -A25 scripts/sdlc.py | head -50
Exit: 0
Stages: 0 0
Output:
    2843-    except (OSError, UnicodeDecodeError) as e:
    2844-        return [], [f"can't be read: {e}"]
    2845-    nits: list[dict] = []
    2846-    problems: list[str] = []
    2847-    for e in inbox_entries(root):
    2848-        if not is_nit(e):
    2849-            continue
    2850-        fields = e["fields"]
    2851-        raised = NIT_RAISED_RE.match(fields.get("Raised by", ""))
    2852-        paths = fields.get("Paths", "")
    2853-        nit = {
    2854-            "id": e["id"],
    2855-            "theme": (fields.get("Theme") or "").strip(),
    2856-            "title": e["title"],
    2857-            "raised": e["date"],
    2858-            "by": raised.group(1) if raised else None,
    2859-            "pass": raised.group(2) if raised else None,
    2860-            "paths": [p.strip().strip("`") for p in paths.split(",") if p.strip()],
    2861-            "cost": fields.get("Cost"),
    2862-            "value": fields.get("Value"),

### Call 3

Command:
    grep -n "unread" scripts/sdlc.py | head; sed -n 228,245p scripts/board.py; git diff --stat 6f0c7ab HEAD -- tests/test_board.py | tail -2; grep -n "unread\|unreadable\|can't be read" tests/test_board.py | head
Exit: 0
Stages: 0 0
Output:
        remote_changes, remote_note = sdlc.remote_proposals(root, cfg, listing)
        # The register's standing this reading already took (846 R12); none when it failed, so a
        # failed read hides no draft.
        reg = register(root, home, cfg, listed)
        standing = reg.pop("standing", None)
        return {
            "board": MARKER, "repo": home.name, "repo_id": _repo_id(home), "trunk": trunk, "at": now,
            "changes": changes, "autopilot": autopilot_band(home, now),
            "register": reg,
            "seed_drafts": sdlc.run_records.seed_drafts(home, now, standing),
            "gate_queue": queue, "machine": sdlc.machine_use(home, trunk, factory_text),
            # The person's open instructions about the queue (434 R9), as `status` reads them.
    209:def test_a_blocking_decision_or_an_unreadable_reply_needs_the_person(repo) -> None:
    504:def test_an_unreadable_stop_record_is_a_stop_as_in_status(repo) -> None:
    2443:        "DECISION: ESCALATE\n\n`- ESCALATED: D1: the ux reviewer's finding is unread`\n",
    5372:def test_an_unreadable_autopilot_state_is_the_bands_problem(repo, case) -> None:
    9089:    """Leave `path` a file no reader can open: `mode` unreadable, `folder` a folder in its place,
    9281:            raise OSError("the register can't be read")
    9287:        assert sorted(drafts) == ["2026-11-06-1", "2026-11-08-1"], "an unread register hides none"
    9294:        raise OSError("the register can't be read")

### Call 4

Command:
    grep -nw "unread" scripts/sdlc.py | sed -n 1,20p; sed -n 13655,13690p scripts/sdlc.py | grep -n "unread\|nit_entries\|ideas" 
Exit: 0
Stages: 0 0
Output:
    7413:        return {"scope": [], "unread": why}
    7423:        return unread(f"didn't run: {e}")
    7427:        return unread(f"timed out after {CASE_SCOPE_TIMEOUT}s")
    7430:        return unread(
    7437:        return unread("printed no JSON")
    7439:        return unread("printed JSON that isn't an object")
    7444:        return unread("`cases` isn't a list of objects each with a string `name`")
    7448:        return unread("`cap_usd` isn't a non-negative number")
    7451:        return unread("`skills` isn't a list of names")
    7481:            return out | {"scope": [], "unread": f"no merge base with {trunk!r}"}
    7484:            # (325 R4): unread, never an empty scope.
    4:        for ref in [*ideas_of(r), *(r.get("fixes") or [])]
    6:    holder = {e["title"]: next((c for ref, c in named if ref_matches(ref, e)), None) for e in ideas}
    8:    states = {e["title"]: "building" for e in ideas if is_building(e) or e["title"] in building}
    14:        for e in ideas
    17:        e["title"] for e in ideas
    21:    for e in ideas:
    23:    every = sorted((e for e in ideas if states[e["title"]] == "ready"), key=lambda e: e["date"])
    29:    known = {e["title"] for e in ideas}
    34:    dangling = {t for e in ideas for t in e["after"] if t not in known}

### Call 5

Command:
    awk 'NR>=13560 && NR<=13720 && /unread/ {print NR": "$0}' scripts/sdlc.py; python3 -m pyflakes scripts/sdlc.py 2>&1 | grep -i undefined | head
Exit: 0
Stages: 1 1 0
Output:
    13653:     unread = not nits and any(p.startswith("can't be read:") for p in nit_problems)
    13712:     if not unread:

### Call 6

Command:
    sed -n 9270,9310p tests/test_board.py; uv run --group dev pytest tests/test_board.py -q -k "seed_draft or draft or gone or register" -p no:cacheprovider 2>&1 | tail -5
Exit: 0
Stages: 0 0
Output:
        def fails(*args, **kwargs):
            raise OSError("the register can't be read")

        monkeypatch.setattr(sdlc, "next_up", fails)
        st = board.state(repo)
        assert st["register"]["problem"].startswith("the register couldn't be read"), st["register"]
        assert sorted(d["seed"] for d in st["seed_drafts"]) == ["2026-11-06-1", "2026-11-08-1"], (
            "a failed read hides no card"
        )


    @needs_node
    def test_a_seed_card_names_each_seed_that_has_gone() -> None:
        """846 R12: a seed card names each id that has gone, `<id> left the register` or `<id> taken by
        <change>`, one line each, and its number lists only the ids the draft still holds, or, once its
        lead has gone, the ids that haven't, its lead only when none is left."""
        draft = {"seed": "2026-11-02-1", "ids": ["2026-11-02-1", "2026-11-05-1", "2026-11-06-1"],
                 "holds": ["2026-11-02-1"], "tier": 1, "title": "Drafts lose their title",
    ............                                                             [100%]
    12 passed, 809 deselected in 1.91s

