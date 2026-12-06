# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every Bash call it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 94ffa948-b6a4-4cbb-b8db-efe1d0ea3549
Task: build

### Call 1

Command:
    ls .sdlc/work/284-status-recommends-build && cat .sdlc/work/284-status-recommends-build/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    ## Open questions

    - Should `status` also show intent as the alternative ("or `/sdlc:intent <id>` by hand"), or only
      the one command?

    ## Approach

    - In `scripts/sdlc.py`, a `seed_command(ids, cfg)` choosing build when the factory is enabled and
      build's seed path would take the ids (one seed, or a group once 2026-12-05-7 lands; no
      `worktree_setup` until then), intent otherwise, or the fix when neither can; used by the `seed()`
      row and the theme's `command`, its copy of build's refusals pinned by a test against
      `cmd_seed()`.
    - Reword status's `SKILL.md` (lines 3, 75–77, 188) and idea's, bug's and triage's Step 6,
      descriptions and Out of scope to "the command `status` names".
    - README, REFERENCE and PROCESS where they name intent for a seed.
    ?? .sdlc/work/284-status-recommends-build/
    e07faea7 Close 285-build-opens-several-seeds
    e84eae6d Build opens several seeds as one change, and runs worktree_setup after its yes
    b88d72f7 Close 283-board-stop-lines-fold

### Call 2

Command:
    ls -R .sdlc/work/284-status-recommends-build/runs; git show --stat HEAD~1 | head -40; grep -n "sdlc:intent" scripts/sdlc.py | head -40
Exit: 0
Output:
     .../reviews/land-1/test.md                         |   24 +
     .../reviews/round-1/behaviour.md                   |   15 +
     .../reviews/round-1/code.md                        |   19 +
     .../reviews/round-1/docs.md                        |   11 +
     .../reviews/round-1/test.md                        |   15 +
     .../reviews/round-1/verified.md                    |    8 +
     .../reviews/round-2/behaviour.md                   |   17 +
    28:`/sdlc:intent`, plan mode and `/sdlc:ship` do the judgment.
    170:# Who opened a change without a person's `/sdlc:intent`: the factory's autopilot (216).
    291:        # change's number comes from: GitHub's issue, opened by /sdlc:intent, or the counter.
    2004:    # The explicit link: /sdlc:intent writes the seed's id into `idea:`, older intents its title or
    2334:        # The main checkout too: `worktree_setup`'s `{main}`, filled by /sdlc:intent from here.
    2605:    """The values each issue field the project doc turns on can take, as JSON, for /sdlc:intent to
    2822:    """A batch of changes for `/sdlc:intent`, one group an argument, read against the register
    2902:    "a batch of changes for /sdlc:intent, read and ordered, as JSON; writes nothing",
    8046:                "command": f"/sdlc:intent {e['id'] or e['title']}"}  # fmt: skip
    8092:                              "command": f"/sdlc:intent pay down the [{theme}] nits"})  # fmt: skip
    8186:                  "command": f"/sdlc:intent pay down the [{n['theme']}] nits"}
    8191:        command = f"/sdlc:intent {' '.join(ids)}" if name and len(ids) > 1 else None
    8364:# Where a change names the nits it takes in, as `/sdlc:intent` and `/sdlc:spec` write them: a

### Call 3

Command:
    sed -n 7990,8260p scripts/sdlc.py
Exit: 0
Output:
    TRIAGE_VERDICTS = ("resolved", "wontfix", "not-a-bug", "duplicate")
    TRIAGE_REF_NEEDED = ("resolved", "duplicate")


    def _triage_verdicts(
        triaged: list[str], whys: list[str], refusals: list[str]
    ) -> tuple[list[str], list[str], list[int]]:
        """`--triaged <N>=<verdict>[:<ref>]` and `--why <N>=<text>` as the `Sdlc-Triaged:` trailers,
        the `Why #N:` body lines and the issue numbers, adding to `refusals` what's malformed: a
        verdict not in TRIAGE_VERDICTS, a resolved or duplicate one with no ref, any other with no
        why. The why is the reason the issue's closing comment gives."""
        said: dict[int, str] = {}
        for w in whys:
            n, _, text = w.partition("=")
            if not n.strip().lstrip("#").isdigit() or not text.strip():
                refusals.append(f"--why {w}: give it as <N>=<one line>")
                continue
            said[int(n.strip().lstrip("#"))] = " ".join(text.split())
        trailers, body, numbers = [], [], []
        for t in triaged:

### Call 4

Command:
    grep -n "def cmd_seed\|def cmd_open_seed\|def _seed_refus\|refus" plugins/factory/scripts/factory.py | grep -in seed | head -30
Exit: 0
Output:
    234:8673:    `discard` and the lead alone, remove that folder and nothing else, refused once `open-seed`
    235:8682:    out: dict = {"seed": ident, "folder": None, "refusals": []}
    245:8727:    free_nits, why_nits = _seed_nits(main) if nits and not out["refusals"] else ([], None)
    253:8820:def cmd_seed_spec(root: Path, seed: str, revise: str | None, recheck: bool) -> int:
    255:8833:        refusals.append(f"no seed folder {rel}: run seed {seed} first")
    265:8850:    scaffold = None if refusals or resumed else seed_scaffold(main, meta.get("slug") or "", title)
    269:8854:        return emit({"seed": seed, "refusals": refusals}, 1)
    270:8985:def cmd_seed_start(root: Path, seed: str, purpose: str) -> int:
    273:9008:        refusals.append(f"a seed starts only a build, not a {purpose}: /sdlc-factory:build {seed}")
    274:9010:        refusals.append(f"no entry.md in {out['folder']}: run seed {seed} first")
    275:9012:        refusals.append(f"no draft intent.md in {out['folder']}: run seed {seed}, then draft it")
    277:9016:        refusals.append(f"no spec draft yet: run agent {seed} --task spec first")
    281:9026:    config, why = _seed_config(main) if not refusals else ({}, None)
    282:9027:    _, open_ids, why_items = _seed_items(main) if not refusals and not why else ([], None, None)
    285:9101:def _shown_refusals(main: Path, folder: Path, seed: str, tier: str | None) -> list[str]:
    286:9190:def cmd_open_seed(root: Path, seed: str) -> int:
    288:9203:    reported, never a refusal), and the seed folder removed last."""
    290:9209:        out["refusals"].append("autopilot never opens a seed through build: run it yourself")
    291:9212:        out["refusals"].append(f"no seed folder for {seed}: run seed {seed} first")
    292:9220:        out["refusals"] = _shown_refusals(main, folder, seed, meta.get("tier"))

### Call 5

Command:
    sed -n 8560,8820p plugins/factory/scripts/factory.py
Exit: 0
Output:
            return None
        text = path.read_text(encoding="utf-8")
        stamp = date.today().isoformat()
        return text.replace("SLUG", slug).replace("YYYY-MM-DD", stamp).replace("TITLE", title)


    def seed_spec_prompt(main: Path, folder: Path, words: str | None, recheck: bool) -> str:
        """The seed's spec-writer prompt: a revision's or a recheck's part to the session resumed,
        else `common.head` naming the seed folder and the main checkout, `spec.draft`, and
        `spec.seed`, which says the change isn't opened and its scaffold's `NNN` stays."""
        if words is not None:
            return prompt_part("spec", "revise", words=words)
        if recheck:
            return prompt_part("spec", "recheck")
        rel = folder.relative_to(main).as_posix()
        head = prompt_part("common", "head", rel=rel, root=main)
        return f"{head} {prompt_part('spec', 'draft')} {prompt_part('spec', 'seed')}"


    def cmd_seed_spec(root: Path, seed: str, revise: str | None, recheck: bool) -> int:

### Call 6

Command:
    grep -n "SEED_INTENT\s*=" -A3 plugins/factory/scripts/factory.py; grep -n "def factory_enabled\|def entry_issues\|def entry_fields\|def is_nit\|\"ignored\"" scripts/sdlc.py; grep -rn "factory_enabled" scripts/*.py tests/*.py | grep -v "^scripts/sdlc.py:.*def " | head -30
Exit: 0
Output:
    8491-def main_checkout(root: Path) -> Path:
    652:def factory_enabled(home: Path) -> tuple[bool, str | None]:
    734:            "ignored": ignored,
    1638:def entry_issues(entry: dict) -> list[int] | None:
    1753:def is_nit(entry: dict) -> bool:
    2074:        problems.append({"dir": f"{rel}/", "kind": "ignored", "detail": ignored_message(root)})
    scripts/sdlc.py:752:        "factory": dict(zip(("enabled", "scope"), factory_enabled(home), strict=True)),
    scripts/sdlc.py:3591:    jobs = _gate_jobs_at(home, trunk) if factory_enabled(home)[0] else None
    scripts/sdlc.py:8869:        if why == NO_SHOTS and not factory_enabled(home)[0]:
    scripts/retro.py:2908:    return sdlc._own_repo(home) or sdlc.factory_enabled(home)[0]
    tests/test_hand_gate.py:501:    monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (False, None))
    tests/test_hand_gate.py:505:    monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (True, "user"))
    tests/test_surface.py:98:    monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (False, None))
    tests/test_surface.py:156:    monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (True, "project"))
    tests/test_surface.py:159:    monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (False, None))
    tests/test_surface.py:304:    monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (True, "project"))
    tests/test_sdlc.py:2809:        assert sdlc.factory_enabled(home) == (True, scope)
    tests/test_sdlc.py:2816:    assert sdlc.factory_enabled(home) == (False, "local")
    tests/test_sdlc.py:2820:    assert sdlc.factory_enabled(home) == (True, "project")
    tests/test_sdlc.py:2861:    assert sdlc.factory_enabled(tmp_path) == (True, "user")

### Call 7

Command:
    sed -n 640,760p scripts/sdlc.py; sed -n 1630,1660p scripts/sdlc.py; grep -n "next_up(" scripts/*.py | head; grep -n "def cmd_status" -A40 scripts/sdlc.py | head -80
Exit: 0
Output:
            m = ISSUE_REF_RE.match(part.strip())
            if not m:
                return None
            out.append(int(m.group(1)))
        return out


    def intent_ideas(text: str) -> list[str]:
        """Every seed an intent's `idea:` names, read as text, so an id is never a date: one id or
        title, or a list of them (`idea: [2026-10-24-4, 2026-11-12-2]`) when a change takes several,
        a theme's. [] when it names none."""
        return [v for v in frontmatter_list(text, "idea") or [] if v.strip()]


    def intent_idea(text: str) -> str:
    scripts/retro.py:19:and release call on every run (`retro_due()`, `next_up()`, the doc readers, the history walks)
    scripts/sdlc.py:7999:def next_up(home: Path, cfg: dict, open_changes: list[dict], today: date) -> dict:
    scripts/sdlc.py:11989:        # The factory's autopilot reads its candidates here (216 R10): `next_up()`'s items, in
    scripts/sdlc.py:11995:        found = next_up(home, cfg, a["open"], date.fromisoformat(a["today"]))
    scripts/sdlc.py:12090:    a["next_up"] = next_up(home, cfg, a["open"], date.fromisoformat(a["today"]))

