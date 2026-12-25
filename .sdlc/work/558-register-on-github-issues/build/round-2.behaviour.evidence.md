# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 963a6957-274c-4531-ac68-4d4fd29024b0
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/558-register-on-github-issues; ls .sdlc/work/558-register-on-github-issues .sdlc/work/558-register-on-github-issues/build; cat .sdlc/work/558-register-on-github-issues/build/round-2.gate.md | head -30; git diff HEAD --stat | tail -5; sed -n 255,310p scripts/register_github.py
Exit: 0
Output:
                        _marked(out, h, c, m.group(2))
                continue
            if m := SEED_RE.search(h.get("body") or ""):
                out["seeds"].setdefault(m.group(1), h["number"])
            if (theme := _theme_of(h)) is not None and KIND_LABELS["nit"] in h["labels"]:
                out["nits"].setdefault(theme, []).append(h["number"])
            ordered = sorted(h["comments"], key=lambda c: (c.get("created") or "", c.get("id") or 0))
            for c in ordered:
                first = (c.get("body") or "").replace("\r\n", "\n").partition("\n")[0]
                if (m := MARK_RE.match(first)) and m.group(1) in ("retired", "moved"):
                    _marked(out, h, c, m.group(2))
                    continue
                if m and m.group(1) == "notes":
                    if c.get("association") in TRUSTED:
                        out["notes"].setdefault(
                            m.group(2),
                            {
                                "issue": h["number"],
                                "comment": c["id"],
                                "text": c["body"].partition("\n")[2],

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/558-register-on-github-issues; grep -n "hostile_comment_changes_no_neighbour" -A60 tests/test_register_github.py | head -110; uv run --group dev pytest tests/test_register_github.py -q -n 2 2>&1 | tail -5; cat .sdlc/work/558-register-on-github-issues/checks.md | head -60
Exit: 0
Output:
    ```sh
    grep -qF '**The register on GitHub issues: `[register] backend`.**' docs/REFERENCE.md && grep -qF 'sdlc-register-sends.json' docs/REFERENCE.md && grep -qF 'sdlc-register.json' docs/REFERENCE.md && grep -qF 'register_github.py' AGENTS.md &&
    ```

    ## Retag wording gone

    R24 (nit 2026-12-25-3): `/sdlc:idea` has no retag, so its Step 4 preview list names none.

    ```sh
    ! grep -qi 'retag' skills/idea/SKILL.md
    ```

    ## Close deletes each nit

    R25 (nit 2026-12-25-4): the ranking section says close takes each nit out, not ship.

    ```sh
    tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF "line, and close takes each out of the register in the change's \`Close\` commit" && ! tr -s '[:space:]' ' ' < docs/REFERENCE.md | grep -qF 'line, and ship deletes each.'
    ```

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/558-register-on-github-issues; git diff HEAD~0 --stat -- tests/test_register_github.py | tail -2; grep -n "sdlc:retired" tests/test_register_github.py | head; python3 - <<'E'
    import importlib.util,sys
    sys.path.insert(0,'scripts')
    s=importlib.util.spec_from_file_location('rg','scripts/register_github.py');m=importlib.util.module_from_spec(s)
    try:
        s.loader.exec_module(m)
    except Exception as e: print("load",e)
    E
    sed -n 60,120p .sdlc/work/558-register-on-github-issues/checks.md | grep -n '^## '
Exit: 0
Output:
    386:        "<!-- sdlc:retired:2026-12-01-1 -->\n→ retired: declined\n\n## [2026-12-01-1]"
    483:    assert _issues(gh())[2]["comments"][0]["body"].startswith("<!-- sdlc:retired:2026-12-01-2")
    489:    assert bug["state"] == "CLOSED" and "sdlc:retired" in _labels(bug), bug
    501:        ["sdlc:retired"],
    503:        [_comment(9, 9, "<!-- sdlc:retired:2026-12-01-7 -->\n→ retired: declined\n")],
    684:        f"<!-- sdlc:retired:2026-12-01-2 -->\n→ taken in #{number}\n"
    689:    assert marks == ["<!-- sdlc:retired:2026-12-01-3 -->", "<!-- sdlc:entry:2026-12-01-4 -->",
    741:    assert issue["comments"][0]["body"].startswith("<!-- sdlc:retired:2026-12-01-1 -->")

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/558-register-on-github-issues; grep -n "stranger\|NONE" tests/test_register_github.py | head -20
Exit: 0
Output:
    125:               [entry(3, 3, NIT), _comment(3, 4, "Nice catch.", "NONE", "stranger"),
    221:            "2026-12-01-9", NIT.replace("01-3]", "01-9]")), "NONE", "stranger"), "isn't a member"),
    233:            "2026-12-01-1", IDEA, "→ retired: declined"), "NONE", "stranger"), "isn't a member"),
    235:    ids=["marker-below", "stranger", "too-long", "wrong-id", "open-fence", "second-heading",
    236:         "strangers-retired-mark"],
    471:def test_a_strangers_retired_mark_steers_no_retirement(tmp_path, gh, capsys, monkeypatch) -> None:
    478:        "2026-12-01-2", BUG, "→ retired: declined"), "NONE", "stranger"))  # fmt: skip
    877:    # A stranger's verdict-shaped comment records nothing.
    890:                    "NONE",

