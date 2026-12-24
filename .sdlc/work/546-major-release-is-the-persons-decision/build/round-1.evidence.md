# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 055417fa-5705-45ec-bc02-b01938cf0616
Task: build

### Call 1

Command:
    cd .sdlc/work/546-major-release-is-the-persons-decision && ls -R . && cat intent.md spec.md; cat plan.md decisions.md notes.md 2>/dev/null; git status --short; git log --oneline -3
Exit: 0
Output:
    built tested before anything depends on its new shape.>

    1.
    2.

    ## Tests

    <What proves each requirement, by requirement number. An automated test wherever one can reach.
    "Manual: run X, expect Y" is acceptable only where none can — write it down anyway so Stage 4 has
    something to execute.>

    ## Rollback

    <How to undo this if it goes wrong. `git revert <sha>` covers the code; say explicitly what it does
    *not* cover — anything created outside the repo, data already written, something downstream already
    pointed at a renamed thing. Name the command that undoes each.>
    ?? ./
    48da4588 File 2026-12-23-24
    9a90a321 Release 2.2.0
    6efa9fa6 Close 542-github-remote-through-ssh-alias

### Call 2

Command:
    git grep -n -i -E "\bmajor\b" -- . ':!.sdlc/work' ':!CHANGELOG.md' ':!.sdlc/retros' | cut -c1-260
Exit: 0
Output:
    (Bash completed with no output)

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/546-major-release-is-the-persons-decision && pwd && git grep -n -i -w "major" -- . ':!.sdlc/work' ':!CHANGELOG.md' ':!.sdlc/retros' | cut -c1-240; echo; git grep -n -E "IMPACTS|BUMPS|IMPACT_RE|_IMPACT\b|next_version|release_notes|release_due|_landed_late|_notes_of|_said_late" -- '*.py' | cut -c1-200
Exit: 0
Output:
    scripts/sdlc.py:9644:        out["bump"], out["next"] = next_version(out["version"], [c["impact"] for c in changes])
    scripts/sdlc.py:9647:            out["due"] = release_due(changes, rel, date.today())
    scripts/sdlc.py:9765:def release_due(changes: list[dict], rel: dict, today: date) -> dict:
    scripts/sdlc.py:9785:def release_notes(changes: list[dict], github: bool) -> str:
    scripts/sdlc.py:9965:    pick.update(changes=entry["changes"], notes=release_notes(entry["changes"], github))
    scripts/sdlc.py:14765:    n, days = a.get("release_due_after", (0, 0))
    scripts/sdlc.py:15375:    a["release_due_after"] = (rel_cfg["due_after_changes"], rel_cfg["due_after_days"])
    tests/test_feature_map.py:69:    terms |= {f"impact: {i}" for i in sdlc.IMPACTS}
    tests/test_land.py:1871:    assert all(f"`{part}`" in flat for part in factory.IMPACTS), "names the four values"
    tests/test_release.py:194:    assert sdlc.next_version(version, impacts) == (bump, nxt)
    tests/test_release.py:742:def test_status_says_release_due_once_the_batch_is_big_enough(tmp_path, capsys, monkeypatch):
    tests/test_release.py:763:    below = sdlc.release_due(_changes("minor", "minor", "minor", "minor", "patch"), RULES, today)
    tests/test_release.py:765:    at = sdlc.release_due(_changes("minor", "minor", "minor", "major", "minor"), RULES, today)
    tests/test_release.py:771:    out = sdlc.release_due(_changes("major"), {**RULES, "due_after_changes": 0}, date(2026, 11, 2))
    tests/test_release.py:778:    assert sdlc.release_due(batch, RULES, date(2026, 11, 14))["due"] is False
    tests/test_release.py:779:    out = sdlc.release_due(batch, RULES, date(2026, 11, 15))
    tests/test_release.py:786:    out = sdlc.release_due(_changes(*["minor"] * 9, closed="2026-01-01"), off, date(2026, 11, 2))
    tests/test_release_pull_request.py:777:def test_a_change_that_landed_late_is_never_lost(tmp_path, fake, remote, capsys) -> None:
    tests/test_train.py:1134:    """275 R3: `factory.py` never imports `sdlc.py`, so its `IMPACTS` is a copy, pinned here."""
    tests/test_train.py:1135:    assert factory.IMPACTS == sdlc.IMPACTS

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/546-major-release-is-the-persons-decision && sed -n '/^### 2026-12-23-18/,/^### /p;/^### 2026-12-23-20/,/^### /p' .sdlc/work/inbox.md; grep -n -A25 "2026-12-23-18\|2026-12-23-20" .sdlc/work/inbox.md | head -90; cat .sdlc/work/546-major-release-is-the-persons-decision/runs/spec-questions.md; ls .sdlc/work; ls templates
Exit: 0
Output:
    **Design notes:** every decision in them is taken, including the optional guide line about the deprecations file. They don't disagree with the intent, and they name no image or file I couldn't read.

    **Worth knowing:**

    - The design touches files the intent's list doesn't name: `scripts/closing.py`, `scripts/run_records.py`, the approver's prompt, the root README, the two maps, and the `status` and `retro` skills.
    - This repo's direction doc still says retiring `sdlc-factory:spec` would make the next major release. `release --check` will show that text until the next retrospective rewrites it. This change leaves it alone.
    546-major-release-is-the-persons-decision
    inbox.md
    changelog.md
    checks.md
    direction.md
    findings.md
    inbox.md
    intent.md
    issue.md
    notes.md
    plan.md
    retro.md
    spec.md

### Call 5

Command:
    sed -n 185,198p scripts/sdlc.py; sed -n 345,372p scripts/sdlc.py; echo ----; sed -n 1535,1590p scripts/sdlc.py; echo ----; sed -n 6940,7030p scripts/sdlc.py; echo; sed -n 9110,9175p scripts/sdlc.py
Exit: 0
Output:
            # these exactly and never reads or writes one that isn't here.
            "fields": {name: rec["fields"].get(name, []) for name in project_doc(home, cfg)[0]},
            # What the tracker posts on each issue the change's `closes:` line names, as it closes
            # them or, for a dropped change, sends them back to triage. Fixed text, the core's.
            "texts": closes_texts(folder.name),
        }
        parts = render_issue(home, folder, rec, branch, sha)
        if isinstance(parts, str):
            change["error"] = parts
        else:
            change["marker"], change["body"], change["comments"] = parts
        return change


    # ---------------------------------------------------------------- where a number comes from


    def state_path(home: Path, name: str) -> Path:
        """A file of the plugin's own state, as main has it: `.sdlc/<name>` in the main checkout,
        committed with the repo, in git or out of it."""

### Call 6

Command:
    sed -n 9262,9280p scripts/sdlc.py; echo ----; sed -n 9400,9480p scripts/sdlc.py; echo -----; sed -n 9480,9830p scripts/sdlc.py