### Call 8

Command:
    sed -n 11975,12000p scripts/sdlc.py; sed -n 12080,12095p scripts/sdlc.py; grep -n '\["command"\]\|get("command")' scripts/*.py plugins/factory/scripts/*.py | head -20
Exit: 0
Output:
    scripts/closing.py:1282:            sdlc._sh(c.wipe["command"]), cwd=c.main, capture_output=True, encoding="utf-8",
    scripts/factory_records.py:1298:            attempts[-1]["command"] = line[len("Command: ") :].strip()
    scripts/metrics.py:574:            writes, bg, test = _shell(str(inp.get("command") or ""), check)
    scripts/metrics.py:706:    segments = _segments(str(inp.get("command") or ""))
    scripts/metrics.py:865:        human["command"] = human["plugin"] = True
    scripts/metrics.py:1232:                if event["command"] and not event.get("plugin", True):
    scripts/metrics.py:1233:                    stages[turn_stage]["command"] += 1
    scripts/metrics.py:1234:                elif not event["command"]:
    scripts/metrics.py:1375:        "command": sum(s["command"] for s in stages.values()),
    scripts/metrics.py:1475:    typed = event["kind"] == "human" and not event["command"]
    scripts/metrics.py:1694:        fields = {**s["kinds"], "harness": s["harness"], "command": s["command"]}
    scripts/retro.py:841:        command += m["totals"].get("command") or 0
    scripts/retro.py:4484:                if (hit := TOOL_CALL_RE.match(n)) and f"{hit[1]}:{hit[2]}" in vocab["command"]
    plugins/factory/scripts/factory.py:2310:            "command": _redacted(call["command"]),
    plugins/factory/scripts/factory.py:2366:        lines += [f"### Call {i}", "", "Command:", *_indented(call["command"].rstrip("\n"))]
    plugins/factory/scripts/factory.py:2585:        parts = command_parts(ECHO_EXIT_RE.sub("", call["command"]))
    plugins/factory/scripts/factory.py:2616:        flip = keys.get(_command_key(call["command"]))
    plugins/factory/scripts/factory.py:2689:    last = {_command_key(call["command"]): call for call in calls}
    plugins/factory/scripts/factory.py:2700:            whole = " ".join(call["command"].split())
    plugins/factory/scripts/factory.py:4400:            attempts[-1]["command"] = line[len("Command: ") :].strip()

### Call 9

Command:
    grep -n "'command'\]\|\[\"command\"\]\|command\b" scripts/sdlc.py | sed -n 1,400p | grep -n "item\|\"command\"\|'command'" | head -40; grep -rn "command" scripts/board.py | grep -i "item\|next\|seed" | head
Exit: 0
Output:
    49:2629:                    _sh(field["command"].replace("{field}", name)),
    59:3043:                _sh(check["command"]),
    60:3062:                "command": check["command"],
    70:3714:        "command": last["command"] if last else None,
    72:3850:                command = given.get("command") if isinstance(given, dict) else None
    101:7347:        "command": None,
    102:7385:        report["command"], problem = _host_command(rel, "publish", version, tag)
    104:7391:    if report["command"] and not check_only:
    107:7403:                _sh(report["command"]), cwd=home, capture_output=True, encoding="utf-8",
    108:7420:        ("publish command", lambda: not report["command"] or published(), run_command),
    111:7444:    if report["command"] and _git(home, "rev-parse", "-q", "--verify", NOTES_REF) is not None:
    123:8046:                "command": f"/sdlc:intent {e['id'] or e['title']}"}  # fmt: skip
    124:8092:                              "command": f"/sdlc:intent pay down the [{theme}] nits"})  # fmt: skip
    125:8186:                  "command": f"/sdlc:intent pay down the [{n['theme']}] nits"}
    127:8192:        grouped.append({"theme": t["theme"], "items": rows, "command": command})
    143:9776:                out[key].append({"command": command, "source": source})
    150:10974:UPSTREAM_COMMON = {DEFAULT_TRUNK, "master", "origin", "head", "none", "github", "local", "command"}
    162:11890:            return f"{indent}{item['label']}  {theme}{item['title']}  ({age})  → {item['command']}"
    163:11897:                if group.get("command"):
    164:11898:                    print(f"      → {group['command']}  (its ideas as one change)")

### Call 10

Command:
    grep -n "next_up\|sdlc:intent\|command" scripts/board.py | head -20; sed -n 11870,11910p scripts/sdlc.py
Exit: 0
Output:
            if a.get("all"):
                for group in nxt["all"]:
                    print(f"    {group['theme']}")
                    for item in group["items"]:
                        print(line({**item, "theme": None}, "      "))
                    if group.get("command"):
                        print(f"      → {group['command']}  (its ideas as one change)")
            else:
                # What's ready to build first, then what needs the person's decision, sharing one cap.
                ready = [i for i in nxt["items"] if i.get("group") == "ready"]
                decide = [i for i in nxt["items"] if i.get("group") != "ready"]
                shown = (ready + decide)[:NEXT_SHOWN]
                low = sum(1 for i in decide if i["rule"] == "low")
                print(f"    Ready to build: {len(ready)}")
                for item in shown[: len(ready)]:
                    print(line(item, "      "))
                print(f"    Needs a decision: {len(decide)}" + (f" ({low} low)" if low else ""))
                for item in shown[len(ready) :]:
                    print(line(item, "      "))

### Call 11

Command:
    grep -n "sdlc:intent\|sdlc-factory:build" skills/status/SKILL.md skills/idea/SKILL.md skills/bug/SKILL.md skills/triage/SKILL.md README.md docs/REFERENCE.md docs/PROCESS.md
Exit: 0
Output:
    docs/REFERENCE.md:588:never which repo. `/sdlc:intent` proposes it, from an entry's `Origin: host` line first, and names
    docs/REFERENCE.md:602:  whatever its kind. `/sdlc:intent` copies an entry's `Issue:` numbers onto the new change's
    docs/REFERENCE.md:650:plugin in another repo, never naming which; `/sdlc:intent` proposes it as the change's `origin:`. Each line's command is `/sdlc:intent <id>`. A seed
    docs/REFERENCE.md:673:`/sdlc:intent <id> <id> …` under a theme holding two or more ideas: one change that takes them all
    docs/REFERENCE.md:677:person's own: `/sdlc:intent 2026-10-24-4 2026-11-12-2 as keep-drafts tier 1; 2026-11-14-1 as
    docs/REFERENCE.md:699:`/sdlc-factory:build NNN`, on a `→` line under its title; once a role's reply has used its mend and
    docs/REFERENCE.md:723:/sdlc-factory:build NNN if no session runs it` for a mend or a reask past the agent's timeout), `parked past its deadline: free <resource>` for a park past its
    docs/REFERENCE.md:790:`build` names the session running `/sdlc-factory:build NNN`, which asks it again when rerun. A stop
    docs/REFERENCE.md:993:`/sdlc:intent` settles a change's number before its folder, worktree and branch exist, all named
    docs/REFERENCE.md:997:  `/sdlc:intent` opens for it, labelled `sdlc`. GitHub hands each number out once, so two people
    docs/REFERENCE.md:1026:  `/sdlc:intent`, `/sdlc:spec` and `/sdlc:ship`, so it shows the change as it is, its title the
    docs/REFERENCE.md:1090:`/sdlc:intent` reads it, offers only the values `sdlc.py lookup` lists, and writes the answers
    docs/REFERENCE.md:1125:rebase onto it. `/sdlc:intent` proposes the line in its draft, from the open outcomes only, and
    docs/REFERENCE.md:1382:factory's supervisor keeps a change's typed `/sdlc-factory:build` or `land` but none of its calls,
    docs/REFERENCE.md:1729:checkout carrying several changes: a change counts of it only the `/sdlc-factory:build` naming it
    docs/PROCESS.md:25:  intent["/sdlc:intent<br/>calls: config, status, next, lookup, groups, nits, new, sync"]
    docs/PROCESS.md:26:  intent --> wintent["WAIT: /sdlc:intent"]
    docs/PROCESS.md:36:  build -->|factory| fbuild["/sdlc-factory:build<br/>calls: config, start, fresh, seed, open-seed, agent, gate, verdicts, carry, decisions, stage<br/>builder, reviewers, arbiter and approver in rounds"]
    docs/PROCESS.md:37:  fbuild --> wfbuild["WAIT: /sdlc-factory:build"]
    docs/PROCESS.md:100:  seeds --> next["the next /sdlc:intent"]

### Call 12

Command:
    sed -n 65,110p skills/status/SKILL.md; sed -n 180,192p skills/status/SKILL.md; sed -n 640,680p docs/REFERENCE.md; sed -n 90,105p docs/PROCESS.md; sed -n 118,126p README.md
Exit: 0
Output:
      triage["/sdlc:triage<br/>calls: config, intake, bugs, next-entry, inbox-commit, mark-triaged, needs-info, sync"] --> wtriage["WAIT: /sdlc:triage"]
      feval["/sdlc-factory:eval<br/>calls: config, escapes, score, report-dir<br/>replays reviewers on escaped bugs"] --> wfeval["WAIT: /sdlc-factory:eval"]
      freview["/sdlc-factory:review<br/>calls: config, slice, report-dir<br/>reviews code no change touched"] --> wfreview["WAIT: /sdlc-factory:review"]
      written --> seeds["inbox.md: seeds"]
      widea --> seeds
      wbug --> seeds
      wtriage --> seeds
      wfreview --> seeds
      wfeval --> report["writes: a report under .sdlc/reports/"]
      seeds --> next["the next /sdlc:intent"]
    ```
    | 1 | a small, contained change | `intent.md`, with a short Approach |
    | 2 | anything others rely on, or near an invariant | `intent.md`, `spec.md`, `plan.md` |

    `/sdlc:status` tells you where every open change is and what to do next, from any worktree. Requests
    not ready to be a change go in `.sdlc/work/inbox.md`, where `/sdlc:idea` files them from any
    checkout and `/sdlc:intent <id>` can start from one; give one
    an `After: <id>` line to make it wait for another, and status's **Next up** puts forward the ten to
    start once the open changes are done, with each theme's count (`status --all` lists every one).
    Something already broken is a bug: `/sdlc:bug` files it with a severity, and it comes first,

### Call 13

Command:
    grep -n "isn't #N\|issues\") is None\|entry_issues(.*) is None" scripts/sdlc.py skills/intent/*.md | head; grep -n "def work_ignored" -A12 scripts/sdlc.py; grep -n "def cmd_groups" scripts/sdlc.py
Exit: 0
Output:
    scripts/sdlc.py:2875:                say(f"{name}: {ident}'s Issue: line isn't #N, …")
    843:def work_ignored(home: Path) -> bool | None:
    844-    """Whether git ignores the change folder here; None outside git. With the slash, because
    845-    `check-ignore` only matches a directory pattern against a path it is told is a directory, and
    846-    the folder needn't exist yet."""
    847-    try:
    848-        code = subprocess.run(
    849-            ["git", "-C", str(home), "check-ignore", "-q", f"{work_rel(home)}/"],
    850-            capture_output=True,
    851-        ).returncode
    852-    except FileNotFoundError:
    853-        return None
    854-    return {0: True, 1: False}.get(code)
    855-
    2821:def cmd_groups(root: Path, texts: list[str]) -> int:

### Call 14

Command:
    sed -n 2860,2885p scripts/sdlc.py; grep -n "Issue" skills/intent/SKILL.md | head
Exit: 0
Output:
                    say(f"{name}: {ident} is taken by {', '.join(sorted(holders))}")
                elif entry["status"] == "building" and not created:
                    say(f"{name}: {ident} is tagged [building]")
                issues = entry_issues(entry)
                if issues is None:
                    say(f"{name}: {ident}'s Issue: line isn't #N, …")
                kind = "idea" if entry["status"] == "seed" else entry["status"]
                ids.append({"id": ident, "kind": kind, "title": entry["title"],
                            "issues": issues or []})  # fmt: skip
            groups.append(
                {**group, "ids": ids, "created": created, "drafted": drafted, "depends_on": None}
            )

        slugs = [g["slug"] for g in groups if g["slug"]]
        for slug in sorted({s for s in slugs if slugs.count(s) > 1}):
            refusals.append(f"{slug}: two groups take this slug")
    110:**Issue fields**, only when `docs.project.fields` names some. Read the project doc
    193:change takes several seeds, `idea: [2026-10-24-4, 2026-11-12-2]`. When the seed or bug the change takes on has an `Issue:` line, show a `closes:` line with every
    194:number on it, bare: `Issue: #12, #15` becomes `closes: [12, 15]`. Those are the issues people
    314:If a seed or bug it takes has an `Issue:` line, add the `closes:` line Step 3 showed under

### Call 15

Command:
    ls tests plugins/factory/tests 2>/dev/null | head -80; grep -n "def test_.*pin\|getsource" tests/test_modules.py | head -20; grep -n "ENTRY_ID_RE\s*=" plugins/factory/scripts/factory.py scripts/sdlc.py
Exit: 0
Output:
    test_retro.py
    test_risk.py
    test_sdlc.py
    test_setup_lifecycle.py
    test_ship_ledger.py
    test_ship_marker.py
    test_ship_rounds.py
    test_skills.py
    test_suite_shape.py
    test_surface.py
    test_train.py
    test_update.py
    test_upstream.py
    test_windows.py
    test_work_folder.py
    train_driver.py
    uv_run.py
    905:def test_preview_cut_is_a_pinned_copy() -> None:
    plugins/factory/scripts/factory.py:7967:ENTRY_ID_RE = re.compile(r"^\d{4}-\d{2}-\d{2}-\d+$")
    scripts/sdlc.py:207:ENTRY_ID_RE = re.compile(r"^\d{4}-\d{2}-\d{2}-\d+$")

### Call 16

Command:
    sed -n 1,80p tests/test_factory_seed.py; grep -n "^def test" tests/test_factory_seed.py | head -50; sed -n 1,60p tests/test_next_up.py; grep -n "^def \|^def test" tests/test_next_up.py | head -30
Exit: 0
Output:
    86:def _status(root: Path, capsys, monkeypatch) -> str:
    93:def _close(root: Path, name: str, idea: str) -> None:
    110:def test_idea_entries_reads_after_lines(tmp_path: Path) -> None:
    126:def test_next_up_is_empty_without_registers(tmp_path: Path, capsys, monkeypatch) -> None:
    135:def test_each_register_alone_is_enough(tmp_path: Path) -> None:
    150:def test_next_up_skips_a_seed_an_open_change_builds(tmp_path: Path) -> None:
    174:def test_a_seed_waits_while_its_after_seed_is_open(tmp_path: Path) -> None:
    189:def test_a_mistyped_after_title_warns_and_is_never_next_in_series(tmp_path: Path) -> None:
    200:def test_a_seed_whose_after_seed_is_being_built_is_ready_but_not_yet_in_series(
    212:def test_next_up_orders_by_rule(tmp_path: Path) -> None:
    246:def test_milestones_put_forward_their_first_ready_seed_in_doc_order(
    272:def test_next_up_is_the_same_with_and_without_serves_lines(tmp_path: Path) -> None:
    283:def test_nits_of_cost_s_come_one_line_per_theme_oldest_first(tmp_path: Path) -> None:
    299:def test_status_prints_ten_then_counts_the_rest(tmp_path: Path, capsys, monkeypatch) -> None:
    314:def test_a_milestone_with_nothing_left_says_so(tmp_path: Path, capsys, monkeypatch) -> None:
    328:def test_next_up_walks_main_s_history_once(tmp_path: Path, monkeypatch) -> None:
    348:def test_after_lines_that_can_never_be_met_warn_and_never_fail_check(
    369:def test_a_loop_through_a_later_after_title_is_warned(tmp_path: Path) -> None:
    385:def _entry(day: str, title: str, tag: str = "idea", *lines: str) -> str:
    391:def test_priority_reads_high_med_low_and_reports_a_bad_word(tmp_path: Path) -> None:

### Call 17

Command:
    grep -rn "sdlc:intent" tests/*.py | grep -v "test_skills\|test_evals" | head -30; grep -n "HOME\|home" tests/conftest.py | head; sed -n 225,252p tests/test_factory_seed.py
Exit: 0
Output:
        """R2 (261, 285): each refusal exits 1, writes nothing, and names its way on: a group is
        refused whole."""
        root = _host(tmp_path, config)
        if case == "ignored":
            # A host that ignores the folder never tracked it: `check-ignore` reads the index.
            (root / ".gitignore").write_text(".claude/worktrees/\n.sdlc/work/\n", encoding="utf-8")
            _git(root, "rm", "-q", "--cached", ".sdlc/work/inbox.md")
            _git(root, "commit", "-qam", "ignore the work folder")
        where, seed = _refusal_case(root, case)
        git, files = _git_state(root), _tree(root)
        code, out = _run(capsys, factory.cmd_seed, where, seed)
        assert code == 1 and out["refusals"], out
        assert any(why in r for r in out["refusals"]), out["refusals"]
        if case in ("ignored", "batch", "batch-in-group"):
            assert any("yes, for the factory" in r for r in out["refusals"]), out["refusals"]
        assert _git_state(root) == git
        assert _tree(root) == files, "nothing written, the reports folder included"


    @needs_uv

### Call 18

Command:
    cat tests/conftest.py | head -80; sed -n 80,110p tests/test_next_up.py; sed -n 185,215p tests/test_inbox.py; sed -n 480,510p tests/test_next_up.py; sed -n 280,312p tests/test_next_up.py
Exit: 0
Output:
        items = _next(root)["items"]
        assert [i["title"] for i in items] == ["[robustness] 1 open, cost S", "[style] 2 open, cost S"]
        assert items[0]["command"] == "/sdlc:intent pay down the [robustness] nits"
        assert items[0]["age_days"] == 20


    @pytest.mark.portable
    def test_status_prints_ten_then_counts_the_rest(tmp_path: Path, capsys, monkeypatch) -> None:
        root = _repo(tmp_path)
        _ideas(root, *(_seed(f"2026-10-{n:02}", f"Seed number {n}") for n in range(1, 13)))
        out = _status(root, capsys, monkeypatch)
        section = out.split("■ Next up: 12\n", 1)[1].split("\n\n", 1)[0].splitlines()
        assert section[:2] == ["    Ready to build: 0", "    Needs a decision: 12"]
        assert section[2].startswith("      idea  Seed number 1  (")
        assert section[2].endswith("→ /sdlc:intent 2026-10-01-1")
        assert section[12] == "    (+2 more: status --all)"
        assert section[13] == "    Themes:"
        assert section[14].startswith("      (no theme)  12 (12 ideas), oldest ")
        # Before the nudges and the problems, after everything that was there already.
        assert out.index("■ Next up") < out.index("■ Problems")

### Call 19

Command:
    sed -n 80,135p tests/test_factory_seed.py; sed -n 185,222p tests/test_factory_seed.py; sed -n 291,325p tests/test_factory_seed.py; grep -n "^sdlc\|^def needs_uv\|^needs_uv\|^def _run\|^factory" -A3 tests/factory_helpers.py | head -30
Exit: 0
Output:
    @needs_uv
    def test_seed_runs_through_the_cli_for_one_id_or_several(tmp_path) -> None:
        """285 R1, R12: `factory.py seed` as the skill runs it, through `main()`, takes one id or a
    26:factory = _load("factory_under_test", ROOT / "plugins" / "factory" / "scripts" / "factory.py")
    27:sdlc = _load("sdlc_for_factory", ROOT / "scripts" / "sdlc.py")
    28-
    29-NAME = "008-reopen-drafts"
    30-INTENT = """\
    --
    82:def _run(capsys, fn, *args) -> tuple[int, dict]:
    83-    code = fn(*args)
    84-    return code, json.loads(capsys.readouterr().out)
    85-
    --
    268:needs_uv = pytest.mark.skipif(shutil.which("uv") is None, reason="needs uv, as the skills do")
    269-
    270-
    271-def _commit_on_main(root: Path, name: str, text: str) -> None:

### Call 20

Command:
    sed -n 60,80p tests/test_next_up.py; sed -n 383,392p tests/test_next_up.py; grep -n "^def _entry\|^def _inbox\|^def _repo" -A10 tests/test_inbox.py | head -40; grep -n "^def \|^import\|^from\|^sdlc" tests/test_inbox.py | head
Exit: 0
Output:
    118-    (root / ".sdlc" / "work" / "inbox.md").write_text(
    119-        "# Inbox\n\n" + "".join(entries), encoding="utf-8"
    120-    )
    121-
    122-
    123-def test_a_line_names_entries_by_quoted_title_or_bare_id() -> None:
    124-    assert sdlc.refs_in('"Keep drafts", 2026-10-01-2, 006') == ["Keep drafts", "2026-10-01-2"]
    125-    assert sdlc.refs_in("2026-10-01") == [], "a bare date is no id"
    126-
    127-
    4:from __future__ import annotations
    6:import importlib.util
    7:import json
    8:import subprocess
    9:from datetime import date
    10:from pathlib import Path
    12:import pytest
    17:def _load():
    24:sdlc = _load()
    34:def _work(tmp_path: Path, name: str, text: str = ENTRIES) -> Path:

### Call 21

Command:
    sed -n 20,30p tests/test_inbox.py; sed -n 20,27p tests/test_next_up.py; tail -30 tests/test_next_up.py
Exit: 0
Output:
        root = _repo(tmp_path)
        _ideas(
            root,
            _entry("2026-10-01", "Share drafts"),
            _entry("2026-10-02", "Sync drafts"),
            _entry("2026-10-04", "Rename drafts", "building"),
        )
        _write(
            root,
            ".sdlc/work/009-share/intent.md",
            "---\nid: 009\nslug: share\ntier: 1\nstage: build\ncreated: 2026-10-20\n"
            "updated: 2026-10-20\nidea: 2026-10-01-1\n---\n\n# 009 — share\n",
        )
        out = _status(root, capsys, monkeypatch)
        assert "    2 being built\n" in out
        monkeypatch.setattr("sys.argv", ["sdlc.py", "status", "--all"])
        sdlc.main()
        out = capsys.readouterr().out
        assert "      2026-10-01-1 Share drafts — 009-share\n" in out
        assert "      2026-10-04-1 Rename drafts — tagged [building]\n" in out

### Call 22

Command:
    python3 - <<'EOF'
    from pathlib import Path
    fix = '''

    @pytest.fixture(autouse=True)
    def factory_off(monkeypatch) -> None:
        """The factory held off, so a seed's command is intent's whatever this machine's own
        `~/.claude/settings.json` enables (284); a test that wants it on sets it again."""
        monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (False, None))
    '''
    for f, anchor in (("tests/test_next_up.py", "sdlc = _load()\nTODAY = date(2026, 10, 25)\n"),
                      ("tests/test_inbox.py", "sdlc = _load()\n")):
        p = Path(f); t = p.read_text()
        assert t.count(anchor) == 1
        p.write_text(t.replace(anchor, anchor + fix, 1))
    p = Path("tests/test_next_up.py")
    p.write_text(p.read_text() + '''

    # ---------------------------------------------------------------- 284: the command a seed names


    def _factory_on(monkeypatch) -> None:
        monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (True, "project"))


    @pytest.mark.portable
    def test_a_seed_names_build_with_the_factory_on(tmp_path: Path, monkeypatch) -> None:
        """284: with the factory enabled a seed's command is build's, which opens and builds it behind
        one question; with it off, intent's, never build's."""
        root = _repo(tmp_path)
        _ideas(root, _entry("2026-10-01", "Keep drafts"), _entry("2026-10-02", "A bug", "bug"))
        off = [i["command"] for i in _next(root)["items"]]
        assert off == ["/sdlc:intent 2026-10-02-1", "/sdlc:intent 2026-10-01-1"]
        _factory_on(monkeypatch)
        on = [i["command"] for i in _next(root)["items"]]
        assert on == ["/sdlc-factory:build 2026-10-02-1", "/sdlc-factory:build 2026-10-01-1"]


    @pytest.mark.portable
    def test_a_seed_neither_path_opens_names_its_fix(tmp_path: Path, monkeypatch) -> None:
        """284: an `Issue:` line that isn't `#N` is refused by intent and build alike, so the line
        names fixing the entry; an ignored `.sdlc/work/` names `/sdlc:setup`, nits included."""
        root = _repo(tmp_path)
        _ideas(
            root,
            _entry("2026-10-01", "Keep drafts", "idea", "Issue: soon"),
            _entry("2026-10-02", "Share drafts", "idea", "Issue: #12"),
            _nit("004-1", "docs", "2026-10-04"),
        )
        for on in (False, True):
            monkeypatch.setattr(sdlc, "factory_enabled", lambda home, on=on: (on, None))
            commands = {i["title"]: i["command"] for i in _next(root)["items"]}
            assert commands["Keep drafts"] == "fix 2026-10-01-1's Issue: line (#N) first"
            assert commands["Share drafts"].endswith(" 2026-10-02-1")
        monkeypatch.setattr(sdlc, "work_ignored", lambda home: True)
        items = _next(root)["items"]
        assert {i["command"] for i in items} == {"/sdlc:setup"}, items


    @pytest.mark.portable
    def test_status_all_names_build_for_a_theme_with_the_factory_on(
        tmp_path: Path, capsys, monkeypatch
    ) -> None:
        """284: a theme's ideas taken as one change are build's, through status's own printing."""
        root = _repo(tmp_path)
        _ideas(
            root,
            _entry("2026-10-01", "Share drafts", "idea", "Theme: drafts"),
            _entry("2026-10-02", "Sync drafts", "idea", "Theme: drafts"),
            _nit("004-1", "drafts", "2026-10-04"),
        )
        _factory_on(monkeypatch)
        monkeypatch.chdir(root)
        monkeypatch.setattr("sys.argv", ["sdlc.py", "status", "--all"])
        sdlc.main()
        out = capsys.readouterr().out
        assert "→ /sdlc-factory:build 2026-10-01-1 2026-10-02-1  (its ideas as one change)" in out
        assert "→ /sdlc-factory:build 2026-10-01-1\\n" in out
        assert "→ /sdlc:intent pay down the [drafts] nits" in out, "free words stay intent's"
    ''')
    EOF
    uv run --group dev pytest -q tests/test_next_up.py -k "factory_on or neither_path" 2>&1 | tail -15
Exit: 0
Output:
            )
            _factory_on(monkeypatch)
            monkeypatch.chdir(root)
            monkeypatch.setattr("sys.argv", ["sdlc.py", "status", "--all"])
            sdlc.main()
            out = capsys.readouterr().out
    >       assert "→ /sdlc-factory:build 2026-10-01-1 2026-10-02-1  (its ideas as one change)" in out
    E       AssertionError: assert '→ /sdlc-factory:build 2026-10-01-1 2026-10-02-1  (its ideas as one change)' in '<tmp>/pytest-of-<user>/pytest-2051/test_status_all_names_build_...ent 2026

    <path-to-clone>/.claude/worktrees/284-status-recommends-build/tests/test_next_up.py:858: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_next_up.py::test_a_seed_names_build_with_the_factory_on - A...
    FAILED tests/test_next_up.py::test_a_seed_neither_path_opens_names_its_fix - ...
    FAILED tests/test_next_up.py::test_status_all_names_build_for_a_theme_with_the_factory_on
    3 failed, 34 deselected in 14.06s

### Call 23

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py"); t = p.read_text()
    def rep(old, new):
        global t
        assert t.count(old) == 1, old
        t = t.replace(old, new)

    rep('''def next_up(home: Path, cfg: dict, open_changes: list[dict], today: date) -> dict:''',
    '''SETUP_COMMAND = "/sdlc:setup"


    def seed_command(rows: list[dict], factory: bool, ignored: bool | None) -> str:
        """The command that starts a change from `rows` (Next up's seed rows, each with its `id`,
        `title` and `issues`), as one change: `/sdlc-factory:build <id…>` when the factory is enabled
        and build's seed path takes them, else `/sdlc:intent <id…>`. A group neither path can open
        names its fix instead: `/sdlc:setup` while `.sdlc/work/` is ignored, and the entry to fix
        while its `Issue:` line isn't `#N`. This is a copy of `factory.py`'s `cmd_seed()` refusals
        that hang on a seed alone, pinned by `tests/test_factory_seed.py`; where it runs from, the
        main checkout on the base branch, is the person's to choose (284)."""
        if ignored:
            return SETUP_COMMAND
        bad = [r["id"] or r["title"] for r in rows if r.get("issues") is None]
        if bad:
            return f"fix {', '.join(bad)}'s Issue: line (#N) first"
        refs = " ".join(r["id"] or r["title"] for r in rows)
        if factory and all(r["id"] and ENTRY_ID_RE.match(r["id"]) for r in rows):
            return f"/sdlc-factory:build {refs}"
        return f"/sdlc:intent {refs}"


    def next_up(home: Path, cfg: dict, open_changes: list[dict], today: date) -> dict:''')

    rep('''    def seed(rule: str, label: str, e: dict) -> dict:
            return {"rule": rule, "label": label, "title": e["title"], "id": e["id"],
                    "kind": entry_kind(e), "theme": entry_theme(e), "issues": entry_issues(e),
                    "age_days": _age_days({"created": e["date"]}, today),
                    "command": f"/sdlc:intent {e['id'] or e['title']}"}  # fmt: skip
    ''', '''    # Whether build may be named, and whether nothing can open at all, read once (284).
        factory, ignored = factory_enabled(home)[0], work_ignored(home)

        def command(rows: list[dict]) -> str:
            return seed_command(rows, factory, ignored)

        def nits_command(theme: str) -> str:
            # Free words build can't take: intent's, unless nothing can open.
            return SETUP_COMMAND if ignored else f"/sdlc:intent pay down the [{theme}] nits"

        def seed(rule: str, label: str, e: dict) -> dict:
            row = {"rule": rule, "label": label, "title": e["title"], "id": e["id"],
                   "kind": entry_kind(e), "theme": entry_theme(e), "issues": entry_issues(e),
                   "age_days": _age_days({"created": e["date"]}, today)}  # fmt: skip
            return row | {"command": command([row])}
    ''')
    rep('''                              "command": f"/sdlc:intent pay down the [{theme}] nits"})  # fmt: skip''',
        '''                              "command": nits_command(theme)})  # fmt: skip''')
    rep('''    themes, grouped = _next_themes(items, every + pending, nits, today)''',
        '''    themes, grouped = _next_themes(items, every + pending, nits, today, command, nits_command)''')
    rep('''def _next_themes(
        items: list[dict], seeds: list[dict], nits: list[dict], today: date
    ) -> tuple[list[dict], list[dict]]:''', '''def _next_themes(
        items: list[dict],
        seeds: list[dict],
        nits: list[dict],
        today: date,
        command: Callable[[list[dict]], str],
        nits_command: Callable[[str], str],
    ) -> tuple[list[dict], list[dict]]:''')
    rep('''    it, for `status --all`, each theme's entries in rank order: its ranked seeds, then its nits."""''',
        '''    it, for `status --all`, each theme's entries in rank order: its ranked seeds, then its nits,
        with the command that takes a theme's ideas as one change, `command`'s for them (284)."""''')
    rep('''                  "command": f"/sdlc:intent pay down the [{n['theme']}] nits"}''',
        '''                  "command": nits_command(n["theme"])}''')
    rep('''        ids = [r["id"] for r in rows if r["kind"] == "idea" and r["id"]]
            command = f"/sdlc:intent {' '.join(ids)}" if name and len(ids) > 1 else None
            grouped.append({"theme": t["theme"], "items": rows, "command": command})''',
    '''        ideas = [r for r in rows if r["kind"] == "idea" and r["id"]]
            group = command(ideas) if name and len(ideas) > 1 else None
            grouped.append({"theme": t["theme"], "items": rows, "command": group})''')
    p.write_text(t)
    EOF
    grep -n "^from typing\|^from collections.abc\|Callable" scripts/sdlc.py | head -5
Exit: 0
Output:
    64:from collections.abc import Iterator
    8179:    command: Callable[[list[dict]], str],
    8180:    nits_command: Callable[[str], str],

### Call 24

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py"); t = p.read_text()
    t = t.replace("from collections.abc import Iterator\n", "from collections.abc import Callable, Iterator\n", 1)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_next_up.py tests/test_inbox.py 2>&1 | tail -5
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    ........................................................                 [100%]
    56 passed in 5.12s

### Call 25

Command:
    sed -n 1,30p tests/factory_helpers.py | grep -n "import\|_load"; sed -n 1139,1172p tests/test_factory_seed.py
Exit: 0
Output:
    SKILL = ROOT / "plugins" / "factory" / "skills" / "build" / "SKILL.md"
    RUN = 'uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/factory.py'


    def _bash_commands(text: str) -> list[tuple[int, str]]:
        """Each line of each ```bash block, with its offset in `text`."""
        found, at, inside = [], 0, False
        for line in text.splitlines(keepends=True):
            if line.strip().startswith("```"):
                inside = line.strip() == "```bash" if not inside else False
            elif inside:
                found.append((at, line.strip()))
            at += len(line)
        return found


    @pytest.mark.portable
    def test_build_skill_opens_a_seed_behind_its_one_wait() -> None:

### Call 26

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_factory_seed.py"); t = p.read_text()
    anchor = "\n\n# ---------------------------------------------------------------- R14, R16: the skill and docs\n"
    assert t.count(anchor) == 1
    new = '''


    def _status_commands(root: Path, monkeypatch) -> dict[str, str]:
        """Status's command for each seed row, by its id, with the factory enabled."""
        monkeypatch.setattr(sdlc, "factory_enabled", lambda home: (True, "project"))
        found = sdlc.next_up(root, sdlc.load_config(root)[0], [], date.today())["items"]
        return {i["id"]: i["command"] for i in found if i["kind"] != "nit"}


    @needs_uv
    def test_status_names_build_only_where_seed_takes_it(tmp_path, capsys, monkeypatch) -> None:
        """284: status's copy of build's refusals (`sdlc.seed_command()`) is pinned to `cmd_seed()`'s
        own: a seed or a group status names build for is one `seed` takes, and one it names a fix for
        is one `seed` refuses, so status never recommends a refusal."""
        root = _host(tmp_path)
        commands = _status_commands(root, monkeypatch)
        assert set(commands) == {IDEA, BUG, FILED, BAD_ISSUE}, commands
        rows = {i: {"id": i, "title": i, "issues": [] if i != BAD_ISSUE else None} for i in commands}
        for ids in ([IDEA, FILED], [BUG, IDEA], [IDEA, BAD_ISSUE]):
            commands[" ".join(ids)] = sdlc.seed_command([rows[i] for i in ids], True, False)
        for ids, command in commands.items():
            code, out = _run(capsys, factory.cmd_seed, root, ids.split())
            if command == f"/sdlc-factory:build {ids}":
                assert code == 0 and out["refusals"] == [], (ids, out)
                _run(capsys, factory.cmd_seed, root, ids.split()[0], True)
            else:
                assert command.startswith("fix ") and BAD_ISSUE in command, (ids, command)
                assert code == 1 and any("Issue:" in r for r in out["refusals"]), (ids, out)

        # A host that ignores the folder never tracked it: `check-ignore` reads the index.
        (root / ".gitignore").write_text(".claude/worktrees/\\n.sdlc/work/\\n", encoding="utf-8")
        _git(root, "rm", "-q", "--cached", ".sdlc/work/inbox.md")
        _git(root, "commit", "-qam", "ignore the work folder")
        assert set(_status_commands(root, monkeypatch).values()) == {"/sdlc:setup"}
        code, out = _run(capsys, factory.cmd_seed, root, IDEA)
        assert code == 1 and any("ignored" in r for r in out["refusals"]), out
    '''
    t = t.replace(anchor, new + anchor)
    p.write_text(t)
    EOF
    uv run --group dev pytest -q tests/test_factory_seed.py -k status_names_build 2>&1 | tail -15
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    .                                                                        [100%]
    1 passed, 52 deselected in 6.03s

### Call 27

Command:
    cp scripts/sdlc.py /tmp/sdlc284.bak && python3 -c "
    from pathlib import Path
    p=Path('scripts/sdlc.py');t=p.read_text()
    t=t.replace('    bad = [r[\"id\"] or r[\"title\"] for r in rows if r.get(\"issues\") is None]','    bad = []',1)
    p.write_text(t)" && uv run --group dev pytest -q tests/test_factory_seed.py -k status_names_build 2>&1 | tail -4; cp /tmp/sdlc284.bak scripts/sdlc.py && git diff --stat
Exit: 0
Output:
    tests/test_factory_seed.py:1174: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_factory_seed.py::test_status_names_build_only_where_seed_takes_it
    1 failed, 52 deselected in 1.43s
     scripts/sdlc.py            | 64 +++++++++++++++++++++++++++++++++---------
     tests/test_factory_seed.py | 37 ++++++++++++++++++++++++
     tests/test_inbox.py        |  7 +++++
     tests/test_next_up.py      | 70 ++++++++++++++++++++++++++++++++++++++++++++++
     4 files changed, 165 insertions(+), 13 deletions(-)

### Call 28

Command:
    sed -n 1,40p tests/test_skills.py | grep -n "ROOT\|SKILLS\|^def\|import"; grep -n "^def test" tests/test_skills.py | tail -5
Exit: 0
Output:
    10:import importlib.util
    11:import json
    12:import re
    13:import subprocess
    14:from pathlib import Path
    16:import frontmatter
    17:import pytest
    19:ROOT = Path(__file__).resolve().parents[1]
    20:FACTORY = ROOT / "plugins" / "factory"
    22:PLUGINS = {"sdlc": ROOT, "sdlc-factory": FACTORY}
    24:SKILLS = sorted((ROOT / "skills").glob("*/SKILL.md")) + sorted(
    29:def _plugin(skill: Path) -> str:
    33:def _id(skill: Path) -> str:
    37:BY_ID = {_id(s): s for s in SKILLS}
    40:def _side_files(skill: Path) -> list[Path]:
    2589:def test_autopilot_single_quotes_the_goal() -> None:
    2601:def test_ship_conflict_says_edits_outside_the_list_are_named() -> None:
    2616:def test_ship_marks_every_step() -> None:
    2634:def test_the_build_report_names_land_before_ship() -> None:
    2653:def test_no_factory_hand_off_says_ready_to_ship() -> None:

