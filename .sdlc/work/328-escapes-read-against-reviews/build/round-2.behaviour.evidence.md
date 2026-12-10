# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: c442b15c-3765-4a25-8d40-9e9cb0d14f0f
Task: review

### Call 1

Command:
    git log --oneline -8 && git status --short && ls .sdlc/work/328-escapes-read-against-reviews .sdlc/work/328-escapes-read-against-reviews/build .sdlc/work/328-escapes-read-against-reviews/reviews/*
Exit: 0
Output:
    notes.md
    reviews
    runs

    .sdlc/work/328-escapes-read-against-reviews/build:
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-2.evidence.md
    round-2.files
    round-2.gate.md
    round-2.md

    .sdlc/work/328-escapes-read-against-reviews/reviews/round-1:
    behaviour.md
    code.md
    docs.md
    verified.md

### Call 2

Command:
    git diff .sdlc/REVIEW.md
Exit: 0
Output:
    +  of 2026-11-22 to 2026-12-07: nine, from `244-evidence-from-transcript`,
    +  `249-cited-part-of-a-command` and three earlier factory changes.
    +- **A state an off-path end leaves that no step clears.** A run that ends off its main path (held
    +  by autopilot, stopped before the approver, escalated then answered, marked failed in a train)
    +  leaves a stage, a `Needs you` reason or an unticked default that only the main path's next step
    +  would clear, so `status`, the board or ship goes on showing or skipping it. For each new stop,
    +  hold or escalation, find the step that clears it on every way out, and the test that takes that
    +  way.
    +- **A commit that stages what the change didn't write.** Ship, land or close stages a file or the
    +  tree whole (everything uncommitted, untracked files included; the register as the main checkout
    +  holds it), and takes what another session or a tool left there: an untracked lock file, another
    +  session's half-filed seed. Stage only what the change or the step itself wrote, and refuse
    +  naming the rest.
    +- **Two versions of the plugin's code in one run.** A long-lived process (autopilot's loop, a
    +  landing run from the base branch) keeps one version in memory while the steps it starts load
    +  another from disk: a change's own `sdlc.py` called by the base branch's `landing.py`, or a
    +  landed edit to `factory.py` run by the next step of the loop that landed it. Look for each
    +  process that outlives a landing, and what it calls by path afterwards.

     ## Pass 2 — Contract

### Call 3

Command:
    grep -n "def bugs_retro\|def escapes\|def closed_changes\|def _escap\|def inbox_entries\|Sdlc-Runtime\|def parse_trailers\|def bind\|def retro_module\|def _retro\b" scripts/retro.py scripts/sdlc.py scripts/metrics.py | head -50; ls ${TMPDIR:-/tmp} | head -40
Exit: 0
Output:
    betaenrollmentagent
    BlobRegistryFiles-2bRprGTc
    BlobRegistryFiles-2POTesJx
    BlobRegistryFiles-5WiLUWDN
    BlobRegistryFiles-GetvKC5U
    BlobRegistryFiles-iDRTI07W
    BlobRegistryFiles-MFQwozNG
    BlobRegistryFiles-Yt9JIGXv
    bw-__2sct7u
    bw-__3nas2o
    bw-__75_if6
    bw-__7y1ygr
    bw-__gwxvn2
    bw-__kxl0_8
    bw-__m885ly
    bw-_049hu7h
    bw-_08od5fo
    bw-_0fkrgvc
    bw-_0gh5u92
    bw-_0mw5ek4

### Call 4

Command:
    sed -n 4277,4420p scripts/retro.py; sed -n 1810,1880p scripts/retro.py; sed -n 7358,7440p scripts/sdlc.py; grep -n "bugs_retro\|bind\|def load_retro\|retro_module\|_load(\"retro" scripts/sdlc.py | head -20
Exit: 0
Output:
                found.append(rec)
        return found


    def _release_tag(rel: dict, version: str) -> tuple[str | None, str | None]:
        """The tag `release.tag` names for `version`, or why it can't: a host's template is input,
        and bad input is reported rather than raised."""
        try:
            return rel["tag"].format(version=version), None
        except (KeyError, IndexError, ValueError):
            return None, f"release.tag {rel['tag']!r} may hold only {{version}}"


    def _adoption_commit(home: Path) -> str | None:
        """The commit that first added `.sdlc/config.toml`: where the repo took the plugin up. The
        oldest add, `log`'s last line, since `-1 --reverse` limits before it reverses."""
        out = _git(home, "log", "--diff-filter=A", "--format=%h", "--", f"{HOST_DIR}/config.toml")
        return out.splitlines()[-1] if out else None

    8160:    their binding, as `sdlc.factory_records`, so a test's stand-in here reaches them too."""

### Call 5

Command:
    S=$(mktemp -d) && echo $S && git log --format='%H %cs %s' --grep='^Retrospective 2026-12-07' -3 main
Exit: 0
Output:
    <tmp>/tmp.8mtrkgSlfv
    53830318f3da2f9168b8d86907c657fba1ea4477 2026-12-07 Retrospective 2026-12-07

### Call 6

Command:
    S=<tmp>/tmp.8mtrkgSlfv; git clone --quiet --no-checkout . $S/clone && git -C $S/clone checkout --quiet -B main 53830318f3da2f9168b8d86907c657fba1ea4477^ && cat > $S/versions.py <<'EOF'
    import importlib.util, sys
    from collections import Counter, defaultdict
    from datetime import date
    from pathlib import Path

    spec = importlib.util.spec_from_file_location("sdlc", sys.argv[1])
    sdlc = importlib.util.module_from_spec(spec)
    sys.modules["sdlc"] = sdlc
    spec.loader.exec_module(sdlc)
    home = Path(sys.argv[2])
    cfg = sdlc.load_config(home)
    trunk = cfg["git"]["base"]
    rs = sdlc._retro_module() if hasattr(sdlc, "_retro_module") else None
    if rs is None:
        s2 = importlib.util.spec_from_file_location("retro", Path(sys.argv[1]).parent / "retro.py")
        rs = importlib.util.module_from_spec(s2)
        s2.loader.exec_module(rs)
        rs.sdlc = sdlc
    hist = sdlc.closed_changes(home, None, trunk, read=True)
    bounds = sdlc.retrospectives(home, trunk)
    window = {c["name"] for c in sdlc.closed_changes(home, bounds[0]["sha"], trunk, read=False)}
    bugs = [b for rec in hist for b in ((rec.get("metrics") or {}).get("fixes") or {}).values()]
    bugs += sdlc.bug_entries(home, sdlc.severities(home, cfg))[0]
    esc = defaultdict(list)
    for b in bugs:
        by, rep = b.get("introduced_by"), str(b.get("reported") or "unknown")
        if by in (None, "", "unknown") or rep == "unknown":
            continue
        n = next((c["name"] for c in hist if sdlc.names_change(c["name"], str(by))), None)
        if n:
            esc[n].append(date.fromisoformat(rep))
    end = date(2026, 12, 7)
    rows = defaultdict(list)
    for c in hist:
        if rs._way(c) != "factory":
            continue
        rt = (c.get("metrics") or {}).get("runtime") or {}
        rows[str(rt.get("plugin", "unrecorded"))].append((c, str(rt.get("claude", "-"))))
    for v, cs in sorted(rows.items()):
        age = lambda c: (end - date.fromisoformat(c["close_date"])).days
        all_n = sum(len(esc[c["name"]]) for c, _ in cs)
        old = [c for c, _ in cs if age(c) >= 3]
        three = sum((d - date.fromisoformat(c["close_date"])).days <= 3 for c in old for d in esc[c["name"]])
        print(v, "any", all_n, len(cs), round(all_n / len(cs), 2), "3d", three, len(old), round(three / len(old), 2))
        print("  claude", Counter(x for _, x in cs))
        print("  age<=3", sum(age(c) <= 3 for c, _ in cs), "age>=15", sum(age(c) >= 15 for c, _ in cs),
              "close", min(c["close_date"] for c, _ in cs), max(c["close_date"] for c, _ in cs),
              "in window", sum(c["name"] in window for c, _ in cs))
        for c, _ in cs:
            if esc[c["name"]] and v != "unrecorded":
                print("  ", c["name"], c["close_date"], [(str(d), (d - date.fromisoformat(c["close_date"])).days) for d in esc[c["name"]]])
    print("window", len(window))
    EOF
    uv run --no-project --quiet --with python-frontmatter --with PyYAML python $S/versions.py "$PWD"/scripts/sdlc.py $S/clone
Exit: 1
Output:
    Traceback (most recent call last):
      File "<tmp>/tmp.8mtrkgSlfv/versions.py", line 12, in <module>
        trunk = cfg["git"]["base"]
                ~~~^^^^^^^
    TypeError: tuple indices must be integers or slices, not str

### Call 7

Command:
    S=<tmp>/tmp.8mtrkgSlfv; perl -pi -e 's/^cfg = sdlc.load_config\(home\)$/cfg = sdlc.load_config(home)[0]/' $S/versions.py && uv run --no-project --quiet --with python-frontmatter --with PyYAML python $S/versions.py "$PWD"/scripts/sdlc.py $S/clone
Exit: 0
Output:
    1.10.0 any 2 36 0.06 3d 2 36 0.06
      claude Counter({'2.1.311': 36})
      age<=3 0 age>=15 36 close 2026-11-19 2026-11-20 in window 0
       181-landing-nits-and-fixes 2026-11-19 [('2026-11-19', 0)]
       196-evidence-and-deleted-conflicts 2026-11-20 [('2026-11-20', 0)]
    1.11.0 any 4 26 0.15 3d 1 26 0.04
      claude Counter({'2.1.311': 24, '2.1.311,2.1.323': 2})
      age<=3 0 age>=15 26 close 2026-11-21 2026-11-22 in window 0
       216-autopilot 2026-11-21 [('2026-12-04', 13), ('2026-12-04', 13), ('2026-12-04', 13)]
       227-docs-reviewer 2026-11-22 [('2026-11-22', 0)]
    1.12.0 any 7 51 0.14 3d 7 36 0.19
      claude Counter({'2.1.332': 37, '2.1.326,2.1.331': 11, '2.1.323': 2, '2.1.326,2.1.330': 1})
      age<=3 48 age>=15 0 close 2026-11-23 2026-12-07 in window 51
       237-share-the-machine 2026-12-02 [('2026-12-04', 2)]
       244-evidence-from-transcript 2026-12-04 [('2026-12-04', 0), ('2026-12-04', 0), ('2026-12-04', 0)]
       249-cited-part-of-a-command 2026-12-04 [('2026-12-04', 0), ('2026-12-04', 0), ('2026-12-04', 0)]
    unrecorded any 13 83 0.16 3d 8 83 0.1
      claude Counter({'-': 83})
      age<=3 0 age>=15 83 close 2026-11-17 2026-11-19 in window 0
    window 51

### Call 8

Command:
    uv run --group dev pytest -q tests/test_defaults.py tests/test_nothing_local.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................................ [ 52%]
    .................................................................        [100%]
    137 passed in 1.02s

### Call 9

Command:
    grep -nE "def (cited_commands|evidence_problems|unrecovered|read_proposals|split_draft)\b" plugins/factory/scripts/*.py
Exit: 0
Output:
    plugins/factory/scripts/evidence.py:464:def cited_commands(text: str) -> list[str] | None:
    plugins/factory/scripts/evidence.py:735:def evidence_problems(root: Path, folder: Path, reply: Path, role: str) -> list[str]:
    plugins/factory/scripts/factory.py:6882:def split_draft(reply: str) -> tuple[str | None, str, str | None]:
    plugins/factory/scripts/landing.py:335:def read_proposals(folder: Path) -> tuple[dict[str, tuple], list[tuple[str, str]]]:
    plugins/factory/scripts/landing.py:486:def unrecovered(paths: list[str], recover: list[tuple[str, str]]) -> list[str]:

### Call 10

Command:
    git status --short
Exit: 0
Output:
     M .sdlc/REVIEW.md
    ?? .sdlc/work/328-escapes-read-against-reviews/