Exit: 0
Output:
        lines = text.splitlines(keepends=True)
        at = next((i for i, line in enumerate(lines) if line.strip() == CHANGELOG_MARKER), None)
        if at is not None:
            head = "".join(lines[: at + 1])
            head += "" if head.endswith("\n") else "\n"
            rest = lines[at + 1 :]
            while rest and not rest[0].strip():
                rest.pop(0)
            return f"{head}\n{section}" + (f"\n{''.join(rest)}" if rest else "")
        first, _, rest = text.partition("\n")
        if first.startswith("# "):
            rest = rest.lstrip("\n")
            return f"{first}\n\n{section}" + (f"\n{rest}" if rest else "")
        return section + (f"\n{text}" if text else "")


    def _git_err(root: Path, *args: str) -> str | None:
        """None when the git command succeeds, else what it said: never empty, since a hook can fail
        a command without a word."""
        made = subprocess.run(

### Call 7

Command:
    sed -n 9830,10130p scripts/sdlc.py; echo ------; sed -n 3780,4235p scripts/closing.py
Exit: 0
Output:
        """The untracked files git doesn't ignore, by path from the repo root."""
        out = _git(home, "ls-files", "--others", "--exclude-standard", "-z") or ""
        return {p for p in out.split("\0") if p}


    def _put_back(home: Path, paths: list[str]) -> None:
        """Put these paths back as HEAD has them: unstaged, and their HEAD text checked out. A path
        HEAD lacks is left untracked, never deleted, and kept out of the checkout, whose whole
        pathspec git refuses over one path it can't match."""
        if not paths:
            return
        _git(home, "reset", "-q", "HEAD", "--", *paths)
        out = _git(home, "ls-tree", "-r", "--name-only", "-z", "HEAD", "--", *paths) or ""
        if known := [p for p in out.split("\0") if p]:
            _git(home, "checkout", "-q", "--", *known)


    def _lean(records: list[dict], metrics: bool) -> list[dict]:
    ...
    </persisted-output>

### Call 8

Command:
    grep -n "def _direction_text\|def _section\|def direction_open\|def closed_changes\|def dropped_changes\|TEMPLATE_READS\|_change_record(\|parse_trailers\|\[\"proposed\"\]\|\"proposed\"\|def _tracker_change\|_direction_text\|run_records\.\(IMPACT\|read_impact\)" scripts/*.py plugins/factory/scripts/*.py; grep -n "impact" scripts/retro.py scripts/metrics.py scripts/board.py scripts/run_records.py scripts/closing.py scripts/indicators.py scripts/trackers/*.py plugins/factory/scripts/*.py | cut -c1-190
Exit: 0
Output:
    plugins/factory/scripts/landing.py:3544:    return named[1].get("impact") if named else None
    plugins/factory/scripts/train.py:413:    impacts: list[str] | None = None,
    plugins/factory/scripts/train.py:417:    impact for any change (`--impact <NNN>=<part>`, `--by person` only, 275 R3). The plain
    plugins/factory/scripts/train.py:438:    return _train_command(root, begin, by, eject, stop, run, cancel, impacts)
    plugins/factory/scripts/train.py:449:    impacts: list[str] | None = None,
    plugins/factory/scripts/train.py:463:        return _train_begin(main, cfg, begin, by, impacts)
    plugins/factory/scripts/train.py:481:    impacts: list[str] | None = None,
    plugins/factory/scripts/train.py:509:    given, why = _persons_impacts(picked, by, impacts or [])
    plugins/factory/scripts/train.py:539:                          **({"impact": given[r["change"]]} if r["change"] in given else {})}
    plugins/factory/scripts/train.py:615:def _persons_impacts(
    plugins/factory/scripts/train.py:616:    picked: list[dict], by: str | None, impacts: list[str]
    plugins/factory/scripts/train.py:618:    """The impacts the person gave at the landing (275 R3), each `<NNN>=<part>`, by change: only
    plugins/factory/scripts/train.py:620:    One equal to the approver's (`read_impact()`) is no change, and left out. Or why not."""
    plugins/factory/scripts/train.py:621:    if impacts and by != "person":
    plugins/factory/scripts/train.py:622:        return {}, ("train --begin --impact needs --by person: an impact is given in the person's "
    plugins/factory/scripts/train.py:625:    for item in impacts:
    plugins/factory/scripts/train.py:628:            return {}, f"--impact {item}: {part!r} isn't one of {', '.join(factory.IMPACTS)}"
    plugins/factory/scripts/train.py:631:            return {}, f"--impact names {ident}, which isn't in the batch"
    plugins/factory/scripts/train.py:633:            return {}, f"--impact gives {at['change']} two impacts: {given[at['change']]}, {part}"
    plugins/factory/scripts/train.py:637:        if factory.landing.read_impact(tree / factory.work_rel(tree) / name) != part:

### Call 9

Command:
    grep -n "impact" scripts/sdlc.py | cut -c1-170; sed -n 8980,9000p scripts/sdlc.py; sed -n 11235,11300p scripts/sdlc.py; sed -n 13505,13580p scripts/sdlc.py; sed -n 13835,13880p scripts/sdlc.py
Exit: 75
Output:
    546-major-release-is-the-persons-decision: the machine's slots stayed short for 303.1s, so the command didn't run

### Call 10

Command:
    sed -n 9875,10140p scripts/sdlc.py
Exit: 75
Output:
    546-major-release-is-the-persons-decision: the machine's slots stayed short for 303.4s, so the command didn't run

### Call 11

Command:
    sed -n 3780,4000p scripts/closing.py
Exit: 75
Output:
    546-major-release-is-the-persons-decision: the machine's slots stayed short for 303.2s, so the command didn't run

### Call 12

Command:
    sed -n 4000,4235p scripts/closing.py
Exit: 75
Output:
    546-major-release-is-the-persons-decision: the machine's slots stayed short for 303.3s, so the command didn't run

### Call 13

Command:
    sed -n 6840,6942p scripts/sdlc.py; sed -n 3615,3700p scripts/run_records.py; sed -n 1,60p scripts/run_records.py; grep -n "^IMPACT\|^# ---" scripts/run_records.py | head -80
Exit: 75
Output:
    546-major-release-is-the-persons-decision: the machine's slots stayed short for 303s, so the command didn't run

### Call 14

Command:
    P=plugins/factory/scripts; sed -n 255,275p $P/landing.py; echo -----; sed -n 1640,1680p $P/landing.py; echo ----; sed -n 2460,2540p $P/landing.py; echo ----; sed -n 2705,2900p $P/landing.py; echo ----; sed -n 3530,3550p $P/landing.py; echo; sed -n 610,645p $P/train.py; echo; sed -n 10855,10872p $P/factory.py; sed -n 60,80p $P/autopilot.py; grep -n "impact" $P/autopilot.py $P/patch_round.py $P/parking.py $P/holding.py $P/evidence.py
Exit: 0
Output:
    # readable, but no call of autopilot's carries it since 465 R12: it never answers a look.
    DEBT_WEIGHTS = {"default": 1, "look": 2, "blocking": 3, "spec": 2, "intent": 1}


    # Change risk's weight for each signal kind (R26), every other kind 1, and the factors a landing
    # is multiplied by when its close pushed and when its train held more than one change:
    # `[autopilot.risk_weights]`. `impact` weighs 3 only for a major impact.
    RISK_WEIGHTS = {"sensitive": 3, "impact": 3, "escalated": 3, "resolved": 2, "unbuilt": 3,
                    "unreviewed": 2, "issue": 2}  # fmt: skip
    # The kinds the landing no longer gives, since it never edits code (456 R7): a host's weight for
    # one is a warning naming it retired, never a refusal.
    RETIRED_RISK = ("fixed", "kept")
    RISK_FACTORS = {"pushed": 2.0, "stacked": 1.5}


    # The highest tier autopilot opens, a bound the person sets: 1 opens only Tier 1 changes.
    LEVELS = (1, 2)

    plugins/factory/scripts/autopilot.py:69:# `[autopilot.risk_weights]`. `impact` weighs 3 only for a major impact.
    plugins/factory/scripts/autopilot.py:70:RISK_WEIGHTS = {"sensitive": 3, "impact": 3, "escalated": 3, "resolved": 2, "unbuilt": 3,

### Call 15

Command:
    grep -n "impact" scripts/sdlc.py | cut -c1-170; echo; grep -n "def requirements" -A75 scripts/metrics.py; sed -n 185,215p scripts/metrics.py; grep -n "def _plain_section" -B3 -A45 plugins/factory/scripts/factory.py; grep -n "REQ_[A-Z_]* = \|REQ_LABEL" -A4 scripts/metrics.py
Exit: 0
Output:
    3465-            and not (start_re.match(lines[j]) or HEADING_LINE_RE.match(lines[j]))
    3466-        ):
    3467-            j += 1
    3468-        ident = f"R{m.group(2)}" if plain else m.group(3)
    3469-        words = [m.group(3 if plain else 4).strip()] + [x.strip() for x in lines[i + 1 : j]]
    3470-        body = " ".join(w for w in words if w)
    3471-        items.append({"id": ident, "start": i, "end": j, "prefix": m.group(1), "plain": plain,
    3472-                      "text": body, "moved": body.startswith(MOVED),
    3473-                      "dropped": rewrite_marks(body)["kind"] == "drop"})  # fmt: skip
    3474-        i = j
    3475-    return items
    3476-
    2163:REQ_ITEM_RE = re.compile(r"^\s*(?:[-*+]\s+)?(?:\*\*)?R(\d+)[.:)]")
    2164:REQ_PLAIN_RE = re.compile(r"^(\d+)\.\s")
    2165-# An id named as a whole word, never `R1-ish` or `XR1`.
    2166:REQ_WORD_RE = re.compile(r"(?<![\w-])R\d+(?![\w-])")
    2167-
    2168-
    2169-def requirements(text: str) -> dict[str, str]:
    2170-    """A spec's requirements in order, `{id: text}`, from its `## Requirements` section alone, up

### Call 16

Command:
    sed -n 15345,15420p scripts/sdlc.py; grep -n '"holding"' scripts/*.py; sed -n 500,530p scripts/retro.py; sed -n 4645,4700p scripts/retro.py; sed -n 9471,9475p scripts/sdlc.py; sed -n 2290,2310p scripts/metrics.py
Exit: 0
Output:
        """`Sdlc-*` trailers back into a dict, or None when a commit has none."""
        out: dict = {"stages": {}, "roles": {}, "blocked": {}}
        found = False
        for line in (body or "").splitlines():
            m = re.match(r"^Sdlc-([A-Za-z]+):\s*(.*)$", line.strip())
            if not m:
                continue
            found = True
            key, rest = m.group(1).lower(), m.group(2).strip()
            if key in ("mode", "coverage", "base", "origin"):
                out[key] = rest
                continue
            words = rest.split()
            name = words[0] if words and "=" not in words[0] else None
            fields = {}
            for word in words[1:] if name else words:
                k, _, v = word.partition("=")
                fields[k] = _value(v)
            if key == "stage" and name:
                if isinstance(fields.get("reply"), str):

### Call 17

Command:
    sed -n 1,60p tests/test_release.py; echo ...; sed -n 95,260p tests/test_release.py; echo ....; sed -n 725,800p tests/test_release.py
Exit: 0
Output:
    @pytest.mark.portable
    def test_a_rule_at_zero_is_off() -> None:
        off = {"due_after_changes": 0, "due_after_days": 0}
        out = sdlc.release_due(_changes(*["minor"] * 9, closed="2026-01-01"), off, date(2026, 11, 2))
        assert out["due"] is False


    def test_status_leaves_the_section_out_where_releasing_isnt_set_up(tmp_path, capsys, monkeypatch):
        root = _repo(tmp_path, config="")
        assert "Unreleased" not in _status(root, capsys, monkeypatch)
        _close(root, "002-reopen-drafts", "minor")
        out = _status(root, capsys, monkeypatch)
        assert "■ Unreleased: 1\n    set release.version_files" in out


    def test_the_release_that_makes_a_retrospective_due_says_so(tmp_path, capsys, monkeypatch) -> None:
        """The repo starts tagged v0.4.2: one release, so nothing is due. The second makes two since
        the start, which both `release`'s report and `status` say, and neither runs anything."""

### Call 18

Command:
    sed -n 1,190p tests/test_release_pull_request.py; echo ....; sed -n 740,860p tests/test_release_pull_request.py
Exit: 0
Output:
        ran = (root / "ran").read_text(encoding="utf-8")
        if moved:
            pr._push_theirs(pr._teammate(tmp_path, remote), "main", {"a.txt": "x"}, "Theirs")
        _merge(tmp_path, remote, fake, BRANCH)
        code, out = _release(root, capsys)
        assert code == 0 and (root / "ran").read_text(encoding="utf-8") == ran, out
        assert ("prepared_stale" in out) is moved
        capsys.readouterr()
        assert sdlc.cmd_publish(root, True) == 0
        prepared = json.loads(capsys.readouterr().out)["prepared"]
        assert prepared == (None if moved else "pkg-0.5.0")


    def test_a_refused_tag_push_never_fails_the_release(tmp_path, fake, remote, capsys) -> None:
        """R14: `push_failed`, with the tag here and the record gone, for publish to push."""
        root = _repo(tmp_path)
        _yes(root, capsys)
        sha = _merge(tmp_path, remote, fake, BRANCH)
        hook = remote / "hooks" / "update"
        hook.write_text('#!/bin/sh\ncase "$1" in refs/tags/*) exit 1;; esac\n', encoding="utf-8")

### Call 19

Command:
    sed -n 1395,1475p tests/test_retro.py; grep -n "impact" tests/test_retro.py | head -40; grep -n "impact" tests/test_archive.py | head -30; grep -n "^def \|^async def " tests/test_bugs.py | head -80; grep -n "TEMPLATE_READS\|def test.*templat\|def test.*overrid" tests/*.py; grep -n "def .*requirements\|metrics.requirements" tests/*.py; sed -n 935,975p scripts/trackers/github.py
Exit: 0
Output:
        def _reconcile(self, url: str, change: dict) -> tuple[list[str], list[str], str | None]:
            """Labels and blocked-by links brought in line with the change: (done, skipped, error).
            Only managed labels and links to other changes' issues are ever removed."""
            # The project doc's fields are read only when it turns them on.
            extra = ",milestone,projectItems,assignees" if change.get("fields") else ""
            seen = self._view(url, "labels,blockedBy,subIssues" + extra)
            if seen is None:
                return [], [], f"gh issue view failed on {url}"
            have = {lb.get("name") for lb in seen.get("labels") or []}
            wanted = self._wanted(change)
            add = wanted - have
            drop = (have & self._managed(change)) - wanted
            done: list[str] = []
            skipped: list[str] = []
            # A GraphQL connection, `{"nodes": [...], "totalCount": n}`, not a list.
            nodes = (seen.get("blockedBy") or {}).get("nodes") or []
            linked = {str(b.get("number")) for b in nodes}
            wanted_links = set()
            for n in change["depends_on"]:
                ref = self._dependency(n)

### Call 20

Command:
    sed -n 105,116p guide/process.md | cut -c1-600; sed -n 160,175p guide/process.md; sed -n 440,535p guide/process.md; echo =====REF; sed -n 1895,1960p docs/REFERENCE.md; echo ...; sed -n 2085,2100p docs/REFERENCE.md; sed -n 2170,2182p docs/REFERENCE.md; sed -n 2292,2303p docs/REFERENCE.md; echo; cat templates/direction.md; sed -n 160,200p .sdlc/DIRECTION.md
Exit: 0
Output:
      call, not a seed.
    - **The none-serving `tests` theme** (6 changes serve no outcome): the suite's speed is this repo's
      own gate, which G8 already names; not an aim for users.
    - **Repeats beyond the three seeded** (44 paths touched by 3 or more changes within 7 days): the
      rest are `sdlc.py`, the shared docs and the skills every feature passes through, touched because
      the work is there, not churn; `factory_records.py`, `landing.py` and `AGENTS.md` are seeded.
    - **Rework questions:** 267 blame matches, most 355's and 359's machine lines taken on by their own
      follow-ups inside the window: planned, and M35 takes the machine code's seam.
    - **A test-times pass:** the timed suite ran out its 600 seconds while three factory runs held the
      machine; 2026-12-20-18 takes the drifted tests, and the next retrospective times the suite on an
      idle machine.
    - **The rules added** (one required field, the intent's `## Adds or removes`, from 430): too new to
      weigh against the stops.
    - **The three largest skills** (retro, ship, intent): no deterministic step found in them before,
      and no new one in this window's changes; not read again.
    - **Spend outliers** (349, 362 and others): test-harness and revert changes with few code lines,
      whose size explains them.
    - **One commit outside a change** (207a4a8a, the adoption test reading no global git config): a
      single fix, not a pattern.
    - **Nits:** none open.

### Call 21

Command:
    sed -n 150,165p README.md; sed -n 135,152p docs/FEATURES.md; sed -n 80,90p docs/PROCESS.md; F=plugins/factory; sed -n 268,290p $F/README.md; sed -n 1405,1420p $F/README.md; sed -n 150,165p $F/agents/approver.md; sed -n 140,150p $F/skills/land/SKILL.md; sed -n 208,242p $F/skills/land/SKILL.md; cat skills/release/SKILL.md; sed -n 325,350p skills/ship/SKILL.md; sed -n 138,150p skills/status/SKILL.md; sed -n 410,430p skills/retro/SKILL.md; grep -n "major" -i skills/*/*.md $F/skills/*/*.md | cut -c1-200
Exit: 0
Output:
       goal makes due gets a seed or a milestone for its first buildable piece, never the idea whole,
       and the idea stays where it is. Then say what the next **major** release would contain (the
       process doc's `impact:` table: users have to change what they do), or that none is planned.

       Last, **re-rank the register** for that direction, from `entries`, so status's Next up starts
       the next cycle in the order this retrospective decided. Propose only the lines that change,
       each with one reason:
       - `Priority: high` for what the new goals and milestones make urgent, or what a pass found
         biting now (stops past their target, a rule a seed says is broken, landed work unpushed);
       - `Priority: low` for what the direction puts off;
       - removing a `Priority:` line that no longer holds;
       - a `Theme:` for an entry without one, reusing a theme already in use when one fits.
    skills/release/SKILL.md:82:`major` is released as `minor` on purpose, and only a person decides 1.0.0. The script refuses a
    skills/retro/SKILL.md:3:description: Run a retrospective, the outermost loop — look across every change and release since the last one, from counts the script gathers, and make five passes (cost, arch
    skills/retro/SKILL.md:420:   and the idea stays where it is. Then say what the next **major** release would contain (the
    skills/ship/SKILL.md:335:**Release impact.** Propose the change's `impact:` (`major`, `minor`, `patch` or `none`) with
    skills/status/SKILL.md:142:**A release is recommended only when it is due**: `■ Release due` names why (a major change,
    plugins/factory/skills/land/SKILL.md:145:decide alone: a sensitive or irreversible path, `impact: major` or none proposed, an ESCALATE, a
    plugins/factory/skills/land/SKILL.md:213:`/sdlc-factory:build <NNN>`'s patch round. Take each change and its impact (`major`, `minor`,
    plugins/factory/skills/land/SKILL.md:237:`--impact <NNN>=<part>` to `--begin`, `<part>` the one of `major`, `minor`, `patch` or `none` you

### Call 22

Command:
    grep -n "def is_unfilled\|def _prompt\|def .*prompt" -A14 scripts/sdlc.py | head -120; grep -n "impact_now\|IMPACT_WAS\|IMPACT_BEFORE" -r scripts plugins tests | head; grep -n "run_records" tests/test_modules.py | head -40; grep -n "release_notes\|\.notes\b\|\"notes\"\]" scripts/retro.py scripts/board.py scripts/sdlc.py | head; sed -n 3395,3430p plugins/factory/scripts/factory.py; sed -n 2355,2385p tests/test_metrics.py; sed -n 2950,2975p tests/test_factory_loop.py; cat skills/release/pull-request.md | head -60
Exit: 0
Output:
      refusal gives the exact `git tag -a` command for the merged commit. It is the human's to run, once
      they agree that commit is the release; then release again does the rest.

    ## Step 2

    The script's `question` covers this run and the ones after it for the same release: once it is
    answered yes, making the commit again on a base branch that moved and finishing the release ask
    nothing more. `asks` is `true` again when what it named has changed: a change landed since, the
    human named another version or unit, the pull request was closed, or a change landed too late for
    the release's changelog.

    `cases` is never in the question: say where the skills' cases stand just above it.

    ## Step 3

    After a yes, give the run the `approves` printed with that question, beside the flags of the
    `--check` that printed it:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py release --approved <approves>

### Call 23

Command:
    sed -n 255,280p tests/test_bugs.py; sed -n 610,650p tests/test_bugs.py; sed -n 1500,1530p tests/test_archive.py; sed -n 285,350p tests/test_setup_lifecycle.py; sed -n 640,700p tests/test_sdlc.py; sed -n 515,560p tests/test_autopilot.py; sed -n 262,325p tests/test_autopilot.py; sed -n 1060,1112p tests/test_metrics.py; sed -n 1690,1712p tests/test_land.py;  sed -n 1770,1875p tests/test_land.py
Exit: 0
Output:
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "auto")
        assert code == 1 and "the gate is the person's" in out["refusals"][0], out
        assert "impact: major" in out["refusals"][0]


    LAND_SKILL = ROOT / "plugins" / "factory" / "skills" / "land" / "SKILL.md"


    def test_the_land_skill_passes_a_changed_impact_by_value() -> None:
        """275 R8: the skill passes each impact the person gave as `--impact <NNN>=<part>`, one of the
        four values, never their words; its quote of the details ends as the script's details do
        (499 R8), and its quote of the short form ends with the script's dialog answers."""
        text = LAND_SKILL.read_text(encoding="utf-8")
        flat = " ".join(text.split())
        assert "--impact <NNN>=<part>" in flat
        assert all(f"`{part}`" in flat for part in factory.IMPACTS), "names the four values"
        long = factory.landing.land_question([_entry("001-a")], "main")
        details = long.rsplit(" (", 1)[0]
        quoted = [ln for ln in text.splitlines() if ln.startswith("> `Land <n> changes")]
        assert len(quoted) == 1 and quoted[0].endswith(f"{details[-30:]}`"), quoted

### Call 24

Command:
    sed -n 1125,1225p tests/test_train.py; sed -n 420,440p tests/test_train_lifecycle.py; sed -n 535,560p tests/test_train_lifecycle.py; grep -n "def _by_live" -A25 tests/test_train_lifecycle.py; sed -n 60,100p tests/test_feature_map.py; sed -n 725,760p tests/test_surface.py; grep -n "test_the_docs\|Which part\|below 1.0\|major" tests/test_skills.py tests/test_defaults.py tests/test_docs*.py | head; ls tests | tr '\n' ' '
Exit: 0
Output:
        _record(root, "2026-10-05")
        _close(root, "001-reopen-drafts", impact="minor")
        _close(root, "002-keep-one-draft", impact="patch")
        _release(root, "1.1.0", ["status", "new", "close"], ["intent", "close"], 4)
        rows = _surface(root)["growth"]
        assert [r["tag"] for r in rows] == ["v1.0.0", "v1.1.0"]
        assert (rows[0]["commands"], rows[0]["skills"], rows[0]["keys"]) == (2, 1, 3)
        assert rows[0]["change"] is None and rows[0]["capability"] is None
        assert rows[1]["change"]["commands"] == 1 and rows[1]["change"]["skills"] == 1
        assert rows[1]["change"]["keys"] == 1 and rows[1]["change"]["doc_lines"] == 1
        assert rows[1]["capability"] == ["001-reopen-drafts"]
        # Before the registry, no command can be counted, and nothing is subtracted from it.
        _git(root, "tag", "-d", "v1.0.0")
        rows = _surface(root)["growth"]
        assert [r["tag"] for r in rows] == ["v0.9.0", "v1.1.0"]
        assert rows[0]["commands"] is None and rows[0]["keys"] is None
        assert rows[1]["change"]["commands"] is None

    (eval):1: no matches found: tests/test_docs*.py
    conftest.py factory_helpers.py fixtures in_process.py intents.py lifecycles.py orphans.py prompts round_gate.py test_acceptance.py test_adoption.py test_archive.py test_autopilot.py test_base_ci.py test_board_browser.py test_board.py test_b

### Call 25

Command:
    cat > /tmp/plan546.py <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/546-major-release-is-the-persons-decision/plan.md")
    t = p.read_text(encoding="utf-8")
    head = t.split("## Files to change")[0]
    body = '''## Files to change

    Code:

    - `scripts/run_records.py`: `IMPACT_WAS` (`major` → `breaking`) and `impact_now()`, the one reading
      of the old name; `change_risk()` reads a saved signal through it. Not named `read_impact`, which
      the factory's `landing.py` has, since `tests/test_modules.py` refuses a name defined in both.
    - `scripts/sdlc.py`: `IMPACTS`, `BUMPS`, `load_change()`, `cmd_ship()`, `_tracker_change()`,
      `next_version()`, `_change_record()`, `closed_changes()`, `release_due()`, `release_notes()` with
      a one-line helper, a merge of late lines and the two headings, `next_major()` in
      `_release_plan()`, `TEMPLATE_READS`, `cli_status()`'s `fixing` (R19), and the config comment.
      Reused: `_section()`, `_direction_text()`, `a["holding"]`.
    - `scripts/closing.py`: `_landed_late()` takes the one-line helper and `_notes_of()` the merge.
    - `scripts/retro.py`: `_work_class()` and `_growth()` test `("breaking", "minor")`.
    - `scripts/metrics.py`: `requirements()` (R18), and the docstring on an old `major`.
    - `plugins/factory/scripts/factory.py` (`IMPACTS`, `IMPACT_RE`, which still matches `major`),
      `landing.py` (`read_impact()`, `persons_impact()`, the signal), `autopilot.py` (a comment).

    Docs, skills and prompts: `guide/process.md`, `docs/REFERENCE.md`, `templates/direction.md`,
    `docs/FEATURES.md`, `docs/PROCESS.md` (read; its "one major" is a release, so it may stand),
    `README.md`, `skills/ship`, `skills/release`, `skills/status`, `skills/retro`,
    `plugins/factory/README.md`, `plugins/factory/skills/land/SKILL.md`,
    `plugins/factory/agents/approver.md`; then `.sdlc/setup.json` by `sdlc.py record`.

    Tests: `tests/test_release.py`, `test_release_units.py`, `test_release_pull_request.py`,
    `test_retro.py`, `test_archive.py`, `test_sdlc.py`, `test_setup_lifecycle.py`, `test_bugs.py`,
    `test_metrics.py`, `test_land.py`, `test_train.py`, `test_train_lifecycle.py`,
    `test_autopilot.py`; and this folder's `checks.md` (new).

    ## Work order

    1. **The name, end to end in core.** The reading in `run_records.py`, `IMPACTS` in both scripts,
       every point the spec's table names in `sdlc.py`, ship's refusal, the tracker's vocabulary,
       `retro.py`, and the feature map's entry the gate asks for.
    2. **The version and when one is due.** `next_version()`, `release_due()`.
    3. **The notes.** The groups in `release_notes()`, then a late change's line in `closing.py`.
    4. **What the person sees.** `next_major`, the template's prompt and `TEMPLATE_READS`.
    5. **The factory.** The approver's line, a train already begun, the signal, autopilot's weight.
    6. **The two nits.** `metrics.requirements()`, `status`'s bugs.
    7. **Docs, skills and prompts**, `checks.md`, `sdlc.py record`.

    ## Tests

    - R1: `test_train.py::test_factory_impacts_match_sdlcs`, `test_feature_map.py`.
    - R2: `test_release.py`, a change closed with `impact: major` and a trailer that says it, read by
      `unreleased`, `release --check` and `closed_changes()`; `test_retro.py`, `impacts`, the work
      class and the growth row.
    - R3: `test_land.py` (the approver's line, a train begun before), `test_autopilot.py` (a saved
      signal), `test_sdlc.py` (a shipped, unclosed change).
    - R4: `test_sdlc.py`, the refusal with the file's bytes kept, and the rerun once shipped.
    - R5: `test_archive.py`, sync swaps `impact: major` and leaves `impact: high`.
    - R6, R8: `test_release.py`'s parametrized cases and `release_due()`; `test_release_units.py`.
    - R7: `test_release.py`, `--version` to 1.0.0 and 3.0.0, and one no greater refused.
    - R9: `test_retro.py`, its major tests untouched and a `breaking` change in a minor release.
    - R10, R11: `test_release.py`, the whole text in three cases, and the tag, commit and changelog;
      the pull request's body in `test_release_pull_request.py`.
    - R12: `test_release_pull_request.py`, approved notes with and without the heading.
    - R13: `test_release.py` (each null case, a filled section, units) and
      `test_release_pull_request.py` (the key unchanged).
    - R14: `test_setup_lifecycle.py`.
    - R15: `test_land.py`, `test_train.py`, `test_autopilot.py`, moved to `breaking`.
    - R16, R17: `checks.md`, *The docs name breaking* and *No skill offers major*; the drift test.
    - R18: `test_metrics.py`. R19: `test_bugs.py`.

    ## Rollback

    `git revert <sha>` covers the code and docs. It doesn't cover:

    - **A change shipped as `impact: breaking` before the revert.** The old script reads that value as a
      problem and blocks the next release. Its history can't be edited, so before a revert, release
      those changes, or put the value back into `IMPACTS` with the revert.
    - **A release made meanwhile.** Its tag and notes stay as they were made.
    - **An issue's `impact: breaking` label.** The old script doesn't manage it; remove it by hand with
      `gh issue edit <n> --remove-label "impact: breaking"`.
    '''
    p.write_text(head + body, encoding="utf-8", newline="\n")
    EOF
    python3 /tmp/plan546.py; grep -n "impact_\|^def \|^IMPACT" scripts/run_records.py | sed -n 1,30p; grep -n "PROMPT_RE = " -B4 -A3 scripts/sdlc.py; grep -n "^STAGE_LIFECYCLE\|^# The tiers\|^LANDED" -B6 scripts/run_records.py; echo $SDLC_CPUS; sed -n 60,95p tests/test_release.py; grep -n "def _close" -A25 tests/test_retro.py | head -60;  sed -n 3320,3350p tests/test_retro.py
Exit: 0
Output:
        _close(root, "004-bug-seed", idea="2026-10-01-1")
        _close(root, "005-process", files=(".sdlc/SDLC.md",))
        _close(root, "006-nit-seed", idea="2026-10-01-2")
        _close(root, "007-theme-seed", idea="2026-10-01-3", impact="none")
        _close(root, "008-small", impact="patch")
        _close(root, "009-mixed", fixes="2026-10-01-1", impact="minor")
        work = {c["name"]: c["work"] for c in _retro(root)["changes"]}
        assert {n: w["class"] for n, w in work.items()} == {
            "001-fix-by-fixes": "fix", "002-new-thing": "capability", "003-rework-it": "fix",
            "004-bug-seed": "fix", "005-process": "process", "006-nit-seed": "debt",
            "007-theme-seed": "debt", "008-small": "debt", "009-mixed": "fix",
        }  # fmt: skip
        assert {n: w["by"] for n, w in work.items()} == {
            "001-fix-by-fixes": "fixes", "002-new-thing": "impact: minor", "003-rework-it": "reworks",
            "004-bug-seed": "bug seed", "005-process": "process paths", "006-nit-seed": "nit seed",
            "007-theme-seed": "theme: refactor", "008-small": "impact: patch", "009-mixed": "fixes",
        }  # fmt: skip
        assert work["009-mixed"]["also"] == ["capability"]
        assert work["005-process"]["also"] == ["debt"]
        assert work["002-new-thing"]["also"] == []

### Call 26

Command:
    sed 's/, newline="\\n")/)/' /tmp/plan546.py > /tmp/plan546b.py && python3 /tmp/plan546b.py && head -20 .sdlc/work/546-major-release-is-the-persons-decision/plan.md && rm /tmp/plan546.py /tmp/plan546b.py; uv run --group dev python --version
Exit: 0
Output:
    created: 2026-12-24
    updated: 2026-12-24
    ---

    # 546 — A major release is the person's decision, never added up from changes · plan

    > Produced by Claude Code **plan mode**, then saved here once you approve it. Don't hand-write
    > this — the value is that Claude read the codebase first. Copy the approved plan
    > from ~/.claude/plans/ and trim it to the sections below.

    ## Files to change

    Code:

    - `scripts/run_records.py`: `IMPACT_WAS` (`major` → `breaking`) and `impact_now()`, the one reading
      of the old name; `change_risk()` reads a saved signal through it. Not named `read_impact`, which
    Using CPython 3.14.11
    Creating virtual environment at: .venv
    Installed 12 packages in 74ms
    Python 3.14.11

### Call 27

Command:
    cat > /tmp/s1.py <<'EOF'
    from pathlib import Path
    def sub(path, *pairs):
        p = Path(path); t = p.read_text(encoding="utf-8")
        for a, b in pairs:
            assert t.count(a) == 1, (path, t.count(a), a)
            t = t.replace(a, b)
        p.write_text(t, encoding="utf-8", newline="\n")

    sub("tests/test_release.py", (
    '''@pytest.mark.parametrize(
        "version, impacts, bump, nxt",
    ''', '''def test_an_impact_major_in_history_reads_as_breaking(tmp_path: Path, capsys) -> None:
        """546 R2: a change closed with `impact: major`, landed by a trailer that says it too, is
        `breaking` wherever history is read, and no problem; the commits stay as written."""
        root = _repo(tmp_path, "1.2.3")
        _ship(root, "002-drop-the-old-export", "major", "Drop the old export")
        landed = "Sdlc-Landed: by=person impact=major proposed=major"
        _git(root, "commit", "-q", "--amend", "-m", "ship 002", "-m", landed)
        _git(root, "rm", "-r", "-q", ".sdlc/work/002-drop-the-old-export")
        _git(root, "commit", "-q", "-m", "Close 002-drop-the-old-export")
        [rec] = sdlc.closed_changes(root, "v1.2.3", "main")
        assert (rec["impact"], rec["problems"]) == ("breaking", [])
        assert rec["landed"] == {"by": "person", "impact": "breaking", "proposed": "breaking"}
        assert [c["impact"] for c in _unreleased(root)["changes"]] == ["breaking"]
        code, out = _run(capsys, sdlc.cmd_release, root, True)
        assert code == 0 and out["changes"][0]["impact"] == "breaking", out
        assert "(breaking)" in out["notes"] and "major" not in out["notes"]
        assert landed in _git(root, "log", "-1", "--format=%B", "HEAD~1"), "history is never rewritten"


    @pytest.mark.parametrize(
        "version, impacts, bump, nxt",
    '''))

    sub("tests/test_retro.py", (
    '''def test_work_mix_counts_an_unreadable_impact_as_unmeasured''',
    '''@pytest.mark.parametrize("written", ["breaking", "major"])
    def test_a_breaking_change_is_counted_as_itself(tmp_path: Path, monkeypatch, written) -> None:
        """546 R2: `impact: major` in history counts under `breaking`, never `minor`, its class
        `capability` by `impact: breaking`, and it is one of a growth row's `capability`."""
        root = _repo(tmp_path)
        _git(root, "tag", "-a", "v1.0.0", "-m", "v1.0.0")
        _close(root, "001-drop-the-export", impact=written)
        _git(root, "tag", "-a", "v1.1.0", "-m", "v1.1.0")
        out = _retro(root)
        assert out["impacts"] == {"breaking": 1} and out["problems"] == []
        assert out["changes"][0]["work"] == {
            "class": "capability", "by": "impact: breaking", "also": [],
        }  # fmt: skip
        monkeypatch.setattr(sdlc, "_own_repo", lambda home: True)
        rows, _ = sdlc.retro._growth(root, sdlc.load_config(root)[0], None)
        assert rows[-1]["capability"] == ["001-drop-the-export"]


    def test_work_mix_counts_an_unreadable_impact_as_unmeasured'''))

    sub("tests/test_sdlc.py", (
    "impact must be one of major|minor|patch|none, got ''", "impact must be one of breaking|minor|patch|none, got ''"),
    ('''def test_the_intent_template_has_an_empty_impact_line''',
    '''def test_ship_refuses_major_naming_breaking_and_a_shipped_one_stands(
        tmp_path: Path, capsys
    ) -> None:
        """546 R4: `major` is a word of the past: a change not yet shipped is refused, its intent byte
        for byte as it was, told `breaking` and whose call a major version is; one already shipped
        with it isn't refused on a rerun."""
        d = _change(tmp_path, "001-x", _fm(stage="build", impact="major"))
        before = (d / "intent.md").read_bytes()
        assert sdlc.cmd_ship(tmp_path, "001") == 1
        said = capsys.readouterr().err
        assert "`impact: breaking`" in said and "/sdlc:release" in said, said
        assert (d / "intent.md").read_bytes() == before
        (d / "intent.md").write_text(_fm(stage="shipped", impact="major"), encoding="utf-8")
        assert sdlc.cmd_ship(tmp_path, "001") == 0, capsys.readouterr().err
        assert "impact: major" in (d / "intent.md").read_text(encoding="utf-8")


    def test_a_shipped_changes_old_major_is_no_problem(tmp_path: Path) -> None:
        """546 R3: a change shipped with `impact: major` and not yet closed reads as `breaking`, and
        `vet` reports nothing of it."""
        _change(tmp_path, "001-x", _fm(stage="shipped", impact="major"))
        a = sdlc.analyze(tmp_path)
        assert [r["impact"] for r in a["changes"]] == ["breaking"]
        assert not [p for p in a["problems"] if "impact" in p["detail"]], a["problems"]


    def test_the_intent_template_has_an_empty_impact_line'''))

    sub("tests/test_archive.py", (
    '''def test_sync_retitles_the_issue_after_the_intent_is_retitled(''',
    '''def test_sync_takes_off_the_impact_major_label_it_once_set(tmp_path, gh, capsys) -> None:
        """546 R5: a change whose `impact: major` now reads `breaking` carries that label alone, and a
        host's own `impact: high` stays."""
        root = _repo(tmp_path)
        folder = _open(root)
        state = gh()
        state["issues"][0]["labels"] += [{"name": "impact: major"}, {"name": "impact: high"}]
        _put(state)
        _set(folder, "impact:\\n", "impact: major\\n")
        code, out = _sync(root, capsys, "001")
        assert code == 0, out
        names = {lb["name"] for lb in gh()["issues"][0]["labels"] if lb["name"].startswith("impact")}
        assert names == {"impact: breaking", "impact: high"}


    def test_sync_retitles_the_issue_after_the_intent_is_retitled('''))
    EOF
    uv run --group dev python /tmp/s1.py && grep -n '"changes"' scripts/sdlc.py | sed -n 1,8p; sed -n 2880,2910p scripts/sdlc.py; T="tests/test_release.py::test_an_impact_major_in_history_reads_as_breaking tests/test_retro.py::test_a_breaking_change_is_counted_as_itself tests/test_sdlc.py::test_ship_refuses_major_naming_breaking_and_a_shipped_one_stands tests/test_sdlc.py::test_a_shipped_changes_old_major_is_no_problem tests/test_archive.py::test_sync_takes_off_the_impact_major_label_it_once_set"; uv run --group dev pytest -q $=T 2>&1 | grep -E "^(E  |FAILED|ERROR|[0-9]+ )" | cut -c1-200
Exit: 0
Output:
    E        +  where 0 = <function cmd_ship at 0x10c24c720>(PosixPath('<tmp>/pytest-of-<user>/pytest-5168/test_ship_refuses_major_naming0'), '001')
    E        +    where <function cmd_ship at 0x10c24c720> = sdlc.cmd_ship
    E       AssertionError: assert ['major'] == ['breaking']
    E
    E         At index 0 diff: 'major' != 'breaking'
    E         Use -v to get more diff
    E       AssertionError: assert {'impact: hig...mpact: major'} == {'impact: bre...impact: high'}
    E
    E         Extra items in the left set:
    E         'impact: major'
    E         Extra items in the right set:
    E         'impact: breaking'
    E         Use -v to get more diff
    FAILED tests/test_release.py::test_an_impact_major_in_history_reads_as_breaking
    FAILED tests/test_retro.py::test_a_breaking_change_is_counted_as_itself[breaking]
    FAILED tests/test_retro.py::test_a_breaking_change_is_counted_as_itself[major]
    FAILED tests/test_sdlc.py::test_ship_refuses_major_naming_breaking_and_a_shipped_one_stands
    FAILED tests/test_sdlc.py::test_a_shipped_changes_old_major_is_no_problem - A...
    FAILED tests/test_archive.py::test_sync_takes_off_the_impact_major_label_it_once_set
    6 failed in 4.99s

### Call 28

Command:
    cat > /tmp/c1.py <<'EOF'
    from pathlib import Path
    def sub(path, *pairs):
        p = Path(path); t = p.read_text(encoding="utf-8")
        for a, b in pairs:
            assert t.count(a) == 1, (path, t.count(a), a)
            t = t.replace(a, b)
        p.write_text(t, encoding="utf-8", newline="\n")

    sub("scripts/run_records.py", (
    '''# Who passed the batch's gate, on each landed change's commit''',
    '''# The impact a change recorded before 546, and what it is read as: a reading of history, which is
    # never rewritten, so it is kept for good and is no shim. Used where a recorded impact enters the
    # code (an intent, an approver's line, a train's state, a landing's trailer), and nowhere after.
    IMPACT_WAS = {"major": "breaking"}


    def impact_now(value: str) -> str:
        """What a recorded impact is read as: `breaking` for the old `major`, any other as written."""
        return IMPACT_WAS.get(value, value)


    # Who passed the batch's gate, on each landed change's commit'''))

    sub("scripts/sdlc.py", (
    '''# repo has said it while the diff was in front of someone.
    ''' if False else '''# reaching a release has said it while the diff was in front of someone.
    IMPACTS = ("major", "minor", "patch", "none")
    ''' if False else '''IMPACTS = ("major", "minor", "patch", "none")
    ''',
    '''# `run_records.impact_now()` reads the `major` an older change recorded as `breaking`.
    IMPACTS = ("breaking", "minor", "patch", "none")
    '''),
    ('''    rec["impact"] = str(post.get("impact") or "")
        if rec["impact"] and''', '''    rec["impact"] = run_records.impact_now(str(post.get("impact") or ""))
        if rec["impact"] and'''),
    ('''    rec["impact"] = str(post.get("impact") or "")
        rec["created"]''', '''    rec["impact"] = run_records.impact_now(str(post.get("impact") or ""))
        rec["created"]'''),
    ('''        impact, named = "", []
        if impact not in IMPACTS:
    ''', '''        impact, named = "", []
        if _stage(path) == "shipped":
            impact = run_records.impact_now(impact)  # stamped before `breaking`: a rerun, not a call
        elif impact in run_records.IMPACT_WAS:
            print(
                f"⚠  {path.name}/intent.md: `impact: {impact}` is now "
                f"`impact: {run_records.impact_now(impact)}`: write that, and re-run. A major version "
                "is the person's to name at release (/sdlc:release X.0.0), never a change's. Not "
                "stamping.",
                file=sys.stderr,
            )
            return 1
        if impact not in IMPACTS:
    '''),
    ('''        # The labels a tracker may set or remove.
            "vocabulary": {"tier": list(TIER_ARTIFACTS), "stage": STAGES, "impact": list(IMPACTS)},
    ''', '''        # The labels a tracker may set or remove: an impact's old name too, which nothing sets any
            # more, so the next sync takes that label off.
            "vocabulary": {"tier": list(TIER_ARTIFACTS), "stage": STAGES,
                           "impact": [*IMPACTS, *run_records.IMPACT_WAS]},
    '''),
    ('''                rec["landed"] = (own or {}).get("landed")
    ''', '''                if landed := (own or {}).get("landed"):
                        was = {k: landed[k] for k in ("impact", "proposed") if k in landed}
                        now = {k: run_records.impact_now(v) for k, v in was.items()}
                        rec["landed"] = {**landed, **now}
    '''),
    )
    sub("scripts/retro.py", (
    '''    if impact in ("major", "minor"):''', '''    if impact in ("breaking", "minor"):'''),
    ('''if c["impact"] in ("major", "minor")''', '''if c["impact"] in ("breaking", "minor")'''),
    ('''and the `major` and `minor` changes between them''', '''and the `breaking` and `minor` changes between them'''))
    sub("plugins/factory/scripts/factory.py", (
    '''IMPACTS = ("major", "minor", "patch", "none")
    IMPACT_RE = re.compile(r"^\\s*- IMPACT:\\s*(major|minor|patch|none)\\b")''',
    '''IMPACTS = ("breaking", "minor", "patch", "none")
    # `major` is an approver's line from before `breaking`, which `landing.read_impact()` reads as it.
    IMPACT_RE = re.compile(r"^\\s*- IMPACT:\\s*(breaking|major|minor|patch|none)\\b")'''))
    sub("docs/FEATURES.md", ("- **`impact: major`**: someone", "- **`impact: breaking`**: someone"))
    EOF
    uv run --group dev python /tmp/c1.py && T="tests/test_release.py::test_an_impact_major_in_history_reads_as_breaking tests/test_retro.py::test_a_breaking_change_is_counted_as_itself tests/test_sdlc.py::test_ship_refuses_major_naming_breaking_and_a_shipped_one_stands tests/test_sdlc.py::test_a_shipped_changes_old_major_is_no_problem tests/test_archive.py::test_sync_takes_off_the_impact_major_label_it_once_set tests/test_sdlc.py::test_ship_refuses_without_a_release_impact_then_ships_once_set tests/test_feature_map.py tests/test_train.py::test_factory_impacts_match_sdlcs"; uv run --group dev pytest -q $=T 2>&1 | grep -E "^(E  |FAILED|ERROR|[0-9]+ )" | cut -c1-200; sed -n 645,660p scripts/retro.py >/dev/null; sed -n 4650,4656p scripts/retro.py; grep -n "def _stage" -A8 scripts/sdlc.py | head -20
Exit: 0
Output:
            return None, "only in the plugin's own repo"
    7286:def _stage_change(
    7287-    tree: Path,
    7288-    path: Path,
    7289-    leave: list[str] | tuple[str, ...],
    7290-    add: list[str] | tuple[str, ...] = (),
    7291-) -> tuple[list[str], str | None]:
    7292-    """Stage what change `path` owns in its checkout `tree`, but `leave`: every tracked path with
    7293-    uncommitted edits, its own untracked files (`_own_untracked()`) and the untracked paths `add`
    7294-    names; never by `-A`: the paths are named after `--`. Nothing outside git. A path already
    --
    7516:def _stage(folder: Path) -> str | None:
    7517-    """The stage the folder's intent.md says; None when it has none that parses."""
    7518-    intent = folder / "intent.md"
    7519-    if not intent.is_file():
    7520-        return None
    7521-    try:
    7522-        return frontmatter.load(intent).get("stage")
    7523-    except Exception:
    7524-        return None

### Call 29

Command:
    grep -n "def test" tests/test_release_units.py | head -30; sed -n 20,110p tests/test_release_units.py; sed -n 501,530p tests/test_release.py; sed -n 555,582p tests/test_release_units.py
Exit: 0
Output:
    def test_retro_reads_unit_tags(tmp_path: Path) -> None:
        """R13: every unit's tags count as releases, a lookalike of none doesn't, and the major rule
        compares a tag with the one before it of its own unit: `writer/v2.3.0` after
        `reader/v1.0.1` is no major release."""
        root = _repo(tmp_path, tags=False)
        _tag_at(root, "reader/v1.0.0", "2026-01-01T00:00:00")
        _tag_at(root, "v-reader-9.9.9", "2026-01-02T00:00:00")
        _close(root, "002-reader", ["reader/a.txt"], "patch")
        _tag_at(root, "reader/v1.0.1", "2026-01-03T00:00:00")
        _tag_at(root, "writer/v2.3.0", "2026-01-04T00:00:00")
        cfg = _cfg(root)
        tags = sdlc._release_tags(root, cfg, None)
        assert {t["tag"] for t in tags} == {"reader/v1.0.0", "writer/v2.3.0", "reader/v1.0.1"}
        assert {t["unit"] for t in tags} == {"reader", "writer"}
        due = sdlc.retro_due(root, cfg)
        assert due["releases"] and not any("major" in w for w in due["why"])
        rec = next(c for c in sdlc.closed_changes(root, None, "main") if c["id"] == "002")
        assert sdlc.retro._release_of(root, cfg, rec["sha"], rec) == "reader/v1.0.1"
        assert set(sdlc.retro._tag_times(root, cfg)) >= {"reader/v1.0.1", "writer/v2.3.0"}
        assert sdlc.retro._commands_commit("Release reader 1.1.0, writer 2.3.1")

### Call 30

Command:
    cat > /tmp/s2.py <<'EOF'
    from pathlib import Path
    def sub(path, *pairs):
        p = Path(path); t = p.read_text(encoding="utf-8")
        for a, b in pairs:
            assert t.count(a) == 1, (path, t.count(a), a)
            t = t.replace(a, b)
        p.write_text(t, encoding="utf-8", newline="\n")
    sub("tests/test_release.py", (
    '''        ("0.4.2", ["major"], "minor", "0.5.0"),
            ("1.2.3", ["minor", "major"], "major", "2.0.0"),
            ("1.2.3", ["none", "none"], None, None),
    ''', '''        ("0.4.2", ["breaking"], "minor", "0.5.0"),
            ("1.2.3", ["breaking"], "minor", "1.3.0"),
            ("1.2.3", ["patch", "breaking", "minor"], "minor", "1.3.0"),
            ("1.2.3", ["patch"], "patch", "1.2.4"),
            ("1.2.3", ["none", "none"], None, None),
    '''),
    ('''def test_the_highest_impact_decides_and_major_stays_minor_below_1(version, impacts, bump, nxt):
        assert sdlc.next_version(version, impacts) == (bump, nxt)
    ''', '''def test_the_highest_impact_decides_and_none_makes_a_major(version, impacts, bump, nxt):
        """546 R6: a breaking change counts as a minor one, at any version."""
        assert sdlc.next_version(version, impacts) == (bump, nxt)


    @pytest.mark.parametrize(
        "now, impact, version, refused",
        [
            ("0.4.2", "patch", "1.0.0", False),
            ("2.1.0", "none", "3.0.0", False),
            ("2.1.0", "breaking", "3.0.0", False),
            ("2.1.0", "patch", "2.7.4", False),
            ("2.1.0", "breaking", "2.1.0", True),
            ("2.1.0", "breaking", "1.9.9", True),
        ],
    )
    def test_a_major_version_is_the_one_the_person_names(
        tmp_path: Path, capsys, now, impact, version, refused
    ) -> None:
        """546 R7: `--version` alone makes one, whatever the changes' impacts; any version greater than
        the current one is taken, and no other."""
        root = _repo(tmp_path, now)
        _close(root, "002-reopen-drafts", impact)
        code, out = _run(capsys, sdlc.cmd_release, root, True, version)
        assert (code == 1) is refused, out
        if refused:
            assert "isn't greater than" in out["refusals"][0]
        else:
            assert out["next"] == version
    '''),
    ('''_changes("minor", "minor", "minor", "major", "minor")''', '''_changes("minor", "minor", "minor", "breaking", "minor")'''),
    ('''def test_one_major_change_is_due_alone() -> None:
        out = sdlc.release_due(_changes("major"), {**RULES, "due_after_changes": 0}, date(2026, 11, 2))
        assert out["due"] and out["why"] == ["major change 000"]
    ''', '''def test_one_breaking_change_is_due_alone() -> None:
        """546 R8."""
        rules = {**RULES, "due_after_changes": 0}
        out = sdlc.release_due(_changes("breaking"), rules, date(2026, 11, 2))
        assert out["due"] and out["why"] == ["breaking change 000"]
    '''))
    sub("tests/test_retro.py", (
    '''def test_releases_before_the_last_retrospective_dont_count(''',
    '''def test_a_breaking_change_in_a_minor_release_makes_no_retrospective_due(tmp_path: Path) -> None:
        """546 R9: the major rule reads the version alone, never the changes' impacts."""
        root = _repo(tmp_path)
        _tag(root, "1.4.0")
        _record(root, "2026-10-10")
        _close(root, "001-drop-the-export", impact="breaking")
        _tag(root, "1.5.0")
        assert _due(root) == {"due": False, "why": [], "releases": ["v1.5.0"]}


    def test_releases_before_the_last_retrospective_dont_count('''))
    EOF
    uv run --group dev python /tmp/s2.py
Exit: 0
Output:
    (Bash completed with no output)

### Call 31

Command:
    sed -n 299,320p tests/test_release_units.py; cat > /tmp/s2b.py <<'EOF'
    from pathlib import Path
    p = Path("tests/test_release_units.py"); t = p.read_text(encoding="utf-8")
    a = "def test_a_unit_without_its_tag_gets_its_own_hint("
    assert t.count(a) == 1
    t = t.replace(a, '''def test_a_breaking_change_bumps_a_unit_as_a_minor(tmp_path: Path) -> None:
        """546 R6: by the same rule as a repo without units."""
        root = _repo(tmp_path)
        _close(root, "002-writer", ["writer/a.txt"], "breaking")
        units = {e["name"]: e for e in sdlc.unreleased(root, _cfg(root))["units"]}
        assert (units["writer"]["bump"], units["writer"]["next"]) == ("minor", "2.4.0")
        assert units["writer"]["due"]["why"] == ["breaking change 002"]
        assert units["reader"]["next"] is None


    ''' + a)
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev python /tmp/s2b.py; T="tests/test_release.py::test_the_highest_impact_decides_and_none_makes_a_major tests/test_release.py::test_a_major_version_is_the_one_the_person_names tests/test_release.py::test_one_breaking_change_is_due_alone tests/test_release.py::test_a_release_is_due_at_five_minor_changes_and_not_before tests/test_release_units.py::test_a_breaking_change_bumps_a_unit_as_a_minor tests/test_retro.py::test_a_breaking_change_in_a_minor_release_makes_no_retrospective_due"; echo "$T" > /tmp/t2; uv run --group dev pytest -q $=T 2>&1 | grep -E "^(E   |FAILED|ERROR|[0-9]+ )" | cut -c1-160
Exit: 0
Output:
    E       AssertionError: assert (None, None) == ('minor', '0.5.0')
    E
    E         At index 0 diff: None != 'minor'
    E         Use -v to get more diff
    E       AssertionError: assert (None, None) == ('minor', '1.3.0')
    E
    E         At index 0 diff: None != 'minor'
    E         Use -v to get more diff
    E       assert (False)
    E       assert (False)
    E       AssertionError: assert (None, None) == ('minor', '2.4.0')
    E
    E         At index 0 diff: None != 'minor'
    E         Use -v to get more diff
    FAILED tests/test_release.py::test_the_highest_impact_decides_and_none_makes_a_major[0.4.2-impacts2-minor-0.5.0]
    FAILED tests/test_release.py::test_the_highest_impact_decides_and_none_makes_a_major[1.2.3-impacts3-minor-1.3.0]
    FAILED tests/test_release.py::test_one_breaking_change_is_due_alone - assert ...
    FAILED tests/test_release.py::test_a_release_is_due_at_five_minor_changes_and_not_before
    FAILED tests/test_release_units.py::test_a_breaking_change_bumps_a_unit_as_a_minor
    5 failed, 13 passed in 2.27s

### Call 32

Command:
    cat > /tmp/c2.py <<'EOF'
    from pathlib import Path
    def sub(path, *pairs):
        p = Path(path); t = p.read_text(encoding="utf-8")
        for a, b in pairs:
            assert t.count(a) == 1, (path, t.count(a), a)
            t = t.replace(a, b)
        p.write_text(t, encoding="utf-8", newline="\n")
    sub("scripts/sdlc.py", (
    '''# Lowest first, so the index is the rank. `none` is listed in a release but never bumps it.
    BUMPS = ("patch", "minor", "major")
    ''', '''# The parts the changes can add up to, lowest first, so the index is the rank: a `breaking` change
    # counts as a `minor`, `none` is listed in a release but never bumps it, and a major version is
    # only ever the one a person names (`--version`).
    BUMPS = ("patch", "minor")
    '''),
    ('''    """(the part bumped, the new version) for these impacts; (None, None) when none counts. Below
        1.0.0 a `major` is released as `minor`: 1.0.0 is its own decision, made with `--version`."""
        counted = [i for i in impacts if i in BUMPS]
    ''', '''    """(the part bumped, the new version) for these impacts; (None, None) when none counts. Never
        a major version, whatever the impacts: that one is a person's decision (546)."""
        counted = [part for i in impacts if (part := "minor" if i == "breaking" else i) in BUMPS]
    '''),
    ('''    if part == "major" and major == 0:
            part = "minor"
        if part == "major":
            return part, f"{major + 1}.0.0"
    ''', ''),
    ('''    any `major`, `due_after_changes` changes''', '''    any `breaking`, `due_after_changes` changes'''),
    ('''if c.get("impact") in ("major", "minor")]''', '''if c.get("impact") in ("breaking", "minor")]'''),
    ('''    majors = [c["id"] for c in changes if c.get("impact") == "major"]
        if majors:
            why.append(f"major change {', '.join(majors)}")
    ''', '''    breaking = [c["id"] for c in changes if c.get("impact") == "breaking"]
        if breaking:
            why.append(f"breaking change {', '.join(breaking)}")
    '''),
    ('''old. A major change is always due.''', '''old. A breaking change is always due.'''),
    )
    EOF
    uv run --group dev python /tmp/c2.py; grep -n "A breaking change is always due" -B3 -A2 scripts/sdlc.py; T=$(cat /tmp/t2); uv run --group dev pytest -q $=T tests/test_release.py::test_an_impact_major_in_history_reads_as_breaking 2>&1 | tail -4 | cut -c1-200
Exit: 0
Output:
    354-        "deprecations": ".sdlc/deprecations.toml",
    355-        # When `status` says a release is due, rather than only listing what's unreleased: this
    356-        # many changes of impact minor or higher, or the oldest unreleased close this many days
    357:        # old. A breaking change is always due. 0 turns that rule off.
    358-        "due_after_changes": 5,
    359-        "due_after_days": 14,
    ...................                                                      [100%]
    19 passed in 1.74s

### Call 33

Command:
    cat > /tmp/s3.py <<'EOF'
    from pathlib import Path
    def sub(path, *pairs):
        p = Path(path); t = p.read_text(encoding="utf-8")
        for a, b in pairs:
            assert t.count(a) == 1, (path, t.count(a), a)
            t = t.replace(a, b)
        p.write_text(t, encoding="utf-8", newline="\n")
    sub("tests/test_release_units.py", ("def test_a_unit_without_its_tag_gets_its_own_hint(", "@pytest.mark.portable\ndef test_a_unit_without_its_tag_gets_its_own_hint("))
    sub("tests/test_release.py", (
    '''def _changes(*impacts: str, closed: str = "2026-11-01") -> list[dict]:''',
    '''def _noted(*impacts: str) -> list[dict]:
        return [{"id": f"{i:03}", "title": f"Change {i}", "slug": "x", "impact": imp}
                for i, imp in enumerate(impacts, 1)]  # fmt: skip


    @pytest.mark.portable
    @pytest.mark.parametrize(
        "impacts, github, notes",
        [
            (
                ("minor", "breaking", "none", "breaking", "patch"),
                True,
                "**Breaking changes**\\n\\n"
                "- 002 Change 2 (breaking) #2\\n"
                "- 004 Change 4 (breaking) #4\\n\\n"
                "**Other changes**\\n\\n"
                "- 001 Change 1 (minor) #1\\n"
                "- 003 Change 3 (none) #3\\n"
                "- 005 Change 5 (patch) #5",
            ),
            (("breaking",), False, "**Breaking changes**\\n\\n- 001 Change 1 (breaking)"),
            (("minor", "patch"), False, "- 001 Change 1 (minor)\\n- 002 Change 2 (patch)"),
        ],
        ids=["both", "only-breaking", "none-breaking"],
    )
    def test_the_notes_lead_with_the_breaking_changes(impacts, github, notes) -> None:
        """546 R10: under a heading of their own, each change still on its one line; with none, the
        notes are the plain list."""
        assert sdlc.release_notes(_noted(*impacts), github) == notes


    def test_the_breaking_heading_reaches_the_tag_the_commit_and_the_changelog(
        tmp_path: Path, capsys
    ) -> None:
        """546 R11: git strips a line opening with `#` from a tag's message, so the heading is bold."""
        root = _repo(tmp_path, "2.1.0", CONFIG + 'changelog = "CHANGELOG.md"\\n')
        _close(root, "002-reopen-drafts", "minor")
        _close(root, "003-drop-the-export", "breaking")
        code, out = _run(capsys, sdlc.cmd_release, root)
        assert code == 0 and out["next"] == "2.2.0", out
        heads = ["**Breaking changes**", "**Other changes**"]
        for text in (
            _git(root, "tag", "-l", "--format=%(contents)", "v2.2.0"),
            _git(root, "log", "-1", "--format=%B"),
            (root / "CHANGELOG.md").read_text(encoding="utf-8"),
        ):
            assert [ln for ln in text.splitlines() if ln.startswith("**")] == heads, text
            assert text.index("003 drop") < text.index("002 reopen"), text


    def _changes(*impacts: str, closed: str = "2026-11-01") -> list[dict]:'''))
    sub("tests/test_release_pull_request.py", (
    '''    """R12: below 1.0 a `major` is released as `minor`, so neither is over a minor's bump."""''',
    '''    """R12: a `breaking` change counts as a `minor`, so it isn't over a minor's bump."""'''),
    ('''_theirs(tmp_path, remote, "major:002-late")''', '''_theirs(tmp_path, remote, "breaking:002-late")'''),
    ('''"002-late (major)")''', '''"002-late (breaking)")'''),
    ('''def test_a_late_change_to_another_unit_asks_nothing(''',
    '''@pytest.mark.parametrize("headed", [True, False])
    def test_a_late_breaking_change_joins_the_breaking_ones(
        tmp_path, fake, remote, capsys, headed
    ) -> None:
        """546 R11, R12: a `breaking` change that landed late is under the one `**Breaking changes**`
        line in the tag's notes, whether or not the approved ones had it; any other comes last. The
        pull request's body carries the heading the approved notes had."""
        root = _repo(tmp_path)
        if headed:
            _land(root, "002-first", "breaking", "First")
        _yes(root, capsys)
        assert ("**Breaking changes**" in _open(fake)[0]["body"]) is headed
        _theirs(tmp_path, remote, "patch:003-small", "breaking:004-gone")
        _merge(tmp_path, remote, fake, BRANCH)
        shown = _check(root, capsys)
        _refused(root, capsys, "004-gone (breaking)")
        shown = _check(root, capsys)
        code, out = _release(root, capsys, approved=shown["approves"])
        assert code == 0, out
        told = _git(root, "tag", "-l", "--format=%(contents)", "v0.5.0").strip().splitlines()[2:]
        assert [line[:20] for line in told if line] == [
            "**Breaking changes**", *(["- 002 First (breakin"] if headed else []),
            "- 004 gone (breaking", "**Other changes**", "- 001 A thing (minor", "- 003 small (patch) ",
        ], told  # fmt: skip


    @pytest.mark.portable
    def test_a_late_change_after_breaking_ones_alone_gets_its_own_heading() -> None:
        """546 R12: notes with no other change gain the second heading; late notes with nothing
        breaking anywhere stay the plain list."""
        late = [{"impact": "patch", "note": "- 003 Small (patch)"}]
        alone = "**Breaking changes**\\n\\n- 002 Gone (breaking)"
        assert sdlc.late_notes(alone, late) == f"{alone}\\n\\n**Other changes**\\n\\n- 003 Small (patch)"
        assert sdlc.late_notes("- 001 A (minor)", late) == "- 001 A (minor)\\n- 003 Small (patch)"
        assert sdlc.late_notes(alone, []) == alone


    def test_a_late_change_to_another_unit_asks_nothing('''))
    EOF
    uv run --group dev python /tmp/s3.py; echo 'tests/test_release.py::test_the_notes_lead_with_the_breaking_changes tests/test_release.py::test_the_breaking_heading_reaches_the_tag_the_commit_and_the_changelog tests/test_release_pull_request.py::test_a_late_breaking_change_joins_the_breaking_ones tests/test_release_pull_request.py::test_a_late_change_after_breaking_ones_alone_gets_its_own_heading tests/test_release_pull_request.py::test_a_late_change_no_higher_than_the_bump_says_nothing_of_it tests/test_release_pull_request.py::test_a_change_that_landed_late_is_never_lost' > /tmp/t3; T=$(cat /tmp/t3); uv run --group dev pytest -q $=T 2>&1 | grep -E "^(E   |FAILED|ERROR|[0-9]+ )" | cut -c1-160
Exit: 0
Output:
    E             - 003 drop the export (breaking)
    E           assert [] == ['**Breaking ...er changes**']
    E
    E             Right contains 2 more items, first extra item: '**Breaking changes**'
    E             Use -v to get more diff
    E       AssertionError: assert ('**Breaking changes**' in 'Merge it with *Rebase and merge*. The next `/sdlc:release` then tags the merged commit v0.5.0: a squa
    E       AssertionError: ['- 001 A thing (minor) #1', '- 003 small (patch) #3', '- 004 gone (breaking) #4']
    E       assert ['- 001 A thi...ne (breaking'] == ['**Breaking ...all (patch) ']
    E
    E         At index 0 diff: '- 001 A thing (minor' != '**Breaking changes**'
    E         Right contains 2 more items, first extra item: '- 001 A thing (minor'
    E         Use -v to get more diff
    E       AttributeError: module 'sdlc_pr' has no attribute 'late_notes'. Did you mean: 'release_notes'?
    FAILED tests/test_release.py::test_the_notes_lead_with_the_breaking_changes[both]
    FAILED tests/test_release.py::test_the_notes_lead_with_the_breaking_changes[only-breaking]
    FAILED tests/test_release.py::test_the_breaking_heading_reaches_the_tag_the_commit_and_the_changelog
    FAILED tests/test_release_pull_request.py::test_a_late_breaking_change_joins_the_breaking_ones[True]
    FAILED tests/test_release_pull_request.py::test_a_late_breaking_change_joins_the_breaking_ones[False]
    FAILED tests/test_release_pull_request.py::test_a_late_change_after_breaking_ones_alone_gets_its_own_heading
    6 failed, 3 passed in 8.72s

### Call 34

Command:
    cat > /tmp/c3.py <<'EOF'
    from pathlib import Path
    def sub(path, *pairs):
        p = Path(path); t = p.read_text(encoding="utf-8")
        for a, b in pairs:
            assert t.count(a) == 1, (path, t.count(a), a)
            t = t.replace(a, b)
        p.write_text(t, encoding="utf-8", newline="\n")
    sub("scripts/sdlc.py", (
    '''def release_notes(changes: list[dict], github: bool) -> str:
        """One line per change: its number, title and impact, and its issue when GitHub numbers it."""
        return "\\n".join(
            f"- {c['id']} {c['title'] or c['slug']} ({c['impact']})"
            + (f" #{int(c['id'])}" if github else "")
            for c in changes
        )
    ''',
    '''# The notes' headings, there only when a change is `breaking`. Bold, not `###`: `git tag -a -m`
    # strips each line opening with `#`, and `gh release create --notes-from-tag` reads that message.
    BREAKING_HEAD = "**Breaking changes**"
    OTHER_HEAD = "**Other changes**"


    def release_note(c: dict, github: bool) -> str:
        """A change's one line: its number, title and impact, and its issue when GitHub numbers it."""
        line = f"- {c['id']} {c['title'] or c['slug']} ({c['impact']})"
        return line + (f" #{int(c['id'])}" if github else "")


    def _notes(breaking: list[str], others: list[str]) -> str:
        """The notes of these lines: the breaking ones first, each group under its heading, or the
        plain list with none breaking."""
        if not breaking:
            return "\\n".join(others)
        groups = ((BREAKING_HEAD, breaking), (OTHER_HEAD, others))
        return "\\n\\n".join(f"{head}\\n\\n" + "\\n".join(lines) for head, lines in groups if lines)


    def release_notes(changes: list[dict], github: bool) -> str:
        """One line per change (`release_note()`), the breaking ones first (`_notes()`)."""
        return late_notes("", [{"impact": c["impact"], "note": release_note(c, github)}
                               for c in changes])  # fmt: skip


    def late_notes(notes: str, late: list[dict]) -> str:
        """`notes` with each `late` change's `note` added to its group: a `breaking` one's under the
        one breaking heading, any other's after everything else. Notes with no heading are all other
        changes, as are those a release before 546 made."""
        breaking: list[str] = []
        others: list[str] = []
        into = others
        for line in notes.splitlines():
            if line in (BREAKING_HEAD, OTHER_HEAD):
                into = breaking if line == BREAKING_HEAD else others
            elif line:
                into.append(line)
        for c in late:
            (breaking if c["impact"] == "breaking" else others).append(c["note"])
        return _notes(breaking, others)
    '''))
    sub("scripts/closing.py", (
    '''                          "note": sdlc.release_notes([rec], github)})  # fmt: skip''',
    '''                          "note": sdlc.release_note(rec, github)})  # fmt: skip'''),
    ('''    """A unit's notes for its tag: the approved ones, then each late change's."""
        return "\\n".join([unit["notes"], *(c["note"] for c in r.late if unit["tag"] in c["tags"])])
    ''', '''    """A unit's notes for its tag: the approved ones, with each late change's in its group."""
        return sdlc.late_notes(unit["notes"], [c for c in r.late if unit["tag"] in c["tags"]])
    '''))
    EOF
    uv run --group dev python /tmp/c3.py; T=$(cat /tmp/t3); uv run --group dev pytest -q $=T 2>&1 | tail -4 | cut -c1-200; sed -n 230,262p templates/direction.md; grep -n "direction" scripts/sdlc.py | sed -n 1,12p
Exit: 0
Output:
    .........                                                                [100%]
    9 passed in 9.78s
    316:        "direction": ".sdlc/DIRECTION.md",
    450:    "process", "review", "policy", "health", "direction", "project", "product", "insights",
    455:# Templates `config` names besides the change artifacts: the direction doc /sdlc:retro drafts, the
    460:    "direction.md",
    945:    # Not the direction doc, which the first retrospective writes, nor the project, product,
    947:    optional = ("direction", "project", "product", "health", "insights")
    1240:    `normcase` for `platform` (`os.name`), so on Windows in any case or slash direction, and a
    1620:    # The direction doc's proposed intents this change opens (`I3`), as text (341 R4).
    10740:# retrospective and sets direction. What can be counted is counted here, so the skill reads one
    10947:    "commit the direction doc, the inbox and the report as `Retrospective <date>`, the insights "
    11057:# retrospective proposed for `/sdlc:intent`), in the direction doc; an outcome is `- O1. …`,
    11067:    "G": ("goal", "- ", "the direction doc"),

### Call 35

Command:
    cat > /tmp/s4.py <<'EOF'
    from pathlib import Path
    def sub(path, *pairs):
        p = Path(path); t = p.read_text(encoding="utf-8")
        for a, b in pairs:
            assert t.count(a) == 1, (path, t.count(a), a)
            t = t.replace(a, b)
        p.write_text(t, encoding="utf-8", newline="\n")
    sub("tests/test_release.py", (
    '''def _noted(*impacts: str) -> list[dict]:''',
    '''PLANNED = "# Direction\\n\\n## Next major release\\n\\n{text}\\n\\n## Dropped findings\\n\\nNone.\\n"
    PROMPT = sdlc._section(
        (ROOT / "templates" / "direction.md").read_text(encoding="utf-8"), "Next major release"
    )


    @pytest.mark.parametrize(
        "doc, text",
        [
            (None, None),
            (b"\\xff\\xfe not text", None),
            (b"# Direction\\n\\n## Goals\\n\\n- G1. Fewer lost drafts\\n", None),
            (PLANNED.format(text="").encode(), None),
            (PLANNED.format(text=PROMPT).encode(), None),
            (PLANNED.format(text="None planned.").encode(), "None planned."),
            (PLANNED.format(text="Shared drafts.\\n\\nAfter M2, `<sync>` first.").encode(),
             "Shared drafts.\\n\\nAfter M2, `<sync>` first."),
        ],
        ids=["no-doc", "unreadable", "no-section", "empty", "the-prompt", "none-planned", "filled"],
    )  # fmt: skip
    def test_check_shows_the_next_major_release_the_direction_doc_plans(
        tmp_path: Path, capsys, doc, text
    ) -> None:
        """546 R13: the section as written beside the version, and null with nothing to show; never a
        refusal, nor another version."""
        root = _repo(tmp_path)
        if doc is not None:
            (root / ".sdlc" / "DIRECTION.md").write_bytes(doc)
            _git(root, "add", "-A")
            _git(root, "commit", "-q", "-m", "direction")
        _close(root, "002-reopen-drafts", "breaking")
        code, out = _run(capsys, sdlc.cmd_release, root, True)
        want = {"path": ".sdlc/DIRECTION.md", "text": text} if text else None
        assert (code, out["refusals"], out["next"]) == (0, [], "0.5.0"), out
        assert out["next_major"] == want


    def _noted(*impacts: str) -> list[dict]:'''))
    sub("tests/test_release_units.py", (
    '''def test_release_one_unit(tmp_path: Path, capsys)''',
    '''def test_the_next_major_release_is_shown_once_for_the_repo(tmp_path: Path, capsys) -> None:
        """546 R13: beside the units, never on one of them."""
        root = _repo(tmp_path)
        doc = "# Direction\\n\\n## Next major release\\n\\nShared drafts.\\n"
        (root / ".sdlc" / "DIRECTION.md").write_text(doc, encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "direction")
        _close(root, "002-reader", ["reader/a.txt"], "minor")
        capsys.readouterr()
        assert sdlc.cmd_release(root, True) == 0
        out = json.loads(capsys.readouterr().out)
        assert out["next_major"] == {"path": ".sdlc/DIRECTION.md", "text": "Shared drafts."}
        assert [u["name"] for u in out["units"]] == ["reader"] and "next_major" not in out["units"][0]


    def test_release_one_unit(tmp_path: Path, capsys)'''))
    sub("tests/test_release_pull_request.py", (
    '''def test_a_late_change_to_another_unit_asks_nothing(''',
    '''def test_the_next_major_release_is_shown_and_no_part_of_the_yes(
        tmp_path, fake, remote, capsys
    ) -> None:
        """546 R13: a release through a pull request shows the direction doc's text too, and the key a
        yes gives is the same whatever it says."""
        root = _repo(tmp_path)
        before = _check(root, capsys)
        assert before["next_major"] is None
        doc = root / ".sdlc" / "DIRECTION.md"
        doc.write_text("# Direction\\n\\n## Next major release\\n\\nShared drafts.\\n", encoding="utf-8")
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "Retrospective 2026-12-01")
        _git(root, "push", "-q", "origin", "main")
        after = _check(root, capsys)
        assert after["next_major"] == {"path": ".sdlc/DIRECTION.md", "text": "Shared drafts."}
        assert (after["approves"], after["next"]) == (before["approves"], before["next"])


    def test_a_late_change_to_another_unit_asks_nothing('''))
    sub("tests/test_setup_lifecycle.py", (
    '''def test_changed_template_is_reported(''',
    '''def test_an_override_direction_without_next_major_release_is_breaking(
        repo: Path, plugin: Path
    ) -> None:
        """546 R14: `release --check` reads the section, so an override without it is misread."""
        (repo / ".sdlc" / "templates").mkdir()
        text = (ROOT / "templates" / "direction.md").read_text(encoding="utf-8")
        (plugin / "templates" / "direction.md").write_text(text, encoding="utf-8")
        (repo / ".sdlc" / "templates" / "direction.md").write_text(
            text.replace("## Next major release", "## Later"), encoding="utf-8"
        )
        (breaking,) = sdlc.drift(repo)["breaking"]
        assert breaking["where"] == ".sdlc/templates/direction.md"
        assert "## Next major release" in breaking["detail"]


    def test_changed_template_is_reported('''))
    EOF
    uv run --group dev python /tmp/s4.py; grep -n "^import json" tests/test_release_units.py; echo 'tests/test_release.py::test_check_shows_the_next_major_release_the_direction_doc_plans tests/test_release_units.py::test_the_next_major_release_is_shown_once_for_the_repo tests/test_release_pull_request.py::test_the_next_major_release_is_shown_and_no_part_of_the_yes tests/test_setup_lifecycle.py::test_an_override_direction_without_next_major_release_is_breaking tests/test_setup_lifecycle.py::test_template_reads_exist_in_the_plugins_templates' > /tmp/t4; T=$(cat /tmp/t4); uv run --group dev pytest -q $=T 2>&1 | grep -E "^(E   |FAILED|ERROR|[0-9]+ )" | cut -c1-160
Exit: 0
Output:
    E       KeyError: 'next_major'
    E       KeyError: 'next_major'
    E       KeyError: 'next_major'
    E       KeyError: 'next_major'
    E       KeyError: 'next_major'
    E       KeyError: 'next_major'
    E       KeyError: 'next_major'
    E       KeyError: 'next_major'
    E       ValueError: not enough values to unpack (expected 1, got 0)
    FAILED tests/test_release.py::test_check_shows_the_next_major_release_the_direction_doc_plans[no-doc]
    FAILED tests/test_release.py::test_check_shows_the_next_major_release_the_direction_doc_plans[unreadable]
    FAILED tests/test_release.py::test_check_shows_the_next_major_release_the_direction_doc_plans[no-section]
    FAILED tests/test_release.py::test_check_shows_the_next_major_release_the_direction_doc_plans[empty]
    FAILED tests/test_release.py::test_check_shows_the_next_major_release_the_direction_doc_plans[the-prompt]
    FAILED tests/test_release.py::test_check_shows_the_next_major_release_the_direction_doc_plans[none-planned]
    FAILED tests/test_release.py::test_check_shows_the_next_major_release_the_direction_doc_plans[filled]
    FAILED tests/test_release_units.py::test_the_next_major_release_is_shown_once_for_the_repo
    FAILED tests/test_release_pull_request.py::test_the_next_major_release_is_shown_and_no_part_of_the_yes
    FAILED tests/test_setup_lifecycle.py::test_an_override_direction_without_next_major_release_is_breaking
    10 failed, 1 passed in 2.80s

### Call 36

Command:
    cat > /tmp/c4.py <<'EOF'
    from pathlib import Path
    def sub(path, *pairs):
        p = Path(path); t = p.read_text(encoding="utf-8")
        for a, b in pairs:
            assert t.count(a) == 1, (path, t.count(a), a)
            t = t.replace(a, b)
        p.write_text(t, encoding="utf-8", newline="\n")
    sub("scripts/sdlc.py", (
    '''def _release_plan(
    ''', '''def next_major(home: Path, cfg: dict) -> dict | None:
        """The direction doc's *Next major release*, `{path, text}` as written, which release's person
        sees beside the version proposed (546): a fact, never compared with the batch. None with no doc
        that reads, or a section that is absent, empty or still the template's prompt."""
        try:
            text = _section(_direction_text(home, cfg), "Next major release")
        except (OSError, ValueError):
            return None
        if not text or re.fullmatch(r"<[^<>]+>", text):
            return None
        return {"path": cfg["docs"]["direction"], "text": text}


    def _release_plan(
    '''),
    ('''        "notes": "",
            "refusals": refusals,
            "done": [],
            "skipped": [],
            "undo": None,
        }
        holders''', '''        "notes": "",
            "next_major": next_major(home, cfg),
            "refusals": refusals,
            "done": [],
            "skipped": [],
            "undo": None,
        }
        holders'''),
    ('''    # The board's plan hint counts the paths this section names.
    ''', '''    # `release --check` shows this section beside the version it proposes.
        "direction.md": {"headings": ("Next major release",)},
        # The board's plan hint counts the paths this section names.
    '''))
    sub("templates/direction.md", (
    '''<What the next release that changes what its users do would contain, and why it is major (see the
    `impact:` table in the process doc). "None planned" is an answer.>''',
    '''<What would make the next major release: the new direction, or the body of capability that changes
    how the product is used, and the milestones it waits on. A major is a person's decision, never added
    up from the changes' impacts. "None planned" is an answer.>'''))
    EOF
    uv run --group dev python /tmp/c4.py; T=$(cat /tmp/t4); uv run --group dev pytest -q $=T 2>&1 | tail -4 | cut -c1-200
Exit: 0
Output:
    ...........                                                              [100%]
    11 passed in 2.73s

### Call 37

Command:
    sed -n 1750,1768p tests/test_land.py; sed -n 2020,2042p tests/test_land.py; cat > /tmp/s5.py <<'EOF'
    import re
    from pathlib import Path
    def sub(path, *pairs):
        p = Path(path); t = p.read_text(encoding="utf-8")
        for a, b in pairs:
            assert t.count(a) == 1, (path, t.count(a), a)
            t = t.replace(a, b)
        p.write_text(t, encoding="utf-8", newline="\n")
    p = Path("tests/test_land.py"); t = p.read_text(encoding="utf-8")
    t = re.sub(r"\bmajor\b", "breaking", t); p.write_text(t, encoding="utf-8", newline="\n")
    p = Path("tests/test_train.py"); t = p.read_text(encoding="utf-8")
    for a, b in (('"001=major"', '"001=breaking"'), ('== "major"', '== "breaking"'), ("one of major, minor", "one of breaking, minor")):
        assert a in t; t = t.replace(a, b)
    t = t.replace('''        (["001=huge"], "isn't''', '''        (["001=major"], "isn't one of breaking, minor, patch, none"),
            (["001=huge"], "isn't''')
    p.write_text(t, encoding="utf-8", newline="\n")
    sub("tests/test_autopilot.py", ('lambda folder: "major")', 'lambda folder: "breaking")'),
     ('signals.index("impact: major")', 'signals.index("impact: breaking")'),
     ('''def test_change_risk_weighs_pushed_and_stacked() -> None:''', '''@pytest.mark.parametrize("said", ["impact: breaking", "impact: major"])
    def test_change_risk_weighs_pushed_and_stacked(said) -> None:'''),
     ('''    major, times `pushed` when pushed and `stacked` when stacked; a change not landed adds none."""''',
      '''    breaking one, `major` in a state saved before 546 (R3, R15), times `pushed` when pushed and
        `stacked` when stacked; a change not landed adds none."""'''),
     ('"signals": [["impact", "impact: major"]],', '"signals": [["impact", said]],'),
     ("impact not major", "impact not breaking"))
    sub("tests/test_train_lifecycle.py", ('_by_live("major", None)', '_by_live("breaking", None)'))
    sub("tests/test_land.py", ('''@needs_uv
    def test_a_changed_impact_never_clears_a_batch(''', '''@needs_uv
    def test_an_impact_major_left_in_flight_lands_as_breaking(tmp_path, capsys) -> None:
        """546 R3: an approver's `- IMPACT: major`, and a person's `major` on a train begun before
        `breaking`, each read as it: the signal, the commit's `intent.md` and its trailer."""
        root = _repo(tmp_path)
        tree = _ready(root, "approved", "approved's one", impact="major")
        code, batch = _run(capsys, factory.landing.cmd_land_check, root, [])
        entry = batch["batch"][0]
        assert entry["impact"] == "breaking" and "impact: breaking" in entry["signals"], entry
        assert batch["clear"] is False
        code, out = _run(capsys, factory.landing.cmd_land, tree, "001", "person")
        assert (code, out["state"]) == (0, "committed"), out
        assert _landed_impact(tree) == "breaking"
        tree = _ready(root, "given", "given's one", impact="patch")
        code, out = _run(capsys, factory.train.cmd_train, root, begin=[tree.name], by="person",
                         impacts=["002=minor"])  # fmt: skip
        assert code == 0, out
        train = factory.read_train(root)
        train["changes"][tree.name]["impact"] = "major"
        factory.train.write_train(root, train)
        code, out = _run(capsys, factory.landing.cmd_land, tree, "002", "person")
        assert (code, out["state"]) == (0, "committed"), out
        assert _landed_impact(tree) == "breaking"
        body = _git(tree, "log", "-1", "--format=%B")
        assert body.splitlines()[-1] == "Sdlc-Landed: by=person impact=breaking proposed=patch", body


    @needs_uv
    def test_a_changed_impact_never_clears_a_batch('''))
    EOF
    uv run --group dev python /tmp/s5.py; git diff --stat; echo 'tests/test_land.py -k "impact or land_shown or retried or major or breaking"' ; uv run --group dev pytest -q tests/test_land.py tests/test_train.py tests/test_autopilot.py tests/test_train_lifecycle.py -k "impact or land_shown or breaking or change_risk or every_signal" 2>&1 | grep -E "^(E   |FAILED|ERROR|[0-9]+ )" | cut -c1-170
Exit: 0
Output:
    E       assert False
    E        +  where False = all(<generator object test_the_land_skill_passes_a_changed_impact_by_value.<locals>.<genexpr> at 0x10a63f140>)
    E       AssertionError: every kind reached
    E       assert {'assumed', '...s', 'ci', ...} == {'assumed', '...s', 'ci', ...}
    E
    E         Extra items in the right set:
    E         'impact'
    E         Use -v to get more diff
    E       AssertionError: assert {'008-a': 5.0... '011-d': 3.0} == {'008-a': 5, ... '011-d': 9.0}
    E
    E         Omitting 3 identical items, use -vv to show
    E         Differing items:
    E         {'011-d': 3.0} != {'011-d': 9.0}
    E         Use -v to get more diff
    FAILED tests/test_land.py::test_an_impact_major_left_in_flight_lands_as_breaking
    FAILED tests/test_land.py::test_a_changed_impact_never_clears_a_batch - Asser...
    FAILED tests/test_land.py::test_the_land_skill_passes_a_changed_impact_by_value
    FAILED tests/test_autopilot.py::test_every_signal_has_a_kind - AssertionError...
    FAILED tests/test_autopilot.py::test_change_risk_weighs_pushed_and_stacked[impact: breaking]
    5 failed, 15 passed, 882 deselected in 12.31s

### Call 38

Command:
    cat > /tmp/c5.py <<'EOF'
    from pathlib import Path
    def sub(path, *pairs):
        p = Path(path); t = p.read_text(encoding="utf-8")
        for a, b in pairs:
            assert t.count(a) == 1, (path, t.count(a), a)
            t = t.replace(a, b)
        p.write_text(t, encoding="utf-8", newline="\n")
    F = "plugins/factory/"
    sub(F + "scripts/landing.py", (
    '''    """The release impact the approver proposed in `decision.md`'s `- IMPACT:` line."""''',
    '''    """The release impact the approver proposed in `decision.md`'s `- IMPACT:` line, `breaking`
        for the `major` one from before 546 says."""'''),
    ('''            return m.group(1)
        return None


    def conflicts_resolved''', '''            return factory.run_records.impact_now(m.group(1))
        return None


    def conflicts_resolved'''),
    ('''    elif impact == "major":
            add("impact", "impact: major")''', '''    elif impact == "breaking":
            add("impact", "impact: breaking")'''),
    ('''train under way (`train --begin --impact`, 275 R3); None when they gave none."""
        named = factory.train.train_names(root, folder)
        return named[1].get("impact") if named else None''',
    '''train under way (`train --begin --impact`, 275 R3), read as `read_impact()` reads the
        approver's; None when they gave none."""
        named = factory.train.train_names(root, folder)
        given = named[1].get("impact") if named else None
        return given and factory.run_records.impact_now(given)'''))
    sub(F + "scripts/autopilot.py", ("weighs 3 only for a major impact.", "weighs 3 only for a breaking impact."))
    sub("scripts/run_records.py", (
    "(`impact` at its weight only for a major impact), times", "(`impact` at its weight only for a breaking impact), times"),
    ('''            if kind == "impact" and "impact: major" not in texts:
    ''', '''            said = {impact_now(t.removeprefix("impact: ")) for t in texts}
                if kind == "impact" and "breaking" not in said:
    '''))
    sub(F + "agents/approver.md", ("`- IMPACT: <major|minor|patch|none> — <why>`", "`- IMPACT: <breaking|minor|patch|none> — <why>`"),
     ('''  differently (`major`), can newly do (`minor`), merely gets better (`patch`), or `none` when
    ''','''  differently (`breaking`), can newly do (`minor`), merely gets better (`patch`), or `none` when
    '''), ('''  `major`, keeps its approval the person's.''', '''  `breaking`, keeps its approval the person's.'''))
    sub(F + "skills/land/SKILL.md", ("`impact: major` or none proposed", "`impact: breaking` or none proposed"),
     ("its impact (`major`, `minor`,", "its impact (`breaking`, `minor`,"),
     ("the one of `major`, `minor`, `patch`", "the one of `breaking`, `minor`, `patch`"))
    sub(F + "README.md", ("one of `major`, `minor`, `patch`", "one of `breaking`, `minor`, `patch`"),
     ("approver's `impact: major` is", "approver's `impact: breaking` is"),
     ("irreversible path, `impact: major`, an", "irreversible path, `impact: breaking`, an"),
     ("# a major impact; any other", "# a breaking impact; any other"))
    EOF
    uv run --group dev python /tmp/c5.py; sed -n 3658,3676p scripts/run_records.py; uv run --group dev pytest -q tests/test_land.py tests/test_train.py tests/test_autopilot.py tests/test_train_lifecycle.py -k "impact or land_shown or breaking or change_risk or every_signal" 2>&1 | tail -4 | cut -c1-170; sed -n 268,290p plugins/factory/README.md | awk '{print length": "$0}' | sort -rn | head -3;  sed -n 156,163p plugins/factory/agents/approver.md; sed -n 143,147p plugins/factory/skills/land/SKILL.md;  sed -n 212,216p plugins/factory/skills/land/SKILL.md; sed -n 236,239p plugins/factory/skills/land/SKILL.md
Exit: 0
Output:
      `- IMPACT: <breaking|minor|patch|none> — <why>`: what someone holding the previous release has to do
      differently (`breaking`), can newly do (`minor`), merely gets better (`patch`), or `none` when
      nothing anyone receives changed. `/sdlc-factory:land` sets it on the change; a missing line, or
      `breaking`, keeps its approval the person's.
    - **Each undone item's disposition**, one line per unticked `- [ ]` item in `notes.md`, its text
      exactly as written there: `- UNDONE: <item text> → seed: <title>` to carry it forward as a new
    **With `clear` true, the WAIT approves itself.** Say so, `the batch is clear: landing without
    asking`, and go to Step 3 with `--by auto`. A signal is anything the plugin's rules don't let it
    decide alone: a sensitive or irreversible path, `impact: breaking` or none proposed, an ESCALATE, a
    decision still open or assumed, an issue someone filed (`closes:`), a branch at least `[land]
    behind` commits behind the base branch (`behind`, with the paths both changed: the yes brings it
    impact for a change than its approver's; it never asks for code, which goes back to
    `/sdlc-factory:build <NNN>`'s patch round. Take each change and its impact (`breaking`, `minor`,
    `patch` or `none`) from what they typed, asking as plain text when either is unclear: no second
    approval, and nothing is written until Step 3. Then Step 3, with `--by person`.

    **An impact the person gave** (`yes, with a change`), for each change they named: pass
    `--impact <NNN>=<part>` to `--begin`, `<part>` the one of `breaking`, `minor`, `patch` or `none` you
    took from their answer, never their words. `--begin` checks each against the batch and the four,
    and refuses any other `--by` than `person`; one equal to the approver's changes nothing.

### Call 39

Command:
    sed -n 600,616p tests/test_bugs.py; grep -n "REQ_SHAPE_RE = \|REQ_LABEL = " -B4 -A3 plugins/factory/scripts/factory.py; cat > /tmp/s6.py <<'EOF'
    from pathlib import Path
    def sub(path, *pairs):
        p = Path(path); t = p.read_text(encoding="utf-8")
        for a, b in pairs:
            assert t.count(a) == 1, (path, t.count(a), a)
            t = t.replace(a, b)
        p.write_text(t, encoding="utf-8", newline="\n")
    sub("tests/test_metrics.py", (
    '''def _decision(rel: str, said: str, escalate: bool = True) -> dict:''',
    '''@pytest.mark.parametrize("wrapped", ["R1. holds", "R1) holds", "R1: holds"])
    def test_a_wrapped_line_opening_with_an_id_is_its_items_own_text(wrapped: str) -> None:
        """546 R18: in a plain-numbered spec, once the first `<n>.` item has come, an indented line
        that opens with an id and no list marker is the item's text, never an item."""
        spec = f"## Requirements\\n\\n1. One.\\n2. Two, where\\n   {wrapped}.\\n3. Three.\\n"
        assert metrics.requirements(spec) == {
            "R1": "1. One.", "R2": f"2. Two, where {wrapped}.", "R3": "3. Three.",
        }  # fmt: skip


    def _decision(rel: str, said: str, escalate: bool = True) -> dict:'''))
    sub("tests/test_bugs.py", (
    '''def test_close_retires_each_bug_the_change_fixes_and_nothing_else(''',
    '''@pytest.mark.parametrize("stage, counted", [("shipped", 1), ("dropped", 2)])
    def test_the_bug_count_leaves_out_what_a_shipped_change_fixes(
        tmp_path: Path, capsys, monkeypatch, stage, counted
    ) -> None:
        """546 R19: a bug a shipped, unclosed change fixes is being built, as *Next up* counts it; one
        only a dropped change names is open again."""
        root = _repo(tmp_path, _bug("2026-10-01-1", "Fixed"), _bug("2026-10-02-1", "Open"))
        intent = _fixing(root, "2026-10-01-1") / "intent.md"
        text = intent.read_text(encoding="utf-8")
        assert "stage: build" in text
        intent.write_text(text.replace("stage: build", f"stage: {stage}"), encoding="utf-8")
        monkeypatch.chdir(root)
        monkeypatch.setattr("sys.argv", ["sdlc.py", "status"])
        sdlc.main()
        assert f"■ Bugs: {counted} open (high {counted})" in capsys.readouterr().out


    def test_close_retires_each_bug_the_change_fixes_and_nothing_else('''))
    EOF
    uv run --group dev python /tmp/s6.py; T="tests/test_metrics.py::test_a_wrapped_line_opening_with_an_id_is_its_items_own_text tests/test_bugs.py::test_the_bug_count_leaves_out_what_a_shipped_change_fixes tests/test_metrics.py::test_requirements_are_read_from_their_section_alone tests/test_factory_loop.py::test_a_plain_list_reads_as_requirements"; echo $T > /tmp/t6; uv run --group dev pytest -q $=T 2>&1 | grep -E "^(E   |FAILED|ERROR|[0-9]+ )" | cut -c1-170
Exit: 0
Output:
    E         {'R1': 'R1) holds.'} != {'R1': '1. One.'}
    E         Right contains 2 more items:
    E         {'R2': '2. Two, where R1) holds.', 'R3': '3. Three.'}
    E         Use -v to get more diff
    E       AssertionError: assert {'R1': 'R1: holds.'} == {'R1': '1. On...: '3. Three.'}
    E
    E         Differing items:
    E         {'R1': 'R1: holds.'} != {'R1': '1. One.'}
    E         Right contains 2 more items:
    E         {'R2': '2. Two, where R1: holds.', 'R3': '3. Three.'}
    E         Use -v to get more diff
    E       AssertionError: assert '■ Bugs: 1 open (high 1)' in '<tmp>/pytest-of-<user>/pytest-5178/test_the_bug_count_l
    E        +  where '<tmp>/pytest-of-<user>/pytest-5178/test_the_bug_count_leaves_ou...    (no theme)  1 (1 bug), olde
    E        +    where CaptureResult(out='<tmp>/pytest-of-<user>/pytest-5178/test_the_b...heme)  1 (1 bug), oldest 83d\
    E        +      where readouterr = <_pytest.capture.CaptureFixture object at 0x109768440>.readouterr
    FAILED tests/test_metrics.py::test_a_wrapped_line_opening_with_an_id_is_its_items_own_text[R1. holds]
    FAILED tests/test_metrics.py::test_a_wrapped_line_opening_with_an_id_is_its_items_own_text[R1) holds]
    FAILED tests/test_metrics.py::test_a_wrapped_line_opening_with_an_id_is_its_items_own_text[R1: holds]
    FAILED tests/test_bugs.py::test_the_bug_count_leaves_out_what_a_shipped_change_fixes[shipped-1]
    4 failed, 3 passed in 1.34s

### Call 40

Command:
    cat > /tmp/c6.py <<'EOF'
    from pathlib import Path
    def sub(path, *pairs):
        p = Path(path); t = p.read_text(encoding="utf-8")
        for a, b in pairs:
            assert t.count(a) == 1, (path, t.count(a), a)
            t = t.replace(a, b)
        p.write_text(t, encoding="utf-8", newline="\n")
    sub("scripts/metrics.py", (
    '''REQ_PLAIN_RE = re.compile(r"^(\\d+)\\.\\s")
    ''', '''REQ_PLAIN_RE = re.compile(r"^(\\d+)\\.\\s")
    # An indented id with no list marker, which in a plain list is an item's own wrapped text.
    REQ_WRAPPED_RE = re.compile(r"^\\s+(?:\\*\\*)?R\\d+[.:)]")
    '''),
    ('''    continue it, whitespace collapsed. `R<n>` items when there are any, else each top-level
        `<n>.` item as `R<n>`; `{}` with no section."""''',
    '''    continue it, whitespace collapsed. `R<n>` items when there are any, else each top-level
        `<n>.` item as `R<n>`; `{}` with no section. After the first `<n>.` item, an indented id with
        no list marker is no `R<n>` item, the factory's `_plain_section()` rule (546 R18)."""'''),
    ('''    return items(REQ_ITEM_RE) or items(REQ_PLAIN_RE)
    ''', '''    first = next((i for i, x in enumerate(section) if REQ_PLAIN_RE.match(x)), len(section))
        named = any(
            REQ_ITEM_RE.match(x) and not (i > first and REQ_WRAPPED_RE.match(x))
            for i, x in enumerate(section)
        )
        return items(REQ_ITEM_RE if named else REQ_PLAIN_RE)
    '''),
    ('''approver's, read back as fields of `landed`. A landing without them shipped the approver's.
    ''', '''approver's, read back as fields of `landed`. A landing without them shipped the approver's. A
    part is `breaking`, `minor`, `patch` or `none`; a `major` is a line from before `breaking` (546),
    returned here as written, which `sdlc.py`'s `closed_changes()` reads as it.
    '''))
    sub("scripts/sdlc.py", ('''    fixing = {f for r in a["open"] for f in r.get("fixes") or []}
    ''', '''    # As Next up holds its seed: a fix that has shipped is being built until close retires it.
        fixing = {f for r in a["holding"] for f in r.get("fixes") or []}
    '''))
    EOF
    uv run --group dev python /tmp/c6.py; T=$(cat /tmp/t6); uv run --group dev pytest -q $=T 2>&1 | tail -3 | cut -c1-170; grep -n "sdlc-shims\|release.deprecations" guide/process.md docs/REFERENCE.md | head; grep -n "^## Lifecycle\|Next major" -r docs guide skills .sdlc/SDLC.md | head
Exit: 0
Output:
    .......                                                                  [100%]
    7 passed in 0.71s
    guide/process.md:298:  which names the version that removes it, in `release.deprecations` when the repo keeps one,
    docs/REFERENCE.md:2026:**Shims: `release.deprecations`.** A shim is code kept working for something older: an old key
    docs/PROCESS.md:113:## Lifecycles

### Call 41

Command:
    sed -n 290,303p guide/process.md; sed -n 2020,2045p docs/REFERENCE.md; sed -n 1960,1990p docs/REFERENCE.md; grep -n "test.*skill.*lines\|MAX_LINES\|line budget\|word" tests/test_skills.py | head; cat > /tmp/c7.py <<'EOF'
    from pathlib import Path
    def sub(path, *pairs):
        p = Path(path); t = p.read_text(encoding="utf-8")
        for a, b in pairs:
            assert t.count(a) == 1, (path, t.count(a), a)
            t = t.replace(a, b)
        p.write_text(t, encoding="utf-8", newline="\n")
    ROW = "| `major` | has to change what they do: something renamed, removed or moved |"
    NEW = ROW.replace("major", "breaking")
    sub("guide/process.md", (ROW, NEW),
    ("settled by /sdlc:ship: major | minor | patch | none", "settled by /sdlc:ship: breaking | minor | patch | none"),
    ("5 changes of minor impact or more, a major one, or", "5 changes of minor impact or more, a breaking one, or"),
    ('''without one. A release takes the highest impact among the changes since the last one, `none`
    counting for nothing, and below 1.0, `major` is released as `minor`, since 1.0.0 is its own
    decision, made on purpose with `/sdlc:release 1.0.0`.
    ''', '''without one.

    **The version they add up to.** A release takes the highest impact among the changes since the last
    one, `none` counting for nothing and `breaking` as `minor`: a breaking change raises the minor
    version, and its line leads the notes under **Breaking changes**, so no one holding the last release
    misses it. The major version is never added up from changes. It is a person's decision, made with
    `/sdlc:release X.0.0`, for a release that changes what the product is to its users: a new direction,
    or a body of capability that changes how they use it, as the direction doc's *Next major release*
    plans it. 1.0.0 is one such decision. An `impact: major` in history, from before `breaking`, is read
    as `breaking` for good. A breaking change that can keep the old form working goes through
    `release.deprecations` first, so its removal lands in a release a person chose.
    '''))
    sub("docs/REFERENCE.md", (ROW, NEW),
    ('''**When one is due.** `sdlc.py status` shows **Release due** once the unreleased batch holds a
    `major` change,''', '''The highest impact in the batch decides the version, `none` counting for nothing and `breaking` as
    `minor`; a major version, 1.0.0 included, is only ever the one a person names (`/sdlc:release
    X.0.0`, `--version`). An `impact: major` in history, from before `breaking`, is read as `breaking`
    for good.

    **When one is due.** `sdlc.py status` shows **Release due** once the unreleased batch holds a
    `breaking` change,'''),
    ('''version they add up to (the highest impact; below 1.0 a `major` is released as `minor`), and
    after one approval''', '''version they add up to, beside what the direction doc plans for the next major one (`release
    --check`'s `next_major`: the doc's path and its *Next major release* as written, or `null` with
    none), with each `breaking` change first in the notes, under **Breaking changes**. After one
    approval it'''),
    ("for `impact: major|minor`;", "for `impact: breaking|minor`;"),
    ("`capability`, the `major` and `minor`\n", "`capability`, the `breaking` and `minor`\n"))
    sub("README.md", (
    '''- **Releases.** Each change records at ship whether it is a `major`, `minor`, `patch` or no change
      for your users. `/sdlc:release` proposes the version the closed changes add up to, bumps your
      version files, commits and tags it, and in a GitHub repo pushes it; `/sdlc:publish` runs your
      publish command, and pushes whatever release didn't.
    ''', '''- **Releases.** Each change records at ship whether it is a `breaking`, `minor`, `patch` or no
      change for your users. `/sdlc:release` proposes the version the closed changes add up to (a major
      version is only ever one you name), bumps your version files, commits and tags it, and in a GitHub
      repo pushes it; `/sdlc:publish` runs your publish command, and pushes whatever release didn't.
    '''))
    sub("skills/ship/SKILL.md", ("(`major`, `minor`, `patch` or `none`) with", "(`breaking`, `minor`, `patch` or `none`) with"),
    ("Never infer it from the tier.\n", "Never infer it from the tier.\n"))
    sub("skills/status/SKILL.md", ("names why (a major change,", "names why (a breaking change,"))
    sub("skills/retro/SKILL.md", ('''Then say what the next **major** release would contain (the
       process doc's `impact:` table: users have to change what they do), or that none is planned.
    ''', '''Then say what would make the next **major** release: the
       new direction, or the body of capability that changes how the product is used (the process doc,
       Releases), and the milestones it waits on, or that none is planned. A person decides one; the
       changes' impacts never add up to it.
    '''))
    sub("skills/release/SKILL.md", (
    '''in history, takes the highest as the bump, and makes''', '''in history, takes the highest as the bump (a `breaking` one counts as `minor`), and makes'''),
    ('''a version (with units, only beside `--unit`), say a deliberate 1.0.0: below 1.0 a
    `major` is released as `minor` on purpose, and only a person decides 1.0.0. The script refuses a
    version that isn't greater than the current one.
    ''', '''a version (with units, only beside `--unit`): a major version, 1.0.0 included, is only ever one
    they name, never added up from the changes. The script refuses a version that isn't greater than the
    current one.
    '''),
    ('''Show the human: the current version and the next, the bump''', '''Show the human: the current version and the next, with `next_major` beside them when it is set (what
    the direction doc, at its `path`, plans for the next major release, its `text` as written: a fact
    for them to weigh, never advice of yours), the bump'''))
    EOF
    uv run --group dev python /tmp/c7.py; sed -n 1935,1955p docs/REFERENCE.md; sed -n 333,341p skills/ship/SKILL.md; git grep -n -w -i major -- README.md docs guide skills plugins scripts templates | cut -c1-170
Exit: 0
Output:
    scripts/sdlc.py:9427:    major, minor, patch = _semver(version)
    scripts/sdlc.py:9429:        return part, f"{major}.{minor + 1}.0"
    scripts/sdlc.py:9430:    return part, f"{major}.{minor}.{patch + 1}"
    scripts/sdlc.py:10081:    """The direction doc's *Next major release*, `{path, text}` as written, which release's person
    scripts/sdlc.py:10085:        text = _section(_direction_text(home, cfg), "Next major release")
    scripts/sdlc.py:11735:    one (or since the start, with none yet), or any release in that range that raised the major
    scripts/sdlc.py:11742:    def major(tag: str, unit: str | None) -> int | None:
    scripts/sdlc.py:11743:        # A tag template without {version} names no version: no major rule, only the count.
    scripts/sdlc.py:11756:        # major release.
    scripts/sdlc.py:11759:        before = major(own[i - 1], t["unit"]) if i > 0 else None
    scripts/sdlc.py:11760:        now = major(t["tag"], t["unit"])
    scripts/sdlc.py:11762:            why.append(f"major release {t['tag']}")
    scripts/sdlc.py:13608:    "direction.md": {"headings": ("Next major release",)},
    skills/release/SKILL.md:81:a version (with units, only beside `--unit`): a major version, 1.0.0 included, is only ever one
    skills/release/SKILL.md:86:the direction doc, at its `path`, plans for the next major release, its `text` as written: a fact
    skills/retro/SKILL.md:3:description: Run a retrospective, the outermost loop — look across every change and release since the last one, from counts the script gathers, an
    skills/retro/SKILL.md:420:   and the idea stays where it is. Then say what would make the next **major** release: the
    templates/direction.md:68:## Next major release
    templates/direction.md:70:<What would make the next major release: the new direction, or the body of capability that changes
    templates/direction.md:71:how the product is used, and the milestones it waits on. A major is a person's decision, never added

### Call 42

Command:
    cat > /tmp/c8.py <<'EOF'
    from pathlib import Path
    def sub(path, *pairs):
        p = Path(path); t = p.read_text(encoding="utf-8")
        for a, b in pairs:
            assert t.count(a) == 1, (path, t.count(a), a)
            t = t.replace(a, b)
        p.write_text(t, encoding="utf-8", newline="\n")
    sub("docs/REFERENCE.md", (
    '''The highest impact in the batch decides the version, `none` counting for nothing and `breaking` as
    `minor`; a major version, 1.0.0 included, is only ever the one a person names (`/sdlc:release
    X.0.0`, `--version`). An `impact: major` in history, from before `breaking`, is read as `breaking`
    for good.
    ''', '''The highest impact in the batch decides the version, `none` counting for nothing and `breaking` as
    `minor`. A major version, 1.0.0 included, is only ever the one a person names, with
    `/sdlc:release X.0.0` or `--version`. An `impact: major` in history, from before `breaking`, is read
    as `breaking` for good.
    '''),
    ('''version they add up to, beside what the direction doc plans for the next major one (`release
    --check`'s `next_major`: the doc's path and its *Next major release* as written, or `null` with
    none), with each `breaking` change first in the notes, under **Breaking changes**. After one
    approval it sets it in''', '''version they add up to, each `breaking` change first in its notes under **Breaking changes**, and
    shows beside it what the direction doc plans for the next major one: `next_major` in
    `release --check`'s output, the doc's `path` and the `text` of its *Next major release* as written,
    or `null` with nothing there. After one approval it sets the version in'''))
    Path(".sdlc/work/546-major-release-is-the-persons-decision/checks.md").write_text('''# Checks

    > The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
    > fail, so it stays out of the suite. `/sdlc:ship` reruns every one from the checkout root before
    > it commits. A factory landing runs the ones its build's `precheck` already passed only as
    > stacked in its train, and the rest through `factory.py accept` before the commit and again as
    > stacked. A check passes when its one `sh` block exits 0 within its time limit and leaves the
    > working tree as it found it. The limit is the repo's `[checks] timeout`, 300 seconds unless set;
    > a line of its own beside the block, `Timeout: 600`, sets that check's, from 1 to 1800. `sdlc.py`
    > reads each section's name, that line and that block, nothing else.

    ## The docs name breaking

    R16. The guide and REFERENCE.md hold the new table and rule, name `impact: major` only where they say
    history's is read as `breaking`, and the direction template says a person decides a major: only
    putting the old wording back could fail it.

    ```sh
    set -e
    flat() { tr -s '[:space:]' ' ' < "$1"; }
    for doc in guide/process.md docs/REFERENCE.md; do
      grep -qF '| `breaking` |' "$doc"
      if grep -qF '| `major` |' "$doc"; then exit 1; fi
      test "$(flat "$doc" | grep -oF 'impact: major' | wc -l)" -eq 1
      flat "$doc" | grep -qF 'An `impact: major` in history, from before `breaking`, is read as `breaking`'
      flat "$doc" | grep -qF '/sdlc:release X.0.0'
    done
    flat guide/process.md | grep -qF 'never added up from changes'
    flat docs/REFERENCE.md | grep -qF 'next_major'
    sed -n '/^## Next major release/,/^## Dropped/p' templates/direction.md | tr -s '[:space:]' ' ' |
      grep -qF "A major is a person's decision, never added up from the changes' impacts"
    ```

    ## No skill offers major

    R17. No skill, agent prompt, README or map gives `major` as an impact, and the release skill shows
    `next_major`: only writing the old value back into one could fail it.

    ```sh
    set -e
    files='skills plugins/factory/skills plugins/factory/agents plugins/factory/README.md README.md
    docs/FEATURES.md docs/PROCESS.md'
    if grep -rnE '`major`|impact: major|major ?\\||\\| ?major|major (change|impact)' $files; then exit 1; fi
    grep -qF 'next_major' skills/release/SKILL.md
    tr -s '[:space:]' ' ' < skills/release/SKILL.md | grep -qF 'a major version, 1.0.0 included, is only ever one they name'
    ```
    ''', encoding="utf-8", newline="\n")
    EOF
    uv run --group dev python /tmp/c8.py; grep -n "Files to change\|landed after\|landed late\|landed too late" docs/REFERENCE.md; uv run --quiet --script scripts/sdlc.py record; git status --short; uv run --quiet --script scripts/sdlc.py drift | head -40
Exit: 0
Output:
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/546-major-release-is-the-persons-decision/guide/review.md"
        },
        "product": {
          "path": ".sdlc/PRODUCT.md",
          "default": "PRODUCT.md",
          "classes": {
            "edited": [
              "#",
              "## Users",
              "## Problem",
              "## Outcomes",
              "## Bets",
              "## Horizon"
            ]
          }
        }
      }
    }

### Call 43

Command:
    uv run --quiet --script scripts/sdlc.py accept 546; grep -n '"timeout"\|cli_accept' scripts/sdlc.py | head -4; git diff .sdlc/setup.json | head -40
Exit: 0
Output:
         "archive.command",
         "archive.target",
    @@ -62,7 +62,7 @@
         "process": {
           "path": ".sdlc/SDLC.md",
           "layout": "answers",
    -      "guide": "sha256:617737440202663e"
    +      "guide": "sha256:ce4d71956a8da292"
         },
         "review": {
           "path": ".sdlc/REVIEW.md",
    @@ -85,7 +85,7 @@
       "templates": {
         "changelog.md": "sha256:48b581908d580275",
         "checks.md": "sha256:4462fa717054c6c2",
    -    "direction.md": "sha256:d20b7597c9e2f776",
    +    "direction.md": "sha256:f43c89be7895fdec",
         "findings.md": "sha256:3184b40a834fcc2f",
         "inbox.md": "sha256:77c328fccf86dfd3",
         "intent.md": "sha256:1bd32d8e78bddd67",

### Call 44

Command:
    cat > /tmp/prove.py <<'EOF'
    import hashlib, re, subprocess, sys
    from pathlib import Path
    S, R, M, C, T = "scripts/sdlc.py", "scripts/run_records.py", "scripts/metrics.py", "scripts/closing.py", "scripts/retro.py"
    L, F = "plugins/factory/scripts/landing.py", "plugins/factory/scripts/factory.py"
    rel, pr, rt = "tests/test_release.py::", "tests/test_release_pull_request.py::", "tests/test_retro.py::"
    CASES = [
     ("R1", F, 'IMPACTS = ("breaking",', 'IMPACTS = ("major",', "tests/test_train.py::test_factory_impacts_match_sdlcs"),
     ("R1b", "docs/FEATURES.md", "`impact: breaking`", "`impact: major`", "tests/test_feature_map.py::test_every_fixed_term_has_an_entry"),
     ("R2 record", S, 'rec["impact"] = run_records.impact_now(str(post.get("impact") or ""))\n    rec["created"]', 'rec["impact"] = str(post.get("impact") or "")\n    rec["created"]', rel+"test_an_impact_major_in_history_reads_as_breaking"),
     ("R2 landed", S, "k: run_records.impact_now(v) for", "k: v for", rel+"test_an_impact_major_in_history_reads_as_breaking"),
     ("R2 work", T, 'if impact in ("breaking", "minor")', 'if impact in ("major", "minor")', rt+"test_a_breaking_change_is_counted_as_itself"),
     ("R2 growth", T, 'c["impact"] in ("breaking", "minor")', 'c["impact"] in ("major", "minor")', rt+"test_a_breaking_change_is_counted_as_itself"),
     ("R3 approver", L, "return factory.run_records.impact_now(m.group(1))", "return m.group(1)", "tests/test_land.py::test_an_impact_major_left_in_flight_lands_as_breaking"),
     ("R3 train", L, "return given and factory.run_records.impact_now(given)", "return given", "tests/test_land.py::test_an_impact_major_left_in_flight_lands_as_breaking"),
     ("R3 autopilot", R, 'impact_now(t.removeprefix("impact: "))', 't.removeprefix("impact: ")', "tests/test_autopilot.py::test_change_risk_weighs_pushed_and_stacked"),
     ("R3 shipped", S, 'rec["impact"] = run_records.impact_now(str(post.get("impact") or ""))\n    if rec', 'rec["impact"] = str(post.get("impact") or "")\n    if rec', "tests/test_sdlc.py::test_a_shipped_changes_old_major_is_no_problem"),
     ("R4 refusal", S, "elif impact in run_records.IMPACT_WAS:", "elif False:", "tests/test_sdlc.py::test_ship_refuses_major_naming_breaking_and_a_shipped_one_stands"),
     ("R4 rerun", S, 'if _stage(path) == "shipped":\n        impact = run', 'if False:\n        impact = run', "tests/test_sdlc.py::test_ship_refuses_major_naming_breaking_and_a_shipped_one_stands"),
     ("R5", S, "[*IMPACTS, *run_records.IMPACT_WAS]", "[*IMPACTS]", "tests/test_archive.py::test_sync_takes_off_the_impact_major_label_it_once_set"),
     ("R6", S, '"minor" if i == "breaking" else i', '"patch" if i == "breaking" else i', rel+"test_the_highest_impact_decides_and_none_makes_a_major tests/test_release_units.py::test_a_breaking_change_bumps_a_unit_as_a_minor"),
     ("R7 upward", S, '_semver(version) <= _semver(entry["version"])', '_semver(version) < _semver(entry["version"])', rel+"test_a_major_version_is_the_one_the_person_names"),
     ("R7 major", S, "            new = version\n    elif", '            new = version if _semver(version)[0] == _semver(entry["version"])[0] else new\n    elif', rel+"test_a_major_version_is_the_one_the_person_names"),
     ("R8 alone", S, 'if c.get("impact") == "breaking"]', 'if c.get("impact") == "major"]', rel+"test_one_breaking_change_is_due_alone"),
     ("R8 count", S, 'c.get("impact") in ("breaking", "minor")', 'c.get("impact") in ("minor",)', rel+"test_a_release_is_due_at_five_minor_changes_and_not_before"),
     ("R9", S, 'why.append(f"major release {t[\'tag\']}")', 'pass', rt+"test_a_major_release_alone_is_due"),
     ("R9 new case", S, "    def major(tag: str, unit: str | None) -> int | None:\n", '    if any(c["impact"] == "breaking" for c in closed_changes(home, None, cfg["git"]["base"])):\n        return {"due": True, "why": ["breaking"], "releases": []}\n\n    def major(tag: str, unit: str | None) -> int | None:\n', rt+"test_a_breaking_change_in_a_minor_release_makes_no_retrospective_due"),
     ("R10", S, "    if not breaking:\n        return", "    if not breaking or not others:\n        others = breaking + others\n        return", rel+"test_the_notes_lead_with_the_breaking_changes"),
     ("R11", S, 'BREAKING_HEAD = "**Breaking changes**"', 'BREAKING_HEAD = "### Breaking changes"', rel+"test_the_breaking_heading_reaches_the_tag_the_commit_and_the_changelog"),
     ("R12", C, 'return sdlc.late_notes(unit["notes"], [c for c in r.late if unit["tag"] in c["tags"]])', 'return "\\n".join([unit["notes"], *(c["note"] for c in r.late if unit["tag"] in c["tags"])])', pr+"test_a_late_breaking_change_joins_the_breaking_ones"),
     ("R13 null", S, 'if not text or re.fullmatch(r"<[^<>]+>", text):', "if not text:", rel+"test_check_shows_the_next_major_release_the_direction_doc_plans"),
     ("R13 unreadable", S, 'except (OSError, ValueError):\n        return None\n    if not text', 'except OSError:\n        return None\n    if not text', rel+"test_check_shows_the_next_major_release_the_direction_doc_plans"),
     ("R13 shown", S, '"next_major": next_major(home, cfg),', '"next_major": None,', pr+"test_the_next_major_release_is_shown_and_no_part_of_the_yes tests/test_release_units.py::test_the_next_major_release_is_shown_once_for_the_repo"),
     ("R13 key", C, '"remote": r.remote, "push": push["on"]}', '"remote": r.remote, "push": push["on"], "m": sdlc.next_major(r.main, r.cfg)}', pr+"test_the_next_major_release_is_shown_and_no_part_of_the_yes"),
     ("R14", S, '    "direction.md": {"headings": ("Next major release",)},\n', "", "tests/test_setup_lifecycle.py::test_an_override_direction_without_next_major_release_is_breaking"),
     ("R15 signal", L, 'elif impact == "breaking":', 'elif impact == "huge":', "tests/test_land.py::test_a_changed_impact_never_clears_a_batch tests/test_autopilot.py::test_every_signal_has_a_kind"),
     ("R15 begin", "plugins/factory/scripts/train.py", "if part not in factory.IMPACTS:", 'if part not in (*factory.IMPACTS, "major"):', "tests/test_train.py::test_train_begin_refuses_an_impact_outside_the_batch_or_the_values"),
     ("R15 regex", F, "(breaking|major|", "(major|", "tests/test_land.py::test_a_changed_impact_never_clears_a_batch"),
     ("R18", M, "and not (i > first and REQ_WRAPPED_RE.match(x))", "", "tests/test_metrics.py::test_a_wrapped_line_opening_with_an_id_is_its_items_own_text"),
     ("R19", S, 'for r in a["holding"] for f in r.get("fixes")', 'for r in a["open"] for f in r.get("fixes")', "tests/test_bugs.py::test_the_bug_count_leaves_out_what_a_shipped_change_fixes"),
     ("R19 dropped", S, 'for r in a["holding"] for f in r.get("fixes")', 'for r in a["changes"] for f in r.get("fixes")', "tests/test_bugs.py::test_the_bug_count_leaves_out_what_a_shipped_change_fixes"),
    ]
    only = sys.argv[1:]
    for req, path, old, new, tests in CASES:
        if only and req not in only: continue
        p = Path(path); raw = p.read_bytes(); text = raw.decode()
        n = text.count(old)
        if n != 1: print(f"{req}: BAD PATTERN x{n}"); continue
        try:
            p.write_bytes(text.replace(old, new).encode())
            out = subprocess.run(["uv","run","--group","dev","pytest","-q",*tests.split()], capture_output=True, text=True).stdout
        finally:
            p.write_bytes(raw)
        assert hashlib.sha256(p.read_bytes()).digest() == hashlib.sha256(raw).digest()
        err = next((l for l in out.splitlines() if l.startswith("E  ")), "")
        print(f"{req}: {out.strip().splitlines()[-1]} | {err[:110]}", flush=True)
    EOF
    git diff | shasum > /tmp/before.sum; uv run --group dev python /tmp/prove.py; git diff | shasum | diff - /tmp/before.sum && echo restored
Exit: 0
Output:
    R7 major: 3 failed, 3 passed in 1.13s | E           AssertionError: assert '0.4.3' == '1.0.0'
    R8 alone: 1 failed in 0.19s | E       assert (False)
    R8 count: 1 failed in 0.20s | E       AssertionError: assert (True and '5 changes of minor impact or higher' in ['breaking change 003'])
    R9: 1 failed in 0.44s | E       AssertionError: assert [] == ['major release v2.0.0']
    R9 new case: 1 failed in 0.48s | E       AssertionError: assert {'due': True,...releases': []} == {'due': False...': ['v1.5.0']}
    R10: 1 failed, 2 passed in 0.19s | E       AssertionError: assert '- 001 Change 1 (breaking)' == '**Breaking c... 1 (breaking)'
    R11: 1 failed in 0.45s | E           AssertionError: v2.2.0
    R12: 2 failed in 5.14s | E       AssertionError: ['**Breaking changes**', '', '- 002 First (breaking) #2', '', '**Other changes**', '',
    R13 null: 1 failed, 6 passed in 1.41s | E       assert {'path': '.sdlc/DIRECTION.md', 'text': '<What would make the next major release: the new direct
    R13 unreadable: 1 failed, 6 passed in 1.70s | E   UnicodeDecodeError: 'utf-8' codec can't decode byte 0xff in position 0: invalid start byte
    R13 shown: 2 failed in 1.40s | E       AssertionError: assert None == {'path': '.sdlc/DIRECTION.md', 'text': 'Shared drafts.'}
    R13 key: 1 failed in 1.37s | E       AssertionError: assert ('1977ca8546682b2f', '0.5.0') == ('52435d2eeb1182bf', '0.5.0')
    R14: 1 failed in 0.30s | E       ValueError: not enough values to unpack (expected 1, got 0)
    R15 signal: 2 failed in 1.13s | E       AssertionError: {'change': '001-breaking', 'worktree': '/private/var/folders/9f/0hvxdcbs0n5_5hyssgwf2p
    R15 begin: 1 failed, 4 passed in 3.16s | E       AssertionError: {'state': 'begun', 'order': ['001-aa', '002-bb'], 'by': 'person', 'base': 'main', ...}
    R15 regex: 1 failed in 0.97s | E       AssertionError: {'change': '001-breaking', 'worktree': '/private/var/folders/9f/0hvxdcbs0n5_5hyssgwf2p
    R18: 3 failed in 0.20s | E       AssertionError: assert {'R1': 'R1. holds.'} == {'R1': '1. On...: '3. Three.'}
    R19: 1 failed, 1 passed in 0.56s | E       AssertionError: assert '■ Bugs: 1 open (high 1)' in '/private/var/folders/9f/0hvxdcbs0n5_5hyssgwf2pjm0
    R19 dropped: 1 failed, 1 passed in 0.50s | E       AssertionError: assert '■ Bugs: 2 open (high 2)' in '/private/var/folders/9f/0hvxdcbs0n5_5hyssgwf2pjm0
    restored

### Call 45

Command:
    uv run --group dev ruff check . ; uv run --group dev ruff format --check . | tail -5; grep -n "Files to change\|reads from\|{{notes}}" docs/REFERENCE.md | head; grep -rn "impact" evals --include=*.md --include=*.yaml --include=*.yml --include=*.json --include=*.toml --include=*.sh | head; grep -n "asked again\|landed too late\|landed after" docs/REFERENCE.md skills/release/*.md; grep -n "impact" .sdlc/SDLC.md .sdlc/REVIEW.md docs/CONTRIBUTING.md AGENTS.md docs/PROCESS.md | cut -c1-200
Exit: 0
Output:
    All checks passed!
    9171 +         },
    9172 |         # The issue fields the project doc turns on, as the intent sets them; a tracker mirrors
         |

    1 file would be reformatted, 459 files already formatted
    246:  The code it runs, and everything that code imports or reads from the repo, is the base
    773:placeholders are `{{version}}`, `{{date}}` and `{{notes}}`, filled as plain text, so a brace in a
    774:note is kept as written. An override must keep `{{version}}` and `{{notes}}`. Like `issue.md`, its
    1414:them; a Tier 2's card adds how many of the files `plan.md`'s `## Files to change` names its branch
    (eval):1: no matches found: --include=*.md
    skills/release/pull-request.md:49:human named another version or unit, the pull request was closed, or a change landed too late for
    docs/CONTRIBUTING.md:511:`change` is a dict: the change's record (`id`, `slug`, `name`, `title`, `tier`, `stage`, `impact`,
    docs/CONTRIBUTING.md:515:tier, stage and impact) and `fields` (the project doc's fields that are on, with the intent's
    docs/PROCESS.md:72:  landed["changes landed since the last tag, each with its impact"] --> release
    docs/PROCESS.md:73:  release["/sdlc:release<br/>calls: config, unreleased, release<br/>proposes the version from the highest impact"]

### Call 46

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 546
Exit: 1
Output:
    All checks passed!
    unformatted: File would be reformatted
        --> scripts/sdlc.py:9167:24
         |
    9166 |         # more, so the next sync takes that label off.
         -         "vocabulary": {"tier": list(TIER_ARTIFACTS), "stage": STAGES,
         -                        "impact": [*IMPACTS, *run_records.IMPACT_WAS]},
    9167 +         "vocabulary": {
    9168 +             "tier": list(TIER_ARTIFACTS),
    9169 +             "stage": STAGES,
    9170 +             "impact": [*IMPACTS, *run_records.IMPACT_WAS],
    9171 +         },
    9172 |         # The issue fields the project doc turns on, as the intent sets them; a tracker mirrors
         |

    1 file would be reformatted, 459 files already formatted

### Call 47

Command:
    uv run --group dev ruff format scripts/sdlc.py; sed -n 748,800p docs/REFERENCE.md; sed -n 511,518p docs/CONTRIBUTING.md; grep -rln "impact" evals | head
Exit: 0
Output:
       `claude plugin update sdlc-factory@sdlc --scope <scope>` for each of the factory's;
    3. restart Claude Code: every running session keeps the copy it started with;
    4. `/sdlc:setup`, which refreshes what the release changed under your docs;
    5. setup commits what it wrote behind the same yes, through `sdlc.py setup-commit`, as
       `Refresh the sdlc setup for <plugin version>`, on the base branch and never pushed. A refused
       commit (the main checkout off the base branch, a path already staged) prints the line instead,
       `git add <uncommitted> && git commit -m "Refresh the sdlc setup for <plugin version>"`, from
    `change` is a dict: the change's record (`id`, `slug`, `name`, `title`, `tier`, `stage`, `impact`,
    `depends_on`, `updated`), its `branch` and `sha`, the `issue_title` its issue carries (the heading
    without its id, or None when unread), the rendered `marker`, `body` and `comments`, an
    `error` when it couldn't be rendered, `vocabulary` (every
    tier, stage and impact) and `fields` (the project doc's fields that are on, with the intent's
    values: mirror these exactly, and never touch one that isn't there). A tracker never imports
    `sdlc.py` and never reads `.sdlc/`, the change folder included; it has the standard library and the script's
    PEP 723 dependencies, nothing more. Core never calls `gh`: every call lives in the tracker. Drive
    evals/fixtures/built/change/.sdlc/work/001-reopen-drafts/intent.md
    evals/fixtures/built-tier2/change/.sdlc/work/002-rename-drafts/intent.md
    evals/fixtures/shipped/change/.sdlc/work/001-reopen-drafts/intent.md
    evals/fixtures/tier2-plan/change/.sdlc/work/002-draft-titles/intent.md
    [This command modified 1 file you've previously read: scripts/sdlc.py. Call Read before editing.]

### Call 48

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 546 2>&1 | tail -60
Exit: 0
Output:
    =================================== FAILURES ===================================
    _____________________ test_release_skill_lines_stay_short ______________________
    [gw5] darwin -- Python 3.14.11 <path-to-clone>/.claude/worktrees/546-major-release-is-the-persons-decision/.venv/bin/python

        def test_release_skill_lines_stay_short() -> None:
            """Nit 2026-10-24-9: past the frontmatter, release's lines fit 100 characters, but the
            question it asks literally."""
            text = (ROOT / "skills" / "release" / "SKILL.md").read_text(encoding="utf-8")
            body = text.split("\n---\n", 1)[1]
            long = [line for line in body.splitlines() if len(line) > 100 and not line.startswith("> `")]
    >       assert long == []
    E       AssertionError: assert ['in history,...ne tag. When'] == []
    E
    E         Left contains one more item: 'in history, takes the highest as the bump (a `breaking` one counts as `minor`), and makes one local commit and one tag. When'
    E         Use -v to get more diff

    tests/test_skills.py:906: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_release_skill_lines_stay_short - AssertionE...
    1 failed, 8871 passed, 109 skipped in 613.72s (0:10:13)

### Call 49

Command:
    cat > /tmp/c9.py <<'EOF'
    from pathlib import Path
    def sub(path, *pairs):
        p = Path(path); t = p.read_text(encoding="utf-8")
        for a, b in pairs:
            assert t.count(a) == 1, (path, t.count(a), a)
            t = t.replace(a, b)
        p.write_text(t, encoding="utf-8", newline="\n")
    sub("skills/release/SKILL.md", (
    '''in history, takes the highest as the bump (a `breaking` one counts as `minor`), and makes one local commit and one tag. When
    `config`'s''', '''in history, takes the highest as the bump (a `breaking` one counts as `minor`), and makes one local
    commit and one tag. When `config`'s'''))
    sub("docs/REFERENCE.md", (
    '''and so does `direction.md`, the sections `/sdlc:retro` fills. The plugin's are generic.''',
    '''and so does `direction.md`, the sections `/sdlc:retro` fills, whose `## Next major release` heading
    an override keeps, since `release --check` reads it. The plugin's are generic.'''))
    sub("docs/CONTRIBUTING.md", ('''`error` when it couldn't be rendered, `vocabulary` (every
    tier, stage and impact) and''', '''`error` when it couldn't be rendered, `vocabulary` (every
    tier, stage and impact, an impact's old name included, so its label comes off) and'''))
    EOF
    uv run --group dev python /tmp/c9.py; sed -n 24,34p skills/release/SKILL.md; sed -n 78,92p skills/release/SKILL.md; sed -n 416,426p skills/retro/SKILL.md; sed -n 474,492p guide/process.md
Exit: 0
Output:
       the next cycle in the order this retrospective decided. Propose only the lines that change,
    | `none` | receives nothing different: tests, tooling, anything outside what is released |

    **It isn't the tier.** Tier measures risk and how much ceremony a change owes; impact measures what
    its users notice. `/sdlc:ship` proposes it from the diff, and `sdlc.py ship` refuses a change
    without one.

    **The version they add up to.** A release takes the highest impact among the changes since the last
    one, `none` counting for nothing and `breaking` as `minor`: a breaking change raises the minor
    version, and its line leads the notes under **Breaking changes**, so no one holding the last release
    misses it. The major version is never added up from changes. It is a person's decision, made with
    `/sdlc:release X.0.0`, for a release that changes what the product is to its users: a new direction,
    or a body of capability that changes how they use it, as the direction doc's *Next major release*
    plans it. 1.0.0 is one such decision. An `impact: major` in history, from before `breaking`, is read
    as `breaking` for good. A breaking change that can keep the old form working goes through
    `release.deprecations` first, so its removal lands in a release a person chose.

    ### Stage 6 — Maintain → `/sdlc:health`

    Deterministic detection before a model is asked anything: `commands.scan` runs the repo's scans,

### Call 50

Command:
    cat > /tmp/p2.py <<'EOF'
    from pathlib import Path
    p = Path(".sdlc/work/546-major-release-is-the-persons-decision/plan.md"); t = p.read_text(encoding="utf-8")
    for a, b in (
    ('''`next_version()`, `_change_record()`, `closed_changes()`, `release_due()`, `release_notes()` with
      a one-line helper, a merge of late lines and the two headings, `next_major()` in''',
    '''`next_version()`, `_change_record()`, `closed_changes()`, `release_due()`, `release_notes()` with
      `release_note()` (one line), `late_notes()` (the merge) and the two headings, `next_major()` in'''),
    ('''`docs/FEATURES.md`, `docs/PROCESS.md` (read; its "one major" is a release, so it may stand),
    ''', '''`docs/FEATURES.md`, `docs/CONTRIBUTING.md` (the tracker's vocabulary), `docs/PROCESS.md` (read,
    and unchanged: its "one major" is a release),
    '''),
    ('''- R18: `test_metrics.py`. R19''', '''- R18: `test_metrics.py`. The rule only decides whether the list is plain, as the factory's
      `_plain_section()` does; a list that still holds an `R<n>` item is read as before. R19''')):
        assert t.count(a) == 1, a
        t = t.replace(a, b)
    p.write_text(t, encoding="utf-8", newline="\n")
    EOF
    uv run --group dev python /tmp/p2.py && rm -f /tmp/[scp][0-9]*.py /tmp/prove.py /tmp/t[0-9] /tmp/before.sum && git status --short | grep -v "^ M"; git rev-parse --short HEAD
Exit: 0
Output:
    ?? .sdlc/work/546-major-release-is-the-persons-decision/
    48da4588

### Call 51

Command:
    uv run --group dev pytest -q tests/test_release.py tests/test_release_units.py tests/test_release_pull_request.py tests/test_metrics.py tests/test_bugs.py tests/test_setup_lifecycle.py tests/test_feature_map.py
Exit: 0
Output:
    ........................................................................ [ 10%]
    ........................................................................ [ 20%]
    ........................................................................ [ 30%]
    ........................................................................ [ 41%]
    ........................................................................ [ 51%]
    ........................................................................ [ 61%]
    ........................................................................ [ 72%]
    ........................................................................ [ 82%]
    ........................................................................ [ 92%]
    ..................................................                       [100%]
    698 passed in 226.52s (0:03:46)

### Call 52

Command:
    uv run --group dev pytest -q tests/test_skills.py tests/test_defaults.py tests/test_modules.py tests/test_nothing_local.py tests/test_factory_docs.py tests/test_prompts.py
Exit: 1
Output:
    ......                                                                   [100%]
    =================================== FAILURES ===================================
    _____________________ test_release_skill_lines_stay_short ______________________

        def test_release_skill_lines_stay_short() -> None:
            """Nit 2026-10-24-9: past the frontmatter, release's lines fit 100 characters, but the
            question it asks literally."""
            text = (ROOT / "skills" / "release" / "SKILL.md").read_text(encoding="utf-8")
            body = text.split("\n---\n", 1)[1]
            long = [line for line in body.splitlines() if len(line) > 100 and not line.startswith("> `")]
    >       assert long == []
    E       assert ['commit and ...ushes `main`'] == []
    E
    E         Left contains one more item: "commit and one tag. When `config`'s `git.push` names `release` (a GitHub repo's default), the same approval pushes `main`"
    E         Use -v to get more diff

    tests/test_skills.py:906: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_release_skill_lines_stay_short - assert ['c...
    1 failed, 1085 passed in 47.15s

### Call 53

Command:
    uv run --group dev pytest -q tests/test_land.py tests/test_train.py tests/test_autopilot.py tests/test_train_lifecycle.py tests/test_archive.py tests/test_sdlc.py tests/test_retro.py -k "impact or breaking or major or change_risk or every_signal or land_shown or shipped_changes_old or due or work_mix"
Exit: 0
Output:
    ........................................                                 [100%]
    40 passed, 1839 deselected in 71.80s (0:01:11)

### Call 54

Command:
    uv run --quiet --script scripts/sdlc.py accept 546
Exit: 0
Output:
        },
        {
          "name": "No skill offers major",
          "command": "set -e\nfiles='skills plugins/factory/skills plugins/factory/agents plugins/factory/README.md README.md\ndocs/FEATURES.md docs/PROCESS.md'\nif grep -rnE '`major`|impact: major|major ?\\||\\| ?major|major (change|impact)' $
          "exit": 0,
          "passed": true,
          "timed_out": false,
          "timeout": 300,
          "timeout_set": false,
          "seconds": 0.0,
          "left": [],
          "output": ""
        }
      ],
      "passed": true,
      "timed_out": false,
      "base": "48da4588b36869ec1f97c4042d75759a9fc42001",
      "problems": [],
      "warnings": []
    }

### Call 55

Command:
    uv run --group dev ruff check .
Exit: 0
Output:
    All checks passed!

### Call 56

Command:
    uv run --group dev ruff format --check .
Exit: 0
Output:
    461 files already formatted

### Call 57

Command:
    ! git grep -nE "major. ?[|,] ?.?minor|impact: major\|" -- README.md docs guide skills plugins/factory scripts templates
Exit: 0
Output:
    (Bash completed with no output)

### Call 58

Command:
    uv run --group dev pytest -q tests/test_skills.py tests/test_defaults.py tests/test_modules.py tests/test_nothing_local.py tests/test_factory_docs.py tests/test_prompts.py
Exit: 0
Output:
    ........................................................................ [  6%]
    ........................................................................ [ 13%]
    ........................................................................ [ 19%]
    ........................................................................ [ 26%]
    ........................................................................ [ 33%]
    ........................................................................ [ 39%]
    ........................................................................ [ 46%]
    ........................................................................ [ 53%]
    ........................................................................ [ 59%]
    ........................................................................ [ 66%]
    ........................................................................ [ 72%]
    ........................................................................ [ 79%]
    ........................................................................ [ 86%]
    ........................................................................ [ 92%]
    ........................................................................ [ 99%]
    ......                                                                   [100%]
    1086 passed in 50.60s

### Call 59

Command:
    git status --short && git diff --stat
Exit: 0
Output:
     scripts/sdlc.py                      | 126 ++++++++++++++++++++++-------
     skills/release/SKILL.md              |  19 +++--
     skills/retro/SKILL.md                |   6 +-
     skills/ship/SKILL.md                 |   2 +-
     skills/status/SKILL.md               |   2 +-
     templates/direction.md               |   5 +-
     tests/test_archive.py                |  15 ++++
     tests/test_autopilot.py              |  14 ++--
     tests/test_bugs.py                   |  17 ++++
     tests/test_land.py                   |  73 +++++++++++------
     tests/test_metrics.py                |  10 +++
     tests/test_release.py                | 151 +++++++++++++++++++++++++++++++++--
     tests/test_release_pull_request.py   |  61 +++++++++++++-
     tests/test_release_units.py          |  26 ++++++
     tests/test_retro.py                  |  28 +++++++
     tests/test_sdlc.py                   |  28 ++++++-
     tests/test_setup_lifecycle.py        |  15 ++++
     tests/test_train.py                  |  13 +--
     tests/test_train_lifecycle.py        |   2 +-
     35 files changed, 618 insertions(+), 141 deletions(-)