### Call 29

Command:
    cat >> tests/test_skills.py <<'EOF'


    @pytest.mark.portable
    @pytest.mark.parametrize("name", ["status", "idea", "bug", "triage"])
    def test_no_skill_names_intent_as_the_only_way_from_a_seed(name) -> None:
        """284: status names the command that starts a seed, build's with the factory on, so the skills
        that hand off from one defer to it, never to `/sdlc:intent <id>` alone."""
        text = (ROOT / "skills" / name / "SKILL.md").read_text(encoding="utf-8")
        assert "/sdlc:intent <id>" not in text, name
        assert "the command `status` names" in text, name
    EOF
    uv run --group dev pytest -q tests/test_skills.py -k only_way_from_a_seed 2>&1 | tail -3
Exit: 0
Output:
    FAILED tests/test_skills.py::test_no_skill_names_intent_as_the_only_way_from_a_seed[bug]
    FAILED tests/test_skills.py::test_no_skill_names_intent_as_the_only_way_from_a_seed[triage]
    4 failed, 509 deselected in 0.33s

### Call 30

Command:
    sed -n 18,24p skills/idea/SKILL.md; sed -n 188,198p skills/idea/SKILL.md; sed -n 20,26p skills/bug/SKILL.md; sed -n 255,265p skills/bug/SKILL.md; sed -n 226,236p skills/triage/SKILL.md
Exit: 0
Output:
    Give the commit, the entry's id and severity, and the next action: `/sdlc:intent <id>` when the
    human wants it fixed now, or nothing, and `/sdlc:status` puts it forward by severity.

    ## Out of scope

    - Fixing the bug, or opening the change that does: that's `/sdlc:intent <id>`.
    - Ideas: `/sdlc:idea` files them. Nits: ship writes those.
    - Pushing. Only `/sdlc:publish`, and close and release when `git.push` names them, push.
    Give the commit, each issue's verdict, and anything `mark-triaged` or `sync` listed as failed with
    the command to rerun. Name each dangling issue that is waiting on the push, which `/sdlc:publish` or
    close will do, and, with `dangling_unread`, that no dangling issue was offered, and why. Then the
    next action: `/sdlc:intent <id>` for an entry the human wants built now, or nothing, and
    `/sdlc:status` puts the new entries forward with the rest.

    ## Out of scope

    - Fixing anything, or opening the change that does: that's `/sdlc:intent <id>`.
    - Closing an issue an entry or a change records: it closes when its change lands, after ship asks.
    - Pushing. Only `/sdlc:publish`, and close and release when `git.push` names them, push.

### Call 31

Command:
    grep -ln "sdlc-factory:build" skills/*/SKILL.md; grep -n "sdlc-factory" tests/test_skills.py | head
Exit: 0
Output:
    skills/intent/SKILL.md
    4:root, and the optional `sdlc-factory`, under `plugins/factory/`. Two skills can share a folder name
    22:PLUGINS = {"sdlc": ROOT, "sdlc-factory": FACTORY}
    23:SCRIPTS = {"sdlc": "sdlc.py", "sdlc-factory": "factory.py"}
    30:    return "sdlc-factory" if skill.is_relative_to(FACTORY) else "sdlc"
    81:    "sdlc-factory:spec",
    82:    "sdlc-factory:build",
    83:    "sdlc-factory:eval",
    84:    "sdlc-factory:review",
    85:    "sdlc-factory:land",
    86:    "sdlc-factory:decide",

### Call 32

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(f, pairs):
        p = Path(f); t = p.read_text()
        for old, new in pairs:
            assert t.count(old) == 1, (f, old)
            t = t.replace(old, new)
        p.write_text(t)

    WAY = ("the command `status` names for it, which starts the change that builds it "
           "(`/sdlc-factory:build` with the factory enabled, `/sdlc:intent` otherwise)")
    edit("skills/idea/SKILL.md", [
     ("not for building the idea (/sdlc:intent <id> opens the change)",
      "not for building the idea (the command status names opens the change that builds it)"),
     ("so `/sdlc:status` can put it forward and\n`/sdlc:intent <id>` can open the change that builds it.",
      "so `/sdlc:status` can put it forward with\nthe command `status` names, which opens the change that builds it."),
     ("next action: `/sdlc:intent <id>` when the human wants it\nbuilt now,",
      f"next action: {WAY}, when the human wants it\nbuilt now,"),
     ("- Building the idea, or opening the change that does: that's `/sdlc:intent <id>`.",
      "- Building the idea, or opening the change that builds it: that's the command `status` names."),
    ])
    edit("skills/bug/SKILL.md", [
     ("not for fixing the bug (/sdlc:intent <id> opens the change that does)",
      "not for fixing the bug (the command status names opens the change that builds it)"),
     ("the fix is a change,\nopened with `/sdlc:intent <id>`, which links it with `fixes:`.",
      "the fix is a change,\nopened with the command `status` names, which links it with `fixes:`."),
     ("next action: `/sdlc:intent <id>` when the\nhuman wants it fixed now,",
      f"next action: {WAY}, when the\nhuman wants it fixed now,"),
     ("- Fixing the bug, or opening the change that does: that's `/sdlc:intent <id>`.",
      "- Fixing the bug, or opening the change that builds it: that's the command `status` names."),
    ])
    edit("skills/triage/SKILL.md", [
     ("not for fixing anything (/sdlc:intent <id> opens the change)",
      "not for fixing anything (the command status names opens the change that builds it)"),
     ("next action: `/sdlc:intent <id>` for an entry the human wants built now,",
      f"next action: {WAY}, for an entry the human wants built now,"),
     ("- Fixing anything, or opening the change that does: that's `/sdlc:intent <id>`.",
      "- Fixing anything, or opening the change that builds it: that's the command `status` names."),
    ])
    edit("skills/status/SKILL.md", [
     ("and hands off to /sdlc:intent, /sdlc:spec, plan mode or /sdlc:ship.",
      "and hands off to the change that builds a seed (/sdlc-factory:build with the factory enabled, else /sdlc:intent), /sdlc:spec, plan mode or /sdlc:ship."),
     ("`[theme]` when it has one, and the command that starts it, `/sdlc:intent <id>` with the entry's id;\n"
      "`status --all` lists every candidate, grouped by theme, and under a theme holding two or more ideas\n"
      "the command that takes them all as one change (`/sdlc:intent <id> <id>`).",
      "`[theme]` when it has one, and the command that starts it: `/sdlc-factory:build` with the entry's\n"
      "id when the factory is enabled, which opens and builds it behind one question, else `/sdlc:intent`\n"
      "with it; a seed neither can open names its fix instead (`/sdlc:setup`, or the entry's `Issue:`\n"
      "line to fix). `status --all` lists every candidate, grouped by theme, and under a theme holding two\n"
      "or more ideas the command that takes them all as one change. Recommend the command `status` names,\n"
      "as printed, never one you choose."),
     ("With none of these, recommend `/sdlc:intent`.",
      "With none of these, recommend `/sdlc:intent`, which starts a change from the person's own words."),
    ])
    EOF
    uv run --group dev pytest -q tests/test_skills.py 2>&1 | tail -3
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_status_reads_next_up_s_two_groups - assert ...
    1 failed, 512 passed in 1.63s

### Call 33

Command:
    grep -n "def test_status_reads_next_up_s_two_groups" -A20 tests/test_skills.py
Exit: 0
Output:
    762-    """062 R8: status recommends what's ready before a seed no one ranked, and never decides for
    763-    the person whether a seed is worth building."""
    764-    text = " ".join((ROOT / "skills" / "status" / "SKILL.md").read_text(encoding="utf-8").split())
    765-    assert "**`Ready to build`**" in text and "**`Needs a decision`**" in text
    766-    assert "the person's call, never yours" in text
    767-    assert "9. The first `Ready to build` line, else the first `Needs a decision` line" in text
    768-    assert "(`/sdlc:intent <id> <id>`)" in text
    769-
    770-
    771-def test_intent_asks_what_a_change_reworks_and_writes_it() -> None:
    772-    """R7: rework is what people declare, so intent asks when the problem traces back, inside the
    773-    interview (no new stop), and writes the line with the other frontmatter lines."""
    774-    steps = _steps("intent")
    775-    assert "When the problem traces to an earlier change" in steps["1"]
    776-    assert "`reworks: [041]`" in steps["1"]
    777-    assert "`reworks:` line" in steps["3"] and "`reworks:` line under `depends_on:`" in steps["5"]
    778-
    779-
    780-@pytest.mark.parametrize("skill", SKILLS, ids=_id)
    781-def test_no_skill_reads_the_file_pairs_rework_left_behind(skill: Path) -> None:

### Call 34

Command:
    sed -n 225,235p skills/triage/SKILL.md; grep -n "^description" skills/idea/SKILL.md skills/bug/SKILL.md skills/triage/SKILL.md | cut -c1-80
Exit: 0
Output:
    Give the commit, each issue's verdict, and anything `mark-triaged` or `sync` listed as failed with
    the command to rerun. Name each dangling issue that is waiting on the push, which `/sdlc:publish` or
    close will do, and, with `dangling_unread`, that no dangling issue was offered, and why. Then the
    next action: the command `status` names for it, which starts the change that builds it (`/sdlc-factory:build` with the factory enabled, `/sdlc:intent` otherwise), for an entry the human wants built now, or nothing, and
    `/sdlc:status` puts the new entries forward with the rest.

    ## Out of scope

    - Fixing anything, or opening the change that builds it: that's the command `status` names.
    - Closing an issue an entry or a change records: it closes when its change lands, after ship asks.
    skills/idea/SKILL.md:3:description: File an idea in .sdlc/work/inbox.md, or edit
    skills/bug/SKILL.md:3:description: File a bug in .sdlc/work/inbox.md, or retire
    skills/triage/SKILL.md:3:description: Triage the GitHub issues people filed — re

### Call 35

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(f, old, new):
        p = Path(f); t = p.read_text(); assert t.count(old) == 1, f; p.write_text(t.replace(old, new))
    W = "the command `status` names for it, which starts the change that builds it (`/sdlc-factory:build` with the factory enabled, `/sdlc:intent` otherwise)"
    edit("skills/triage/SKILL.md",
     f"Then the\nnext action: {W}, for an entry the human wants built now, or nothing, and\n`/sdlc:status` puts the new entries forward with the rest.",
     "Then the\nnext action: the command `status` names for an entry the human wants built now, which starts\nthe change that builds it (`/sdlc-factory:build` with the factory enabled, `/sdlc:intent`\notherwise), or nothing, and `/sdlc:status` puts the new entries forward with the rest.")
    edit("skills/idea/SKILL.md",
     f"next action: {W}, when the human wants it\nbuilt now, or nothing, and `/sdlc:status` puts it forward.",
     "next action: the command `status` names for it when the human\nwants it built now, which starts the change that builds it (`/sdlc-factory:build` with the factory\nenabled, `/sdlc:intent` otherwise), or nothing, and `/sdlc:status` puts it forward.")
    p = Path("skills/bug/SKILL.md"); t = p.read_text()
    i = t.index(f"next action: {W}"); print(repr(t[i-80:i+300]))
    EOF
Exit: 0
Output:
    "s filed in the\nregister.\n\nGive the commit, the entry's id and severity, and the next action: the command `status` names for it, which starts the change that builds it (`/sdlc-factory:build` with the factory enabled, `/sdlc:intent` other

### Call 36

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("skills/bug/SKILL.md"); t = p.read_text()
    old = "next action: the command `status` names for it, which starts the change that builds it (`/sdlc-factory:build` with the factory enabled, `/sdlc:intent` otherwise), when the\nhuman wants it fixed now, or nothing, and `/sdlc:status` puts it forward by severity."
    new = "next action: the command `status`\nnames for it when the human wants it fixed now, which starts the change that builds it\n(`/sdlc-factory:build` with the factory enabled, `/sdlc:intent` otherwise), or nothing, and\n`/sdlc:status` puts it forward by severity."
    assert t.count(old) == 1; p.write_text(t.replace(old, new))
    EOF
    grep -n "sdlc-factory:build" skills/{idea,bug,triage,status}/SKILL.md | cut -c1-140; uv run --group dev pytest -q tests/test_skills.py 2>&1 | tail -2
Exit: 0
Output:
    skills/idea/SKILL.md:192:wants it built now, which starts the change that builds it (`/sdlc-factory:build` with the factory
    skills/bug/SKILL.md:260:(`/sdlc-factory:build` with the factory enabled, `/sdlc:intent` otherwise), or nothing, and
    skills/triage/SKILL.md:230:the change that builds it (`/sdlc-factory:build` with the factory enabled, `/sdlc:intent`
    skills/status/SKILL.md:3:description: Report the current state of this repo's change pipeline (.sdlc/work/ — what's open, at what stage, wha
    skills/status/SKILL.md:75:`[theme]` when it has one, and the command that starts it: `/sdlc-factory:build` with the entry's
    .........                                                                [100%]
    513 passed in 2.43s

### Call 37

Command:
    python3 - <<'EOF'
    from pathlib import Path
    def edit(f, old, new):
        p = Path(f); t = p.read_text(); assert t.count(old) == 1, (f, old); p.write_text(t.replace(old, new))
    edit("README.md",
     "checkout and `/sdlc:intent <id>` can start from one; give one",
     "checkout and the command status names starts a change from one (`/sdlc-factory:build <id>` with\nthe factory enabled, else `/sdlc:intent <id>`); give one")
    edit("docs/REFERENCE.md",
     "Each line's command is `/sdlc:intent <id>`. A seed",
     "Each line's command is the one that starts it: `/sdlc-factory:build <id>` when the factory is\nenabled (`factory_enabled()`, the settings files alone), which opens and builds it behind one\nquestion, else `/sdlc:intent <id>`; a seed neither can open names its fix instead, `/sdlc:setup`\nwhile `.sdlc/work/` is ignored and the entry to fix while its `Issue:` line isn't `#N`, and a\nnits line stays `/sdlc:intent pay down the [<theme>] nits`. A seed")
    edit("docs/REFERENCE.md",
     "`status --all` lists every candidate, grouped by theme, with\n`/sdlc:intent <id> <id> …` under a theme holding two or more ideas:",
     "`status --all` lists every candidate, grouped by theme, with\n`/sdlc:intent <id> <id> …` (or `/sdlc-factory:build <id> <id> …`, by the same rule) under a theme\nholding two or more ideas:")
    edit("docs/PROCESS.md",
     'seeds --> next["the next /sdlc:intent"]',
     'seeds --> next["the next /sdlc:intent, or /sdlc-factory:build with the factory on"]')
    EOF
    git diff docs/REFERENCE.md | head -40; uv run --group dev pytest -q tests/test_feature_map.py tests/test_nothing_local.py 2>&1 | tail -2
Exit: 0
Output:
    +plugin in another repo, never naming which; `/sdlc:intent` proposes it as the change's `origin:`. Each line's command is the one that starts it: `/sdlc-factory:build <id>` when the factory is
    +enabled (`factory_enabled()`, the settings files alone), which opens and builds it behind one
    +question, else `/sdlc:intent <id>`; a seed neither can open names its fix instead, `/sdlc:setup`
    +while `.sdlc/work/` is ignored and the entry to fix while its `Issue:` line isn't `#N`, and a
    +nits line stays `/sdlc:intent pay down the [<theme>] nits`. A seed
     being built is never listed: one an open change names on its `idea:` or `fixes:` line, which is
     all intent writes for it (the register is never edited on the change's branch, so an inbox commit
     on the base branch never conflicts with it), or one carrying the `[building]` tag older versions
    @@ -670,7 +674,8 @@ An entry with no `Priority:` line, or `med`, ranks as it would with none. The fi
     decision**, the seeds no one has ranked, with its `Priority: low` ones counted; status prints them
     under those two headers, ready first. Ten are shown across both, each with
     its `[theme]`, then a count, and `status --all` lists every candidate, grouped by theme, with
    -`/sdlc:intent <id> <id> …` under a theme holding two or more ideas: one change that takes them all
    +`/sdlc:intent <id> <id> …` (or `/sdlc-factory:build <id> <id> …`, by the same rule) under a theme
    +holding two or more ideas: one change that takes them all
     writes every id on its `idea:` line, `idea: [2026-10-24-4, 2026-11-12-2]`, and ship deletes each.
     Several changes open from one run as a batch, its groups separated by `;`, each `<id> … as <slug>
     tier <1|2>`, with `after <slug>` for one that waits on another group and `— <words>` for the
    ..................                                                       [100%]
    18 passed in 1.82s

### Call 38

Command:
    sed -n 174,197p README.md
Exit: 0
Output:
      changes you build by hand: every change starts with `/sdlc:intent`, and the command you run
      next decides how it's built. You can mix them in one project, and switch partway through:

      | Step | By hand | With the factory |
      |---|---|---|
      | Spec (Tier 2) | `/sdlc:spec` | drafted inside `/sdlc-factory:build`, approved at its WAIT |
      | Plan and build | plan mode, then you | `/sdlc-factory:build` |
      | Ship and close | `/sdlc:ship`, `/sdlc:close` | `/sdlc-factory:land`, or `/sdlc:ship` and `/sdlc:close` |

      Write the spec yourself and hand the build to the factory (it starts from `stage: design`), or
      have the factory build a change and ship it yourself (`/sdlc:ship` shows the agents' verdicts
      beside its own review). Each change keeps its own worktree, so factory and hand-built changes
      run side by side, numbered from the same sequence (the tracker's issues, or the local counter).
      Each is measured by how it was actually built (`Sdlc-Mode: factory` or `manual` on its `Close`
      commit), so retrospectives can set the two ways side by side.

      With the factory enabled for the repo, `/sdlc:intent`'s question offers both ways as its yes:
      `yes, by hand` (plan mode for a Tier 1, `/sdlc:spec` for a Tier 2, the session moving into the
      change's worktree) or `yes, for the factory`, which creates the same change but starts no plan
      mode and leaves the session in the main checkout, ready for `/sdlc-factory:build NNN`.

### Call 39

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("README.md"); t = p.read_text()
    old = "mode and leaves the session in the main checkout, ready for `/sdlc-factory:build NNN`."
    new = old + " A seed in\n  the register skips that step: `/sdlc-factory:build <id>` opens and builds it behind one question,\n  and `/sdlc:status` names that command for a seed whenever the factory is enabled."
    assert t.count(old) == 1; p.write_text(t.replace(old, new))
    EOF
    uv run --group dev ruff check scripts/sdlc.py tests/test_next_up.py tests/test_inbox.py tests/test_factory_seed.py tests/test_skills.py && uv run --group dev ruff format --check scripts/sdlc.py tests/test_next_up.py tests/test_inbox.py tests/test_factory_seed.py tests/test_skills.py
Exit: 1
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    unformatted: File would be reformatted
        --> tests/test_factory_seed.py:1152:1
         |
    1151 |
         -
    1152 | def _status_commands(root: Path, monkeypatch) -> dict[str, str]:
         |

    unformatted: File would be reformatted
      --> tests/test_inbox.py:33:1
       |
    32 |
    33 +
    34 | ENTRIES = (
       |

    2 files would be reformatted, 3 files already formatted

### Call 40

Command:
    uv run --group dev ruff format tests/test_factory_seed.py tests/test_inbox.py 2>&1 | tail -1 && git diff --stat
Exit: 0
Output:
    2 files reformatted
     README.md                  |  7 +++--
     docs/PROCESS.md            |  2 +-
     docs/REFERENCE.md          |  9 ++++--
     scripts/sdlc.py            | 64 +++++++++++++++++++++++++++++++++---------
     skills/bug/SKILL.md        | 12 ++++----
     skills/idea/SKILL.md       | 13 +++++----
     skills/status/SKILL.md     | 13 +++++----
     skills/triage/SKILL.md     |  9 +++---
     tests/test_factory_seed.py | 36 ++++++++++++++++++++++++
     tests/test_inbox.py        |  8 ++++++
     tests/test_next_up.py      | 70 ++++++++++++++++++++++++++++++++++++++++++++++
     tests/test_skills.py       | 12 +++++++-
     12 files changed, 216 insertions(+), 39 deletions(-)
    [This command modified 1 file you've previously read: tests/test_inbox.py. Call Read before editing.]

### Call 41

Command:
    grep -rn "Each line's command\|the next /sdlc:intent\|can start from one\|opens the change)" tests/ | head
Exit: 0
Output:
    (Bash completed with no output)

### Call 42

Command:
    uv run --group dev pytest -q -n auto tests/test_next_up.py tests/test_inbox.py tests/test_factory_seed.py tests/test_skills.py tests/test_feature_map.py tests/test_defaults.py tests/test_modules.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [  8%]
    ........................................................................ [ 17%]
    ........................................................................ [ 26%]
    ........................................................................ [ 34%]
    ........................................................................ [ 43%]
    ........................................................................ [ 52%]
    ........................................................................ [ 61%]
    ........................................................................ [ 69%]
    ........................................................................ [ 78%]
    ........................................................................ [ 87%]
    ........................................................................ [ 96%]
    ................................                                         [100%]
    824 passed in 33.33s

### Call 43

Command:
    uv run --group dev ruff check scripts/sdlc.py tests/test_next_up.py tests/test_inbox.py tests/test_factory_seed.py tests/test_skills.py && uv run --group dev ruff format --check scripts/sdlc.py tests/test_next_up.py tests/test_inbox.py tests/test_factory_seed.py tests/test_skills.py
Exit: 0
Output:
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    All checks passed!
    warning: `VIRTUAL_ENV=<home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305` does not match the project environment path `.venv` and will be ignored; use `--active` to target the active environment instead
    5 files already formatted

