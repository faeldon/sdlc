# Evidence: build/round-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 89026e3e-656b-4159-8d45-02e2edc2139a
Task: build

### Call 1

Command:
    ls .sdlc/work/341-retro-intent-titles && cat .sdlc/work/341-retro-intent-titles/*.md && git status --short && git log --oneline -3
Exit: 0
Output:
    - **A `TEMPLATE_READS` entry.** See Contracts touched.

    ## Verification

    Commands that run unattended:

    - `./check.sh` passes: ruff, format, the whole pytest suite including R1–R13's tests, and `claude plugin validate --strict`.
    - `uv run --group dev pytest tests/test_retro.py tests/test_next_up.py tests/test_skills.py tests/test_defaults.py -q -n auto` is green.
    - `uv run --quiet --script scripts/sdlc.py drift` reports nothing for this repo.
    - `uv run --quiet --script scripts/sdlc.py retro --json` on the main checkout (whose last retrospective's doc has no section) shows `follow_through.intents: null` and one intent line in `missing`. The `## Value` text says `intents unread`.

    Checks only you can run:

    - Run `/sdlc:retro` once after this lands. Approve a draft with one proposed title and check that the `Retrospective` commit's direction doc holds `- I1. …` under `## Proposed intents`. Then open it with `/sdlc:intent I1` and check that the
    - `sdlc.py run-cases` for the retro and intent skills' cases, if you want the paid check on their wording.

    ?? .sdlc/work/341-retro-intent-titles/
    6e470b1a Close 339-tests-pruned-1-14
    35ebb7ac The slow and drifted tests are pruned again
    1336e984 Close 338-holding-module

### Call 2

Command:
    wc -l scripts/retro.py scripts/sdlc.py && grep -n "ITEM_RE\|ITEM_KINDS\|def doc_items\|def direction_items\|def direction_open\|def _uncited\|NO_INTENTS\|def _follow_through\|def _milestone_follow\|def _followed\|def _direction_text\|def frontmatter_list\|def load_change\|def _change_record\|def dropped_changes\|TITLE_ID_RE\|next_ids\|intent titles" scripts/*.py
Exit: 0
Output:
    scripts/sdlc.py:1342:def frontmatter_list(text: str, key: str) -> list[str] | None:
    scripts/sdlc.py:1394:        m = None if fenced else OPEN_ITEM_RE.match(line)
    scripts/sdlc.py:7242:        "issue_title": TITLE_ID_RE.sub("", rec["title"]) or None,
    scripts/sdlc.py:7368:TITLE_ID_RE = re.compile(r"^\d{3,}\s*[—–-]\s*")
    scripts/sdlc.py:7488:def _change_record(name: str, text: str | None, sha: str, closed: bool, read: bool = True) -> dict:
    scripts/sdlc.py:7518:            rec["title"] = TITLE_ID_RE.sub("", line[2:].strip())
    scripts/sdlc.py:7577:def dropped_changes(home: Path, since: str | None, trunk: str | None) -> list[dict]:
    scripts/sdlc.py:8592:ITEM_RE = re.compile(
    scripts/sdlc.py:8597:ITEM_KINDS = {
    scripts/sdlc.py:8623:def direction_items(text: str) -> dict:
    scripts/sdlc.py:8636:def doc_items(text: str, kinds: str) -> dict:
    scripts/sdlc.py:8653:        m = ITEM_RE.match(line.rstrip())
    scripts/sdlc.py:8657:            kind, mark, belongs = ITEM_KINDS[letter]
    scripts/sdlc.py:8732:        "next_ids": {k: f"{k}{n + 1}" for k, n in highest.items()},
    scripts/sdlc.py:8830:def _direction_text(home: Path, cfg: dict) -> str:
    scripts/sdlc.py:8835:def direction_open(home: Path, cfg: dict) -> dict:
    scripts/sdlc.py:9404:# (`NIT_SECTIONS`, `TAKEN_RE`, `LIST_ITEM_RE`, `taken_lines()`, its `_section()` as
    scripts/sdlc.py:9409:LIST_ITEM_RE = re.compile(r"^\s+(?:[-*+]|\d+\.)\s")
    scripts/sdlc.py:9415:    starts a list item, `LIST_ITEM_RE`: a sub-bullet naming a nit to say it's left out)."""
    scripts/sdlc.py:9421:        elif inside and line[:1].isspace() and line.strip() and not LIST_ITEM_RE.match(line):

### Call 3

Command:
    sed -n 8580,8900p scripts/sdlc.py
Exit: 0
Output:
    def _seed_state(entry: dict, open_titles: set[str], building: set[str]) -> str:
        """`building` (tagged so, or named by an open change's `idea:`), `waiting` (a seed its
        `After:` names is still open), or `ready`."""
        if is_building(entry) or entry["title"] in building:
            return "building"
        if any(t in open_titles for t in entry["after"]):
            return "waiting"
        return "ready"


    def _after_loops(waiting: dict[str, list[str]]) -> list[list[str]]:
        """Each set of waiting seeds that wait on each other, through any of their `After:` titles,
        once, in the order first met, each set in register order."""

        def reach(start: str) -> set[str]:
            found: set[str] = set()
            stack = [start]
            while stack:
                for t in waiting[stack.pop()]:
                    if t in waiting and t not in found:

### Call 4

Command:
    sed -n 300,380p scripts/retro.py && sed -n 530,720p scripts/retro.py
Exit: 0
Output:
        # A key holds no `=`, so each word splits one way: no backtracking on `a=b=c` words.
        return re.sub(r"(\s+[^\s=]+=\S*)+$", "", text.removeprefix("none:")).strip()


    # Why a closed change has no lead time, by the word close left in `Sdlc-Coverage` (`_lead_why()`).
    LEAD_MISSING = {
        "lead=none": "no opened: line",
        "lead=bad-opened": "opened: unreadable",
        "lead=failed": "timing failed",
    }


    def _lead_why(c: dict) -> str:
        """Why a closed change has no `Sdlc-Lead`, from what its `Close` commit carries alone."""
        m = c.get("metrics")
        if not m:
            return "not measured at close"
        words = str(m.get("coverage") or "").split()
        return next((why for w, why in LEAD_MISSING.items() if w in words),
                    "closed before lead time was recorded")  # fmt: skip

### Call 5

Command:
    sed -n 2015,2050p scripts/retro.py && grep -n "carry it, or strike\|def cmd_retro_commit" scripts/*.py
Exit: 0
Output:
            done = {kind: k["done"] + k["dropped"] for kind, k in kinds.items() if k}
            parts = [
                f"{kind} {done[kind]} of {k['n']}" if k else f"{kind} unread"
                for kind, k in kinds.items()
            ]
            share = f" ({_pct(ft['share'])})" if ft["share"] is not None else ""
            kept = f"{sum(done.values())} of {ft['n']} done or dropped{share}"
            unmeasured = f"; {ft['unmeasured']} milestones not scored" if ft["unmeasured"] else ""
            ft_text = (
                f"Follow-through on the retrospective of {ft['since']}: {kept}, "
                f"{' and '.join(parts)}{unmeasured}; intent titles aren't recorded."
            )
        return f"{mix_text}\n\n{ttu_text}\n\n{ft_text}"


    # `by_way()`'s ways as the report's columns name them.
    WAY_NAMES = {"factory": "Factory", "manual": "By hand", "unknown": "Unknown"}

    scripts/retro.py:5312:def cmd_retro_commit(root: Path, today: date | None = None) -> int:
    scripts/retro.py:5388:                    f"{item['id']} was open and the new {key} doc drops it: carry it, or strike "

### Call 6

Command:
    sed -n 5312,5432p scripts/retro.py
Exit: 0
Output:
        report["paths"] = changed
        for args in (["add", "--", *changed], ["commit", "-q", "-m", report["commit"], "--", *changed]):
            made = subprocess.run(
                ["git", "-C", str(home), *args], capture_output=True, encoding="utf-8",
                env=sdlc.git_env(),
            )  # fmt: skip
            if made.returncode != 0:
                refusals.append(f"git {args[0]} failed: {made.stderr.strip()}")
                path.unlink(missing_ok=True)
                return emit(1)
        report["done"].append("commit")
        report["sha"] = sdlc._git(home, "rev-parse", "--short", "HEAD")
        # Only once the commit holds the report: a failed git step above leaves it for a rerun.
        if answers is not None:
            (home / draft_at).unlink(missing_ok=True)
            report["done"].append("draft removed")
        if experience is not None:
            (home / felt_at).unlink(missing_ok=True)
            report["done"].append("experience draft removed")
        return emit(0)

### Call 7

Command:
    sed -n 1125,1200p scripts/sdlc.py && sed -n 7488,7620p scripts/sdlc.py
Exit: 0
Output:
                    _git(home, "show", "-s", "--format=%B", drop_sha)
                )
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

### Call 8

Command:
    sed -n 1200,1240p scripts/sdlc.py && sed -n 1342,1370p scripts/sdlc.py && cat templates/direction.md && ls skills/retro skills/intent
Exit: 0
Output:
    `Groups:` line naming the changes (NNN) and inbox entries (by id, or "their title" for one from
    before ids) it groups, and a `Serves:` line naming the goal it reaches (and so its outcomes) or the
    outcomes themselves. In the order they should land.>

    ## Next major release

    <What the next release that changes what its users do would contain, and why it is major (see the
    `impact:` table in the process doc). "None planned" is an answer.>

    ## Dropped findings

    <Each finding this retrospective decided not to act on, with its reason: a finding dismissed
    without one is one nobody can check later.>
    skills/intent:
    batch.md
    SKILL.md

    skills/retro:
    insights.md
    SKILL.md

### Call 9

Command:
    wc -l skills/retro/SKILL.md skills/intent/SKILL.md && grep -n "^#\|[Ii]ntent title\|Intent\b\|next_ids\|re-rank" skills/retro/SKILL.md
Exit: 0
Output:
    195:  `next_ids`), and `outcomes`: for each open one, the changes closed since `since` that serve it
    209:## Step 1 — Read what sets the lens
    228:## Step 2 — Five passes
    334:   `- O<n>. **<name>.** …` numbered from `product.next_ids`, or give the reason it isn't an aim
    369:   numbered from `next_ids`. Each goal ends with the outcomes it answers to, `(O1, O3)`. Each
    375:   Last, **re-rank the register** for that direction, from `entries`, so status's Next up starts
    385:   wanted is not re-ranked: name it as a retire candidate, for the person to retire with
    389:## Step 3 — Give each finding a disposition
    399:- **Intent**: a proposed title for `/sdlc:intent`, for one that needs a decision now. Don't open it:
    409:## Step 4 — Draft and show it
    421:struck with its status, new ones numbered from `product.next_ids` with a short bold name
    424:as an intent title. Show each doc's changes, followed by the intent titles, and list the status
    425:changes first: they are the decisions this approval makes. Then the re-rank, as a table of the
    431:## Step 5 — WAIT for explicit approval
    439:re-rank changes any line, add it after the seeds: `…append these <N> seeds to .sdlc/work/inbox.md,
    465:## Step 6 — Write and record it
    478:## Speed
    509:## Step 7 — Report and stop
    513:proposed intent titles with `run /sdlc:intent to open it`. Name each
    521:## Out of scope

### Call 10

Command:
    sed -n 150,205p skills/retro/SKILL.md && sed -n 360,531p skills/retro/SKILL.md
Exit: 0
Output:
    theme lines set, whether a rating was recorded (and the rating, or that none was given), and the
    proposed intent titles with `run /sdlc:intent to open it`. Name each
    retire candidate with `/sdlc:idea <id>`, for the person to retire, or not, one at a time. With no product doc, end with: `No product doc,
    so no product pass: run /sdlc:setup product to add one.` When `tests.times.state` isn't `ok`, end
    with: `No test times, so the pruning pass rests on history alone: set retro.test_times to run it
    on run times too.` When `hosts.read.unlisted` is above 0, end with: `<n> installed repo(s) not
    in your host list: run sdlc.py hosts in a terminal to see them and add or exclude each.` Then
    stop.

    ## Out of scope

    - Editing code, skills, the process doc, the policy doc, the review doc or `.sdlc/config.toml`:
      that's a change, through `/sdlc:intent`.
    - Editing the product doc's users, problem, measures or bets: only its outcome lines.
    - Quoting evidence output into the direction doc, the product doc or `.sdlc/work/inbox.md`: findings
      are written in this skill's own words, and a line of evidence goes in only when the human
      approves that line at the WAIT. Evidence can hold what a host's users did. The same holds for
      `hosts`: its figures are cited in this skill's words, never a host named.
    - Editing or deleting a test: the pruning pass is a seed, and pruning is a later change.
    - Opening intents, cutting releases, pushing anything.

### Call 11

Command:
    grep -n "follow_through\|follow-through\|Follow-through" skills/retro/SKILL.md skills/retro/insights.md agents/insight.md docs/REFERENCE.md docs/RETRO-SCORECARD.md | head -30; sed -n 1,120p skills/intent/SKILL.md
Exit: 0
Output:
    and interview only about what it leaves open. A `tier:` line in a brief is a proposal for Step 2,
    not a decision, and the approval in Step 4 is unchanged — a brief answers questions, it doesn't approve
    anything.

    The sections are the intent template's (`templates["intent.md"]` in `config`). When its `source` is
    `host`, read it: the repo's own prompts say what it wants in each section.

    - **Problem** — what's wrong today, concretely. Which file, which component, which result nobody
      trusted. If this came from an incident or a surprise, get the specifics: what, when, how much.
    - **Outcome** — what's true when it's done, stated so it could be checked: a test that passes, a
      command whose output changes, a figure that matches.
    - **Affected** — which part of the repo, and **what reads it**. Something with users is a different
      change from something with none; ask who or what is downstream, because that is what decides the
      tier as often as the size of the diff does. Ask too whether it waits on another open change
      (`status` lists them): each one goes on the frontmatter's `depends_on:` line by id,
      `depends_on: [003]`, and a tracker that links issues shows it as blocked by that one. When the
      problem traces to an earlier change, its code or its design, ask which: each one goes on a
      `reworks:` line by id, `reworks: [041]`, the rework `/sdlc:retro` counts. A change that only
      builds on another reworks nothing; ask only when the human's account points back at one.
    - **Constraints** — what must not break. The policy doc's invariants are the first place to look.

### Call 12

Command:
    sed -n 120,379p skills/intent/SKILL.md
Exit: 0
Output:
    - **Tier 1**, answered `yes, without plan mode` (offered only without the factory) → "start it in
      plan mode when you're ready; save the approved plan as `plan.md` if it's more than a couple of
      files."
    - **Tier 2**, answered `yes` or `yes, by hand` → "run `/sdlc:spec` next."
    - **Either tier**, answered `yes, for the factory` → the session stays where it is, and the change
      stays at `stage: plan`, where the factory starts it: "run `/sdlc-factory:build NNN` from the main
      checkout, or hand it to the supervisor already running there. Its builder plans a Tier 1; its
      spec-writer drafts a Tier 2's spec, which its own question approves."

    Do **not** continue into Stage 2 or 3 in this same turn beyond entering plan mode, which writes
    nothing and approves nothing. Do not start editing code. This skill's job ends here.

    ## Out of scope

    - Writing `spec.md` or `plan.md` — that's `/sdlc:spec` and plan mode.
    - Running anything against the system the repo builds, or touching its code. This skill creates one
      folder in `.sdlc/work/`, one worktree and its branch, and nothing else.
    - Committing. `/sdlc:ship` does that, at Stage 5, with the change's folder in the same commit.
    - Deciding the change is a good idea. The human is the product owner; this skill records their
      judgment, it doesn't second-guess it beyond the one push-back in Step 1.

### Call 13

Command:
    grep -n "def test.*follow\|intent titles\|NO_INTENTS\|def test_direction_items\|def test.*retro_commit.*drop\|carry it, or strike" tests/*.py | head -40; grep -n "def test.*direction_open\|direction_open" tests/test_next_up.py | head
Exit: 0
Output:
    tests/test_indicators.py:481:def test_loads_follows_a_helper_the_test_imports() -> None:
    tests/test_round_tests.py:164:def test_a_caller_past_caller_depth_is_not_followed(repo) -> None:
    tests/test_round_tests.py:181:def test_a_hub_reached_is_taken_but_not_followed(repo) -> None:
    tests/test_round_tests.py:195:def test_a_definition_read_by_exactly_hub_readers_is_followed(repo) -> None:
    tests/test_round_tests.py:310:def test_a_test_that_runs_a_script_whole_follows_every_script(repo) -> None:
    tests/test_round_tests.py:501:def test_only_a_test_starting_a_script_follows_every_script(repo) -> None:
    tests/test_retro.py:1156:def test_a_milestone_whose_bug_was_fixed_follows_through_as_done(tmp_path: Path) -> None:
    tests/test_retro.py:1198:def test_retro_commit_refuses_a_doc_that_drops_an_open_id(tmp_path, capsys, new, refused) -> None:
    tests/test_retro.py:1327:def test_retro_reads_rework_within_each_change_apart_from_follow_up_rework(tmp_path) -> None:
    tests/test_retro.py:1849:def test_drift_follows_the_hosts_test_paths(tmp_path: Path) -> None:
    tests/test_retro.py:2272:def test_retro_commit_refuses_a_product_doc_that_drops_an_open_outcome(tmp_path, capsys) -> None:
    tests/test_retro.py:2362:def test_retro_names_the_skill_an_after_gate_stop_followed(tmp_path: Path) -> None:
    tests/test_retro.py:3095:def test_follow_through_scores_the_last_retrospective_s_seeds(tmp_path: Path) -> None:
    tests/test_retro.py:3127:    assert any("intent titles" in m for m in ft["missing"])
    tests/test_retro.py:3187:def test_follow_through_scores_the_milestones_open_at_the_last_retrospective(tmp_path) -> None:
    tests/test_retro.py:3264:def test_a_milestone_whose_grouped_seeds_were_retired_follows_through_as_dropped(tmp_path) -> None:
    tests/test_retro.py:3280:def test_without_an_earlier_retrospective_follow_through_is_unmeasured_not_zero(tmp_path) -> None:
    tests/test_retro.py:3313:        "of 1 and milestones 0 of 1; intent titles aren't recorded." in window
    tests/test_sdlc.py:1600:def test_base_follows_a_trunk_that_isnt_main(tmp_path: Path, capsys) -> None:
    tests/test_surface.py:260:def test_the_scan_follows_what_a_command_reads_by_name() -> None:

### Call 14

Command:
    sed -n 3040,3330p tests/test_retro.py
Exit: 0
Output:
        )
        assert (
            "Follow-through on the retrospective of 2026-10-01: 1 of 2 done or dropped (50%), seeds 1 "
            "of 1 and milestones 0 of 1; intent titles aren't recorded." in window
        )
        # Nit 2026-11-19-17: the sentence's figures are `retro`'s own.
        ft = _retro(root)["follow_through"]
        seeds, milestones = ft["seeds"], ft["milestones"]
        assert (ft["since"], ft["n"], ft["share"]) == ("2026-10-01", 2, 0.5)
        assert (seeds["n"], seeds["done"] + seeds["dropped"]) == (1, 1)
        assert (milestones["n"], milestones["done"] + milestones["dropped"]) == (1, 0)


    def test_without_a_value_band_the_window_is_as_before() -> None:
        process = _views([])
        text = sdlc.retro.render_report("{{window}}", {"process": process})
        assert "Work mix" not in text and "Time to users" not in text


    # ---------------------------------------------------------------- how often the factory asked (169)

### Call 15

Command:
    grep -n "^def _close\|^def _repo\|^def _retro\b\|^def _retro(\|^def _filed\|^def _intent" tests/test_retro.py; sed -n "$(grep -n '^def _close' tests/test_retro.py | cut -d: -f1),+60p" tests/test_retro.py; sed -n 1170,1240p tests/test_retro.py
Exit: 0
Output:
    def _due(root: Path, config: str = "") -> dict:
        if config:
            (root / ".sdlc").mkdir(exist_ok=True)
            (root / ".sdlc" / "config.toml").write_text(config, encoding="utf-8")
        return sdlc.retro_due(root, sdlc.load_config(root)[0])


    def _tag(root: Path, version: str) -> None:
        _git(root, "commit", "-q", "--allow-empty", "-m", f"Release {version}")
        _git(root, "tag", "-a", f"v{version}", "-m", f"v{version}")


    def test_one_release_is_not_due_and_two_are(tmp_path: Path) -> None:
        root = _repo(tmp_path)
        _tag(root, "0.1.0")
        assert _due(root) == {"due": False, "why": [], "releases": ["v0.1.0"]}
        _tag(root, "0.2.0")
        due = _due(root)

### Call 16

Command:
    grep -rn "direction_items\|doc_items(\|\"GM\"\|'GM'\|direction_open" --include=*.py scripts plugins tests | grep -v "^tests/test_retro.py:.*_retro(root)" | head -40
Exit: 0
Output:
    scripts/sdlc.py:8636:def doc_items(text: str, kinds: str) -> dict:
    scripts/sdlc.py:8835:def direction_open(home: Path, cfg: dict) -> dict:
    scripts/sdlc.py:8840:    doc = direction_items(_direction_text(home, cfg))
    scripts/sdlc.py:8961:    doc = direction_items(_direction_text(home, cfg))
    scripts/sdlc.py:12288:                          "direction": direction_open(home, cfg),
    tests/test_inbox.py:155:    m1 = sdlc.direction_items(doc)["items"][0]
    tests/test_retro.py:899:    out = sdlc.direction_items(_template_example())
    tests/test_retro.py:916:    assert sdlc.direction_items(text)["items"] == []
    tests/test_retro.py:945:    out = sdlc.direction_items(DOC)
    tests/test_retro.py:966:    out = sdlc.direction_items(f"## Goals\n\n{line}\n")
    tests/test_retro.py:971:    assert sdlc.direction_items("# Direction\n\n## Goals\n\nShip releases.\n")["items"] == []
    tests/test_retro.py:972:    assert sdlc.direction_items("# Direction\n\n## Goals\n\nShip releases.\n")["problems"] == []
    tests/test_retro.py:997:    by = {i["id"]: i for i in sdlc.direction_items(doc)["items"]}
    tests/test_retro.py:1020:    by = {i["id"]: i for i in sdlc.direction_items(doc)["items"]}
    tests/test_retro.py:1040:    assert sdlc.direction_items(doc)["problems"] == []
    tests/test_retro.py:1292:    out = sdlc.direction_items("## Milestones\n\n- M1. A milestone as a bullet\n\n### G1. A goal\n")
    tests/test_retro.py:1299:    (item,) = sdlc.direction_items("- G1. Done: nothing yet, Revised → M2: maybe\n")["items"]
    tests/test_retro.py:1482:        (sdlc.direction_items, "- O1. An outcome\n", "outcomes belong in the product doc"),
    tests/test_retro.py:3255:    items = sdlc.direction_items(RETIRED_DIRECTION)["items"]
    tests/test_next_up.py:551:        root, sdlc.direction_items((root / ".sdlc/DIRECTION.md").read_text())["items"], [], "main"

### Call 17

Command:
    sed -n 890,920p tests/test_retro.py; sed -n 1475,1495p tests/test_retro.py; sed -n 3945,3990p scripts/retro.py; sed -n 8955,8975p scripts/sdlc.py; grep -n "def test" tests/test_next_up.py | head -60
Exit: 0
Output:
    558:def test_themes_count_every_open_entry_by_kind_best_ranked_first(
    587:def test_status_all_lists_every_candidate_once_by_theme(
    612:def test_open_change_shows_when_it_was_last_touched(tmp_path: Path, capsys, monkeypatch) -> None:
    632:def test_a_folder_in_the_main_checkout_is_touched_only_by_its_own_files(
    658:def test_a_stopped_factory_run_is_marked_on_its_status_line(
    702:def test_status_points_at_the_themes_pass_from_five_themeless(
    728:def test_inbox_commit_records_a_themes_pass_as_one_update(tmp_path: Path, capsys) -> None:
    753:def test_next_up_lists_what_open_changes_build(tmp_path: Path) -> None:
    777:def test_status_counts_and_lists_what_is_being_built(tmp_path: Path, capsys, monkeypatch) -> None:
    810:def test_a_seed_names_build_with_the_factory_on(tmp_path: Path, monkeypatch) -> None:
    823:def test_a_seed_neither_path_opens_names_its_fix(tmp_path: Path, monkeypatch) -> None:
    844:def test_status_all_names_build_for_a_theme_with_the_factory_on(
    883:def test_a_seed_another_draft_holds_names_its_draft(tmp_path: Path, monkeypatch) -> None:
    912:def test_a_themes_group_takes_its_bugs_and_nits(tmp_path: Path, monkeypatch) -> None:
    938:def test_a_themes_group_leaves_out_what_is_taken(tmp_path: Path, monkeypatch) -> None:
    969:def test_a_nit_on_a_dropped_changes_line_stays_in_its_group(tmp_path: Path, monkeypatch) -> None:
    996:def test_a_seeds_standing_names_each_after_seed_and_its_change(tmp_path: Path) -> None:
    1042:def test_an_after_seed_held_only_by_a_dropped_change_still_waits(tmp_path: Path) -> None:
    1064:def test_an_opened_and_held_seed_is_building_not_waiting(tmp_path: Path) -> None:
    1081:def test_status_json_carries_each_seeds_standing(tmp_path: Path, capsys, monkeypatch) -> None:

### Call 18

Command:
    sed -n 1,118p tests/test_next_up.py | head -120; sed -n 281,292p tests/test_next_up.py; grep -rn "direction_open\|\"intents\"\|goals" plugins/factory/scripts/*.py | head -20
Exit: 0
Output:
        assert [i["rule"] for i in before["items"]] == ["milestone", "idea"]


    def test_nits_of_cost_s_come_one_line_per_theme_oldest_first(tmp_path: Path) -> None:
    plugins/factory/scripts/autopilot.py:376:    empty = {"goals": [], "milestones": [], "problems": []}
    plugins/factory/scripts/autopilot.py:427:        found = next((i for i in [*direction["goals"], *direction["milestones"]]
    plugins/factory/scripts/autopilot.py:451:    milestones and goals with a candidate in scope, then the next themes."""
    plugins/factory/scripts/autopilot.py:454:    for item in [*direction["milestones"], *direction["goals"]]:
    plugins/factory/scripts/autopilot.py:505:    """Up to three of `ranked`'s goals, other than `chosen`, each its `arg`, `source`, `title`
    plugins/factory/scripts/autopilot.py:1005:    """The goal as the brief and the summary say it, or that a run begun before goals has none."""
    plugins/factory/scripts/autopilot.py:1007:        return ["Goal: none (begun before goals)"]
    plugins/factory/scripts/autopilot.py:1068:    gives the open outcomes and goals its `serves:` is kept to (`intent_serves()`); its `origin:`
    plugins/factory/scripts/autopilot.py:1113:                           direction.get("outcomes"), direction.get("goals") or [])  # fmt: skip
    plugins/factory/scripts/autopilot.py:1149:    goal: dict | None, written: str, outcomes: list[str] | None, goals: list[dict]
    plugins/factory/scripts/autopilot.py:1152:    goal id read through the direction's open `goals`), else the intent-writer's own `written`
    plugins/factory/scripts/autopilot.py:1158:    by_goal = {g.get("id"): g.get("serves") or [] for g in goals}
    plugins/factory/scripts/autopilot.py:1211:    # The product doc's open outcomes and the direction's goals, read once for the wave (253).
    plugins/factory/scripts/autopilot.py:1648:    a shipped seed leaving. None for a run begun before goals, which never counted it."""
    plugins/factory/scripts/autopilot.py:1715:        lines.append("- The register wasn't counted: this run began before goals.")
    plugins/factory/scripts/factory.py:7515:        target = run / "intents" / f"{seed}.md"

### Call 19

Command:
    grep -rn "\"origin\"\|'origin'\|INTENT_KEYS\|FRONTMATTER_KEYS\|KNOWN_KEYS" scripts/sdlc.py | head; grep -n "origin:" docs/REFERENCE.md docs/FEATURES.md | head; sed -n 1455,1470p docs/REFERENCE.md; sed -n 85,96p docs/RETRO-SCORECARD.md
Exit: 0
Output:
    (an `inbox-commit` subject since says `Retire` with its id), `carried` (still in the register) or
    `vanished` (gone with neither); and the milestones open in its direction doc, `done` when struck
    Done or when every change and seed they group has closed, shipped or been dropped with at least
    one closed or shipped, `dropped` when struck Dropped or Revised or when every row they group was
    dropped, `vanished` when gone from the doc, unmeasured when a grouped change is
    unknown, and `carried` otherwise. `share` is done and dropped over the `n` scored. `missing` names
    each source that couldn't be read, and always the intent titles a retrospective proposes, which
    nothing records; with no earlier retrospective `since`, `share`, `seeds` and `milestones` are null.

      apart.

    ### Last retro's follow-through
    - **What:** of the seeds, milestones and intents the last retrospective proposed, the share now
      done or dropped, against carried or vanished.
    - **Why:** a retrospective whose recommendations don't happen is cost without value.
    - **Where:** `direction.milestones`, the register, the last report.
    - **Status:** not captured: intents, since nothing records the titles a retrospective proposes.
      Seeds and milestones are: `follow_through`'s verdicts and share.

    ## Pillar 1: Speed. Are we shipping new capability quickly?

### Call 20

Command:
    grep -n "frontmatter\|reworks\|def test" tests/test_feature_map.py | head -40; grep -n "reworks:\|\`fixes:\`\|follow_through\|follow-through" docs/FEATURES.md | head
Exit: 0
Output:
    79:def test_every_fixed_term_has_an_entry() -> None:
    89:def test_the_feature_map_points_at_real_things() -> None:
    110:def test_the_process_map_holds_every_stage_skill_and_wait() -> None:
    126:def test_the_maps_cite_no_change_and_hold_no_html(path: Path) -> None:
    141:def test_every_ship_pass_and_the_docs_list_have_an_entry() -> None:
    150:def test_every_vocabulary_term_has_an_entry() -> None:
    279:def test_no_doc_uses_a_retired_phrasing(tmp_path: Path) -> None:
    313:def test_no_file_names_a_retired_name(tmp_path: Path) -> None:
    334:def test_agents_md_fits_100_columns() -> None:
    198:- **`Sdlc-Fixes`**: each bug a change's `fixes:` names, with its severity, when it was reported and the change that introduced it. Specified: `scripts/closing.py`. Depends on: `seed`.

### Call 21

Command:
    sed -n 60,110p tests/test_feature_map.py; sed -n 150,175p tests/test_feature_map.py; grep -n "follow\|direction doc\|\`G1\|goal" docs/FEATURES.md | head
Exit: 0
Output:
    RETIRED_PHRASINGS = (
        (r"\bverifier\b", "arbiter"),
        (r"\bhuman gates?\b", "approval"),
        (r"\bWAIT gates?\b", "approval"),
        (r"\bapproval gates?\b", "approval"),
        (r"\bgates? at (a|the|every|each) (WAIT|stage)\b", "approval"),
        (r"\bgated (skill|span)s?\b", "a skill with a WAIT, the WAIT's span"),
        (r"\bslower (check|gate)\b", "slow gate"),
        (r"\baccepted as shown\b", "approved"),
        (r"\byes accepts\b", "approved"),
        (r"\b(the|its|a change's|the change's|own) checks\b", "acceptance checks, or acceptance"),
    )
    # A name the code no longer answers to, matched in code and prose alike.
    RETIRED_NAMES = (
        r"sdlc\.py['\"]?\s+check\b",
    67:- **`direction`**: the doc of goals, milestones and the next major release that the retro keeps. Specified: `templates/direction.md`. Depends on: `outcome`.
    68:- **`outcome`**: a line of the product doc saying what users get, which goals and changes cite and the retro scores. Specified: `defaults/PRODUCT.md`. Depends on: nothing.
    89:- **`/sdlc:retro`**: runs the retrospective's passes over history and commits the direction doc, the register and its report. Specified: `skills/retro/SKILL.md`. Depends on: `retro`, `surface`.
    99:- **`/sdlc-factory:autopilot`**: runs the factory from seed to landing while the person is away, behind one approval of the run's goal (from the direction doc, a register theme, or the person's own) and bounds: it plans the register's se
    171:- **`direction doc`**: the goals, milestones and next major release the retro keeps. Specified: `templates/direction.md`. Depends on: `direction`.

### Call 22

Command:
    awk 'NR>=8955 && NR<=9200 && /doc\[|kind|items\]/ {print NR": "$0}' scripts/sdlc.py; grep -n "direction\[\|\[\"direction\"\]\|items\"\]" scripts/retro.py | head -30
Exit: 0
Output:
    9101:             home, doc["items"], open_names, cfg["git"]["base"], history()
    9125:         {"id": e["id"], "title": e["title"], "kind": entry_kind(e), "change": holder[e["title"]]}
    9174:     entries counted by kind, its oldest's age and its best-ranked line in `items`, ordered by that
    9185:     def add(theme: str | None, kind: str, raised: str, at: int | None) -> dict:
    9188:         t["counts"][kind] = t["counts"].get(kind, 0) + 1
    9196:         add(entry_theme(e), entry_kind(e), e["date"], rank.get(e["id"]))
    320:    open_ids = [i["id"] for i in doc["items"] if i["status"] == "open"]
    321:    struck = {i["id"] for i in doc["items"] if i["status"] != "open"}
    339:        "items": doc["items"],
    347:        "uncited": _uncited(direction["items"], doc["items"]),
    600:    rel = cfg["docs"]["direction"]
    606:        i for i in sdlc.direction_items(text)["items"]
    609:    now = {i["id"]: i for i in sdlc.direction_items(sdlc._direction_text(home, cfg))["items"]}
    2491:        keys = [i for i in shown["items"] if i["kind"] == "key"]
    2500:        named = ", ".join(f"{i['kind']} {i['name']}" for i in retire["items"]) or "none"
    2861:        measured = sum(1 for r in surface["items"] if r["state"] in ("used", "unused"))
    3954:    direction["milestones"] = sdlc._milestone_verdicts(home, direction["items"], open_names, trunk)
    5324:        cfg["docs"]["direction"],
    5384:        kept = {i["id"] for i in new["items"]}
    5385:        for item in committed["items"]:

### Call 23

Command:
    grep -n "\"goal\"\|'goal'\|\"milestone\"" scripts/retro.py scripts/sdlc.py scripts/board.py | head -20
Exit: 0
Output:
    scripts/retro.py:361:    goals = {i["id"]: i for i in items if i["kind"] == "goal"}
    scripts/retro.py:607:        if i["kind"] == "milestone" and i["status"] == "open"
    scripts/sdlc.py:403:PROJECT_FIELDS = ("milestone", "project", "assignees")
    scripts/sdlc.py:404:SINGLE_FIELDS = ("milestone",)
    scripts/sdlc.py:8598:    "G": ("goal", "- ", "the direction doc"),
    scripts/sdlc.py:8599:    "M": ("milestone", "### ", "the direction doc"),
    scripts/sdlc.py:8685:            if kind == "goal":
    scripts/sdlc.py:8688:            goal = (item, item["title"]) if kind == "goal" and not struck else None
    scripts/sdlc.py:8699:            current = item if kind == "milestone" else None
    scripts/sdlc.py:8785:    wanted = [i for i in items if i["kind"] == "milestone" and i["status"] == "open"]
    scripts/sdlc.py:8847:        if item["kind"] == "milestone":
    scripts/sdlc.py:8862:    ("milestone", "each open milestone's first grouped seed that is ready, in the doc's order"),
    scripts/sdlc.py:8871:READY_RULES = ("priority", "bug", "milestone", "series", "nits")
    scripts/sdlc.py:8991:    milestones = [i for i in doc["items"] if i["kind"] == "milestone" and i["status"] == "open"]
    scripts/sdlc.py:9060:        elif rule == "milestone":

### Call 24

Command:
    sed -n 330,357p tests/test_next_up.py; grep -n "status\", \"--json\"\|--json" tests/test_next_up.py | head -5; sed -n 1081,1110p tests/test_next_up.py; grep -n "^def _uncited\|_uncited" tests/*.py | head -3
Exit: 0
Output:
            _entry("2026-10-01", "Reopen drafts"),
            _after("2026-10-02", "Share drafts", "Reopen drafts"),
            _entry("2026-10-03", "Sync drafts"),
        )
        _write(
            root,
            ".sdlc/work/009-reopen/intent.md",
            "---\nid: 009\nslug: reopen\ntier: 1\nstage: build\ncreated: 2026-10-20\n"
            "updated: 2026-10-20\nidea: 2026-10-01-1\n---\n\n# 009 — reopen\n",
        )
        monkeypatch.chdir(root)
        monkeypatch.setattr("sys.argv", ["sdlc.py", "status", "--json"])
        sdlc.main()
        data = json.loads(capsys.readouterr().out)["next_up"]
        assert set(data) == {"items", "warnings", "seeds"}
        assert data["seeds"]["2026-10-02-1"]["depends_on"] == ["009"]
        a = sdlc.analyze(root)
        want = sdlc.next_up(root, sdlc.load_config(root)[0], a["open"], date.fromisoformat(a["today"]))
        assert json.dumps(data["items"]) == json.dumps(want["items"])
    tests/test_retro.py:1043:def test_retro_commit_takes_an_uncited_goal(tmp_path: Path, capsys) -> None:

### Call 25

Command:
    grep -n "^retro = \|^    retro = \|retro = _load\|def __getattr__\|\"retro\"" scripts/sdlc.py | head
Exit: 0
Output:
    141:    "uninstall", "context", "unreleased", "release", "publish", "retro", "retro-commit", "board",
    327:    "retro": {
    731:    if cfg["retro"]["evidence"] and product is None:
    772:        "retro": cfg["retro"],
    8386:retro = _load_retro()
    8470:    "retro",
    9251:    threshold = cfg["retro"]["after_releases"]
    10903:    evidence = cfg["retro"]["evidence"]

### Call 26

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_direction_items_read_proposed_intents tests/test_next_up.py::test_proposed_intents_leave_goals_and_milestones_alone 2>&1 | tail -15
Exit: 0
Output:
                return opened, uncited, _next(root)

            _write(root, ".sdlc/DIRECTION.md", base)
            before = seen()
            _write(root, ".sdlc/DIRECTION.md", base + "\n" + intents)
            after = seen()
    >       assert before[0]["intents"] == []
                   ^^^^^^^^^^^^^^^^^^^^
    E       KeyError: 'intents'

    tests/test_next_up.py:320: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_retro.py::test_direction_items_read_proposed_intents - Asse...
    FAILED tests/test_next_up.py::test_proposed_intents_leave_goals_and_milestones_alone
    2 failed in 1.54s

### Call 27

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    s = p.read_text()
    old_re = '''ITEM_RE = re.compile(
        r"^(?P<mark>- |### )(?P<struck>~~)?(?P<id>[GMO]\\d+)\\. (?P<title>.+?)(?:~~)?"
        r"(?:\\s+(?P<status>Done|Dropped|Revised)(?: → (?P<successor>[GMO]\\d+))?:\\s*(?P<reason>.*))?$"
    )'''
    assert old_re in s
    s = s.replace(old_re, old_re.replace("[GMO]", "[GMOI]"))
    old = '''    "O": ("outcome", "- ", "the product doc"),
    }'''
    assert old in s
    s = s.replace(old, '''    "O": ("outcome", "- ", "the product doc"),
        "I": ("intent", "- ", "the direction doc"),
    }''')
    old = '''# A goal is `- G1. …` and a milestone `### M1. …`, in the direction doc; an outcome is `- O1. …`,
    # in the product doc.'''
    assert old in s
    s = s.replace(old, '''# A goal is `- G1. …`, a milestone `### M1. …` and a proposed intent `- I1. …` (a title a
    # retrospective proposed for `/sdlc:intent`), in the direction doc; an outcome is `- O1. …`,
    # in the product doc.''')
    old = '''def direction_items(text: str) -> dict:
        """The goals and milestones a direction doc holds, by id, with each one's status and what a
        milestone groups. What's wrong with them is under `problems`, never raised: a doc with no ids
        at all (one written before ids existed, or by hand) is simply empty."""
        return doc_items(text, "GM")'''
    assert old in s
    s = s.replace(old, '''def direction_items(text: str) -> dict:
        """The goals, milestones and proposed intents a direction doc holds, by id, with each one's
        status and what a milestone groups. What's wrong with them is under `problems`, never raised:
        a doc with no ids at all (one written before ids existed, or by hand) is simply empty."""
        return doc_items(text, "GMI")''')
    s = s.replace('''    """The ids of `kinds` (of `G`, `M`, `O`) a doc holds''', '''    """The ids of `kinds` (of `G`, `M`, `O`, `I`) a doc holds''')
    old = '''    """The direction doc's open goals and milestones, for the factory's autopilot (231 R1): each
        one's `id`, `name`, `title` and `serves`, and a milestone's `seeds`, the register ids its
        `Groups:` line names that are still open in the register (`ref_matches()`), in its order; and
        the doc's `problems`. A struck item is never listed; with no doc, every list is empty."""
        doc = direction_items(_direction_text(home, cfg))
        entries = [e for e in inbox_entries(home) if not is_nit(e) and e.get("id")]
        out: dict[str, list] = {"goals": [], "milestones": [], "problems": list(doc["problems"])}
        for item in doc["items"]:
            if item["status"] != "open":
                continue
            row = {k: item[k] for k in ("id", "name", "title", "serves")}
            if item["kind"] == "milestone":'''
    assert old in s
    s = s.replace(old, '''    """The direction doc's open goals and milestones, for the factory's autopilot (231 R1): each
        one's `id`, `name`, `title` and `serves`, and a milestone's `seeds`, the register ids its
        `Groups:` line names that are still open in the register (`ref_matches()`), in its order; and
        the doc's `problems`. Its open proposed intents apart, under `intents`, each `{id, title}`,
        for `/sdlc:intent I<n>` (341 R2). A struck item is never listed; with no doc, every list is
        empty."""
        doc = direction_items(_direction_text(home, cfg))
        entries = [e for e in inbox_entries(home) if not is_nit(e) and e.get("id")]
        out: dict[str, list] = {"goals": [], "milestones": [], "intents": [],
                                "problems": list(doc["problems"])}  # fmt: skip
        for item in doc["items"]:
            if item["status"] != "open":
                continue
            if item["kind"] == "intent":
                out["intents"].append({"id": item["id"], "title": item["title"]})
                continue
            row = {k: item[k] for k in ("id", "name", "title", "serves")}
            if item["kind"] == "milestone":''')
    p.write_text(s)

    p = Path("scripts/retro.py")
    s = p.read_text()
    old = '''    goals = {i["id"]: i for i in items if i["kind"] == "goal"}
        rows = []
        for item in items:
            if item["status"] != "open":
                continue'''
    assert old in s
    s = s.replace(old, '''    goals = {i["id"]: i for i in items if i["kind"] == "goal"}
        rows = []
        for item in items:
            # A proposed intent cites nothing: the change that opens it does (341 R2).
            if item["status"] != "open" or item["kind"] == "intent":
                continue''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_retro.py::test_direction_items_read_proposed_intents tests/test_next_up.py::test_proposed_intents_leave_goals_and_milestones_alone 2>&1 | tail -15
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed in 0.90s

### Call 28

Command:
    uv run --group dev pytest -q tests/test_retro.py -k test_retro_commit_refuses_dropping_an_open_proposed_intent 2>&1 | tail -5
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_retro.py::test_retro_commit_refuses_dropping_an_open_proposed_intent[## Proposed intents\n\n- I2. Something else\n-I1 was open and the new direction doc drops it: carry it, or strike it with Done, Dropped or Revised]
    FAILED tests/test_retro.py::test_retro_commit_refuses_dropping_an_open_proposed_intent[## Proposed intents\n\n- ~~I1. Keep drafts~~ Done: 052-keep-drafts\n-None]
    FAILED tests/test_retro.py::test_retro_commit_refuses_dropping_an_open_proposed_intent[## Proposed intents\n\n- I1. Keep drafts\n-None]
    3 failed, 310 deselected in 2.08s

### Call 29

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/retro.py")
    s = p.read_text()
    old = '''    # Follow-through: every goal, milestone or outcome the committed docs left open is still
        # there, carried or struck with its status. One already struck may go: it stayed one
        # retrospective. A product doc the retrospective didn't touch is checked all the same.
        docs = [("direction", "GM")]'''
    assert old in s
    s = s.replace(old, '''    # Follow-through: every goal, milestone, proposed intent or outcome the committed docs left
        # open is still there, carried or struck with its status. One already struck may go: it
        # stayed one retrospective. A product doc the retrospective didn't touch is checked all the
        # same.
        docs = [("direction", "GMI")]''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_retro.py -k "test_retro_commit_refuses" 2>&1 | tail -3
Exit: 0
Output:
    ...............                                                          [100%]
    15 passed, 298 deselected in 8.72s

### Call 30

Command:
    grep -n "_change_record(\|def test.*origin" tests/test_sdlc.py | head; grep -n "^def test.*origin" tests/*.py | head -5
Exit: 0
Output:
    3484:def test_origin_values_are_host_and_self() -> None:
    3490:def test_vet_strict_passes_a_change_with_no_origin(tmp_path: Path, capsys, monkeypatch) -> None:
    3504:def test_an_origin_outside_host_and_self_is_an_error(tmp_path: Path, line: str) -> None:
    3514:def test_a_closed_change_without_origin_reads_none() -> None:
    3515:    """`closed_changes()` builds each record with `_change_record()`: the line's word when it is
    3522:        return sdlc._change_record("007-reopen-drafts", text, "abc1234", True)
    3530:        sdlc._change_record("007-reopen-drafts", None, "abc1234", True, read=False)["origin"]
    3535:def test_an_entry_reads_its_origin_line() -> None:
    tests/test_autopilot.py:1045:def test_opened_intent_stamps_serves_origin_and_number() -> None:
    tests/test_autopilot.py:1080:def test_seed_origin_reads_the_register(tmp_path) -> None:
    tests/test_archive.py:1082:def test_close_writes_an_origin_trailer(tmp_path, gh, capsys) -> None:
    tests/test_archive.py:1096:def test_a_change_without_origin_closes_without_the_trailer(tmp_path, gh, capsys) -> None:
    tests/test_archive.py:1104:def test_an_invalid_origin_closes_without_the_trailer(tmp_path, gh) -> None:

### Call 31

Command:
    sed -n 3484,3535p tests/test_sdlc.py
Exit: 0
Output:
        one of the two, None otherwise, never `self` guessed for a change that named none."""

        def rec(origin: str | None) -> dict:
            text = INTENT.replace("tier: 2\n", "tier: 2\nimpact: patch\n", 1)
            if origin is not None:
                text = text.replace("idea:\n", f"idea:\norigin: {origin}\n", 1)
            return sdlc._change_record("007-reopen-drafts", text, "abc1234", True)

        assert rec("host")["origin"] == "host"
        assert rec("self")["origin"] == "self"
        assert rec(None)["origin"] is None
        assert rec("elsewhere")["origin"] is None
        assert rec("")["origin"] is None
        assert (
            sdlc._change_record("007-reopen-drafts", None, "abc1234", True, read=False)["origin"]
            is None
        )


    def test_an_entry_reads_its_origin_line() -> None:

### Call 32

Command:
    grep -n "^def _fm\|^def _change\b\|^def _change(" tests/test_sdlc.py && sed -n "$(grep -n '^def _fm' tests/test_sdlc.py | cut -d: -f1),+25p" tests/test_sdlc.py
Exit: 1
Output:
    198:def _change(root: Path, name: str, frontmatter_body: str, extra: dict[str, str] | None = None):
    207:def _fm(**kw) -> str:
    2144:def _fm_text(lines: str) -> str:
    sed: 1: "207
    2144,+25p
    ": command expected

### Call 33

Command:
    sed -n 198,225p tests/test_sdlc.py
Exit: 0
Output:
    def _fm(**kw) -> str:
        base = {
            "id": "001",
            "slug": "x",
            "tier": 1,
            "stage": "plan",
            "created": "2026-10-01",
            "updated": "2026-10-01",
        }
        base.update(kw)
        lines = "\n".join(f"{k}: {v}" for k, v in base.items())
        return f"---\n{lines}\n---\n\n# 001 — Written prose here, at length.\n\nBody text.\n"


    def test_tier2_at_design_without_spec_is_a_problem(tmp_path: Path) -> None:
        _change(tmp_path, "001-x", _fm(tier=2, stage="design"))
        a = sdlc.analyze(tmp_path, today=date(2026, 10, 17))
        details = [p["detail"] for p in a["problems"]]
        assert any("no spec.md" in d for d in details), details

### Call 34

Command:
    uv run --group dev pytest -q tests/test_sdlc.py::test_change_records_read_proposed 2>&1 | tail -4
Exit: 0
Output:
    tests/test_sdlc.py:3543: KeyError
    =========================== short test summary info ============================
    FAILED tests/test_sdlc.py::test_change_records_read_proposed - KeyError: 'pro...
    1 failed in 0.45s

### Call 35

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/sdlc.py")
    s = p.read_text()
    old = '''        "fixes": [],
            "closes": [],
            "errors": [],
        }'''
    assert s.count(old) == 1
    s = s.replace(old, '''        "fixes": [],
            "closes": [],
            "proposed": [],
            "errors": [],
        }''')
    old = '''    if product is _READ:
            checkout = checkout_of(path)'''
    assert s.count(old) == 1
    s = s.replace(old, '''    # The direction doc's proposed intents this change opens (`I3`), as text (341 R4).
        rec["proposed"] = frontmatter_list(text, "proposed") or []
        if product is _READ:
            checkout = checkout_of(path)''')
    old = '''    rec.update(serves=None, moves=[], reworks=[], fixes=[], origin=None)
        if not read:'''
    assert s.count(old) == 1
    s = s.replace(old, '''    rec.update(serves=None, moves=[], reworks=[], fixes=[], origin=None, proposed=[])
        if not read:''')
    old = '''    rec["fixes"] = frontmatter_list(text or "", "fixes") or []
        # Never inferred'''
    assert s.count(old) == 1
    s = s.replace(old, '''    rec["fixes"] = frontmatter_list(text or "", "fixes") or []
        rec["proposed"] = frontmatter_list(text or "", "proposed") or []
        # Never inferred''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_sdlc.py::test_change_records_read_proposed 2>&1 | tail -4
Exit: 0
Output:
    .                                                                        [100%]
    1 passed in 0.50s

### Call 36

Command:
    grep -n "def _drop\|\"Drop \|f\"Drop " tests/test_retro.py | head; sed -n 140,175p tests/test_retro.py; grep -n "^INTENT = " -A 16 tests/test_retro.py | head -20
Exit: 0
Output:
    # What `scripts/retro.py` holds and `scripts/sdlc.py` no longer does (068).
    MOVED = [
        "prose_metrics", "_release_of", "_evidence", "_product", "COMPARED", "_stop_target",
    36:INTENT = """\
    37----
    38-id: {id}
    39-slug: {slug}
    40-tier: {tier}
    41-impact: {impact}
    42-stage: shipped
    43-created: {created}
    44-updated: {created}
    45-idea:
    46----
    47-
    48-# {id} — {title}
    49-
    50-## Problem
    51-
    52-Drafts reopen as empty

### Call 37

Command:
    sed -n 405,455p tests/test_retro.py
Exit: 0
Output:
            path.write_text(f"{name}\n", encoding="utf-8")
        for rel, body in (texts or {}).items():
            path = root / rel
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(body, encoding="utf-8")
        when = f"{dropped}T12:00:00"
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", f"Record why {name} was dropped", when=when)
        _git(root, "checkout", "-q", "main")
        message = ["-m", f"Drop {name}", *(["-m", "\n".join(trailers)] if trailers else [])]
        _git(root, "merge", "-q", "-s", "ours", "--no-ff", *message, name, when=when)
        _git(root, "branch", "-q", "-d", name)


    def test_dropped_changes_are_counted_apart_and_by_how_far_they_got(tmp_path: Path) -> None:
        root = _repo(tmp_path)
        _close(root, "001-reopen-drafts")
        _drop(root, "002-draft-sync", at="build")
        _drop(root, "003-draft-export", at="plan", dropped="2026-10-04")
        out = _retro(root)

### Call 38

Command:
    sed -n "$(grep -n '^def change_dirs' scripts/sdlc.py | cut -d: -f1),+30p" scripts/sdlc.py
Exit: 0
Output:
            own = work_dir(tree) / branch
            if own.is_dir():
                found[branch] = own
        # By number, not by name: "1203-x" sorts before "142-y" as text.
        return sorted(found.values(), key=lambda p: (_number(p.name), p.name))


    def _shown(path: Path, root: Path) -> str:
        """`path` relative to `root` when it is inside it, else absolute: a sibling worktree's."""
        try:
            return path.relative_to(root).as_posix()
        except ValueError:
            return str(path)


    # `load_change()`'s product doc when the caller hasn't read it: None is a real answer (no doc).
    _READ = object()


    def load_change(

### Call 39

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_retro.py")
    s = p.read_text()
    old = '''    own: tuple[str, ...] = (),
    ) -> None:
        """A change's own commit, with its intent and the files it touches, then its `Close`.'''
    assert s.count(old) == 1
    s = s.replace(old, '''    own: tuple[str, ...] = (),
        proposed: str = "",
    ) -> None:
        """A change's own commit, with its intent and the files it touches, then its `Close`.''')
    old = '''    `own` are trailers on that commit."""'''
    assert s.count(old) == 1
    s = s.replace(old, '''    `own` are trailers on that commit; `proposed` the intent's `proposed:` line."""''')
    old = '''    if fixes:
            text = text.replace("idea:", f"fixes: {fixes}\\nidea:", 1)
        (folder / "intent.md").write_text(text, encoding="utf-8")'''
    assert s.count(old) == 1, s.count(old)
    s = s.replace(old, '''    if fixes:
            text = text.replace("idea:", f"fixes: {fixes}\\nidea:", 1)
        if proposed:
            text = text.replace("idea:", f"proposed: {proposed}\\nidea:", 1)
        (folder / "intent.md").write_text(text, encoding="utf-8")''')
    old = '''    texts: dict[str, str] | None = None,
    ) -> None:
        """What drop and close leave:'''
    assert s.count(old) == 1
    s = s.replace(old, '''    texts: dict[str, str] | None = None,
        proposed: str = "",
    ) -> None:
        """What drop and close leave:''')
    old = '''    ).replace("stage: shipped\\n", f"stage: dropped\\ndropped_at: {at}\\n", 1)
    '''
    assert s.count(old) == 1
    s = s.replace(old, '''    ).replace("stage: shipped\\n", f"stage: dropped\\ndropped_at: {at}\\n", 1)
        if proposed:
            text = text.replace("idea:", f"proposed: {proposed}\\nidea:", 1)
    ''')
    p.write_text(s)
    EOF
    grep -n "proposed" tests/test_retro.py | head
Exit: 0
Output:
    101:    proposed: str = "",
    109:    `own` are trailers on that commit; `proposed` the intent's `proposed:` line."""
    131:    if proposed:
    132:        text = text.replace("idea:", f"proposed: {proposed}\nidea:", 1)
    424:    proposed: str = "",
    436:    if proposed:
    437:        text = text.replace("idea:", f"proposed: {proposed}\nidea:", 1)
    1229:def test_retro_commit_refuses_dropping_an_open_proposed_intent(
    1531:def test_direction_items_read_proposed_intents() -> None:
    1532:    """341 R1: an `- I<n>.` line is a proposed intent, with the goals' struck forms and its own

### Call 40

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_retro.py")
    s = p.read_text()
    old = '''    _retrospective(root, "2026-10-10", "# Direction\\n",
                       "# Inbox\\n\\n" + _seed("2026-09-01-1", "Already here") + added)  # fmt: skip'''
    assert s.count(old) == 1
    s = s.replace(old, '''    _retrospective(root, "2026-10-10", "# Direction\\n\\n## Proposed intents\\n",
                       "# Inbox\\n\\n" + _seed("2026-09-01-1", "Already here") + added)  # fmt: skip''')
    old = '''    assert (ft["n"], ft["share"], ft["unmeasured"]) == (4, 0.5, 0)
        assert any("intent titles" in m for m in ft["missing"])'''
    assert s.count(old) == 1
    s = s.replace(old, '''    assert (ft["n"], ft["share"], ft["unmeasured"]) == (4, 0.5, 0)
        # 341 R7: the doc recorded its proposals (none), so nothing about intents is missing.
        assert ft["intents"]["n"] == 0
        assert not any("intent titles" in m for m in ft["missing"]), ft["missing"]''')
    old = '''        "Follow-through on the retrospective of 2026-10-01: 1 of 2 done or dropped (50%), seeds 1 "
            "of 1 and milestones 0 of 1; intent titles aren't recorded." in window
        )'''
    assert s.count(old) == 1
    s = s.replace(old, '''        "Follow-through on the retrospective of 2026-10-01: 1 of 2 done or dropped (50%), seeds 1 "
            "of 1, milestones 0 of 1 and intents unread." in window
        )
        assert "intent titles aren't recorded" not in window''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_retro.py -k "follow_through or matching_title or older_retrospective or value_figures" 2>&1 | tail -12
Exit: 0
Output:
    E       assert 'Follow-through on the retrospective of 2026-10-01: 1 of 2 done or dropped (50%), seeds 1 of 1, milestones 0 of 1 and intents unread.' in "\nWork mix: capability 1 (50%), debt 1 (50%), of 2 classed changes; 1 not classed.\n\n

    tests/test_retro.py:3518: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_retro.py::test_follow_through_scores_the_last_retrospective_s_seeds
    FAILED tests/test_retro.py::test_follow_through_scores_the_proposed_intents
    FAILED tests/test_retro.py::test_a_matching_title_is_a_question_not_a_count
    FAILED tests/test_retro.py::test_follow_through_counts_intents_in_its_share
    FAILED tests/test_retro.py::test_an_older_retrospective_s_intents_are_unmeasured_once[# Direction\n\n## Goals\n\n- G1. Ship\n-None]
    FAILED tests/test_retro.py::test_an_older_retrospective_s_intents_are_unmeasured_once[# Direction\n\n## Proposed intents\n\nNone this time.\n-0]
    FAILED tests/test_retro.py::test_the_report_shows_the_value_figures_in_its_window
    7 failed, 2 passed, 309 deselected in 21.04s

### Call 41

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("scripts/retro.py")
    s = p.read_text()
    old = '''# What follow-through can never score: Step 7 of the retro skill only reports its intent titles.
    NO_INTENTS = "the intent titles a retrospective proposes: nothing records them"


    '''
    assert s.count(old) == 1
    s = s.replace(old, "")
    old = '''def _follow_through(home: Path, cfg: dict, since: dict | None, changes: list[dict]) -> dict:
        """Whether the last retrospective's plans were kept: its seeds and the milestones open at it,
        `share` (done + dropped) over the `n` scored, `unmeasured` the milestones that couldn't be,
        and under `missing` each source that couldn't be read, its intent titles always. With no
        earlier retrospective, every figure is null and `n` 0."""
        missing = [NO_INTENTS]
        if not since:
            return {"since": None, "n": 0, "share": None, "unmeasured": 0, "seeds": None,
                    "milestones": None,
                    "missing": ["no earlier retrospective to follow through on", *missing]}  # fmt: skip
        trunk = cfg["git"]["base"]
        seeds = _seed_follow(home, since, trunk, changes, missing)
        milestones = _milestone_follow(home, cfg, since, trunk, missing)
        kinds = [k for k in (seeds, milestones) if k]'''
    assert s.count(old) == 1
    s = s.replace(old, '''# A direction doc that records its proposed intents, even none: the section's heading.
    PROPOSED_HEADING_RE = re.compile(r"^## Proposed intents\\s*$", re.M)


    def _same_title(a: str, b: str) -> bool:
        """Two titles the same once a `NNN — ` lead is gone and case is folded: a question, never a
        link (341 R6)."""
        return sdlc.TITLE_ID_RE.sub("", a).strip().casefold() == b.strip().casefold()


    def _intent_follow(
        home: Path, cfg: dict, since: dict, trunk: str, changes: list[dict], missing: list[str]
    ) -> dict | None:
        """The proposed intents open in the direction doc at `since`, each by the first that holds: a
        change closed in the window or open now names it on `proposed:` (`done`, with `change`), only
        a dropped one does, since `since` or open at `stage: dropped` (`dropped`, with `change`),
        struck now (`done` for Done, `dropped` for Dropped or Revised), gone from the doc
        (`vanished`), else `carried`. A change whose title matches but names no proposal is only a
        question, under `same_title`. None when that doc can't be read (`_milestone_follow()` says
        so), and None with one line in `missing` when it has neither the `## Proposed intents`
        heading nor an `I` line: a retrospective from before they were recorded (341 R5–R8)."""
        rel = cfg["docs"]["direction"]
        text = sdlc._git(home, "show", f"{since['sha']}:{rel}") if rel else None
        if text is None:
            return None
        items = sdlc.direction_items(text)["items"]
        if not PROPOSED_HEADING_RE.search(text) and not any(i["kind"] == "intent" for i in items):
            missing.append(f"the retrospective of {since['date']} didn't record its intent titles")
            return None
        then = [i for i in items if i["kind"] == "intent" and i["status"] == "open"]
        now = {i["id"]: i for i in sdlc.direction_items(sdlc._direction_text(home, cfg))["items"]}
        opened = [sdlc.load_change(p, home, {}, None) for p in sdlc.change_dirs(home)]
        opened = [{**r, "name": f"{r['id']}-{r['slug']}"} for r in opened]
        built = [*changes, *(r for r in opened if r["stage"] != "dropped")]
        dropped = [
            *sdlc.dropped_changes(home, since["sha"], trunk),
            *(r for r in opened if r["stage"] == "dropped"),
        ]
        rows = []
        for item in then:
            row: dict = {"id": item["id"], "title": item["title"]}
            by = next((c["name"] for c in built if item["id"] in c.get("proposed", [])), None)
            gave_up = next((c["name"] for c in dropped if item["id"] in c.get("proposed", [])), None)
            cur = now.get(item["id"])
            if by:
                row.update(verdict="done", change=by)
            elif gave_up:
                row.update(verdict="dropped", change=gave_up)
            elif cur is None:
                row["verdict"] = "vanished"
            elif cur["status"] == "done":
                row["verdict"] = "done"
            elif cur["status"] in ("dropped", "revised"):
                row["verdict"] = "dropped"
            else:
                row["verdict"] = "carried"
            alike = [
                c["name"] for c in built
                if item["id"] not in c.get("proposed", []) and _same_title(c["title"], item["title"])
            ]  # fmt: skip
            if alike:
                row["same_title"] = alike
            rows.append(row)
        return _followed(rows)


    def _follow_through(home: Path, cfg: dict, since: dict | None, changes: list[dict]) -> dict:
        """Whether the last retrospective's plans were kept: its seeds, and the milestones and
        proposed intents open at it, `share` (done + dropped) over the `n` scored, `unmeasured` the
        milestones that couldn't be, and under `missing` each source that couldn't be read. With no
        earlier retrospective, every figure is null and `n` 0."""
        missing: list[str] = []
        if not since:
            return {"since": None, "n": 0, "share": None, "unmeasured": 0, "seeds": None,
                    "milestones": None, "intents": None,
                    "missing": ["no earlier retrospective to follow through on"]}  # fmt: skip
        trunk = cfg["git"]["base"]
        seeds = _seed_follow(home, since, trunk, changes, missing)
        milestones = _milestone_follow(home, cfg, since, trunk, missing)
        intents = _intent_follow(home, cfg, since, trunk, changes, missing)
        kinds = [k for k in (seeds, milestones, intents) if k]''')
    old = '''            "unmeasured": unmeasured, "missing": missing, "seeds": seeds,
                "milestones": milestones}  # fmt: skip'''
    assert s.count(old) == 1
    s = s.replace(old, '''            "unmeasured": unmeasured, "missing": missing, "seeds": seeds,
                "milestones": milestones, "intents": intents}  # fmt: skip''')
    old = '''        kinds = {kind: ft[kind] for kind in ("seeds", "milestones")}'''
    assert s.count(old) == 1
    s = s.replace(old, '''        kinds = {kind: ft.get(kind) for kind in ("seeds", "milestones", "intents")}''')
    old = '''        ft_text = (
                f"Follow-through on the retrospective of {ft['since']}: {kept}, "
                f"{' and '.join(parts)}{unmeasured}; intent titles aren't recorded."
            )'''
    assert s.count(old) == 1
    s = s.replace(old, '''        listed = f"{', '.join(parts[:-1])} and {parts[-1]}"
            ft_text = (
                f"Follow-through on the retrospective of {ft['since']}: {kept}, {listed}{unmeasured}."
            )''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_retro.py -k "follow_through or matching_title or older_retrospective or value_figures" 2>&1 | tail -12
Exit: 0
Output:
    .........                                                                [100%]
    9 passed, 309 deselected in 26.61s

### Call 42

Command:
    grep -rn "follow_through\|intent title\|NO_INTENTS\|nothing records" agents skills plugins/factory/skills docs/*.md scripts/*.py evals 2>/dev/null | grep -v "^scripts/retro.py:.*def \|^docs/REFERENCE.md:1460" | head -20
Exit: 0
Output:
    skills/health/SKILL.md:104:For each, end with a **proposed intent title** and `run /sdlc:intent to open it`. Do not open one —
    skills/retro/insights.md:43:- **`intent: <title>`** joins the intent titles.
    skills/retro/SKILL.md:3:description: Run a retrospective, the outermost loop — look across every change and release since the last one, from counts the script gathers, and make five passes (cost, architecture, process, product, direction).
    skills/retro/SKILL.md:28:`.sdlc/work/inbox.md` and intent titles for `/sdlc:intent`, and comes out the other end as changes.
    skills/retro/SKILL.md:94:- `work_mix`, `time_to_users` and `follow_through`: whether the work was aimed right. Each
    skills/retro/SKILL.md:424:as an intent title. Show each doc's changes, followed by the intent titles, and list the status
    skills/retro/SKILL.md:513:proposed intent titles with `run /sdlc:intent to open it`. Name each
    docs/RETRO-SCORECARD.md:92:- **Status:** not captured: intents, since nothing records the titles a retrospective proposes.
    docs/RETRO-SCORECARD.md:93:  Seeds and milestones are: `follow_through`'s verdicts and share.
    docs/REFERENCE.md:1468:each source that couldn't be read, and always the intent titles a retrospective proposes, which
    docs/REFERENCE.md:1469:nothing records; with no earlier retrospective `since`, `share`, `seeds` and `milestones` are null.
    docs/REFERENCE.md:1756:turns every finding into a seed, an intent title or a reason for dropping it, and after one
    scripts/board.py:371:    read from the remote's URL: nothing records an issue's link, and the board makes no call."""
    scripts/retro.py:658:        missing.append(f"the retrospective of {since['date']} didn't record its intent titles")
    scripts/retro.py:733:        "follow_through": _follow_through(home, cfg, since, changes),
    scripts/retro.py:2073:    mix, ttu, ft = value["work_mix"], value["time_to_users"], value["follow_through"]
    scripts/retro.py:5102:        "work_mix", "time_to_users", "follow_through", "direction.milestones", "hosts.all",
    scripts/retro.py:5123:    "Tradeoffs": ("work_mix", "time_to_users", "follow_through", "hosts.all"),

### Call 43

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_retro.py")
    s = p.read_text()
    old = '''        ("G1", "open"), ("G2", "dropped"), ("M1", "open"), ("M2", "revised"), ("M3", "open"),
        ]  # fmt: skip
        m1 = next(i for i in out["items"] if i["id"] == "M1")'''
    assert s.count(old) == 1
    s = s.replace(old, '''        ("G1", "open"), ("G2", "dropped"), ("M1", "open"), ("M2", "revised"), ("M3", "open"),
            ("I1", "open"),
        ]  # fmt: skip
        m1 = next(i for i in out["items"] if i["id"] == "M1")''')
    old = '''def test_the_template_itself_holds_no_items() -> None:
        """The example is fenced: a scaffold copied as it is has nothing open to carry."""
        text = (ROOT / "templates" / "direction.md").read_text(encoding="utf-8")
        assert sdlc.direction_items(text)["items"] == []'''
    assert s.count(old) == 1
    s = s.replace(old, old + '''
        # 341 R10: it asks for the proposed intents, after the milestones.
        sections = re.findall(r"^## (.+)$", text, re.M)
        assert sections.index("Proposed intents") == sections.index("Milestones") + 1
        assert "`- I<n>. <title>`" in text''')
    p.write_text(s)
    EOF
    grep -n "^import re\|^import" tests/test_retro.py | head; uv run --group dev pytest -q tests/test_retro.py -k "templates_example or template_itself" 2>&1 | tail -4
Exit: 0
Output:
    11:import importlib.util
    12:import json
    13:import os
    14:import re
    15:import shutil
    16:import subprocess
    17:import sys
    22:import pytest
    =========================== short test summary info ============================
    FAILED tests/test_retro.py::test_the_templates_example_parses_to_its_ids - As...
    FAILED tests/test_retro.py::test_the_template_itself_holds_no_items - ValueEr...
    2 failed, 316 deselected in 0.61s

### Call 44

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("templates/direction.md")
    s = p.read_text()
    old = '''> Every goal and milestone has an id that carries from one retrospective to the next, and ends
    > done, dropped or revised, never silently gone: `sdlc.py retro-commit` refuses a doc that drops
    > an open one. The forms, which `sdlc.py retro` reads:'''
    assert old in s
    s = s.replace(old, '''> Every goal, milestone and proposed intent has an id that carries from one retrospective to the
    > next, and ends done, dropped or revised, never silently gone: `sdlc.py retro-commit` refuses a
    > doc that drops an open one. The forms, which `sdlc.py retro` reads:''')
    old = '''> ### M3. Drafts sync on every save
    >
    > Groups: 009
    > ```'''
    assert old in s
    s = s.replace(old, '''> ### M3. Drafts sync on every save
    >
    > Groups: 009
    >
    > - I1. Drafts survive a crash
    > ```''')
    old = '''## Next major release'''
    s = s.replace(old, '''## Proposed intents

    <Each intent title this retrospective proposes for `/sdlc:intent`, as `- I<n>. <title>`, carried
    from one retrospective to the next until a change opens it (`/sdlc:intent I<n>`) or it is struck,
    `- ~~I<n>. …~~ Done: <change>`, `Dropped: <reason>`. "None proposed" is an answer.>

    ## Next major release''', 1)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_retro.py -k "templates_example or template_itself" tests/test_defaults.py 2>&1 | tail -4
Exit: 0
Output:
    ..                                                                       [100%]
    2 passed, 445 deselected in 0.11s

### Call 45

Command:
    uv run --group dev pytest -q -n 4 tests/test_defaults.py 2>&1 | tail -4; uv run --quiet --script scripts/sdlc.py drift 2>&1 | head -30
Exit: 0
Output:
        "process": {
          "path": ".sdlc/SDLC.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/341-retro-intent-titles/guide/process.md"
        },
        "review": {
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/341-retro-intent-titles/guide/review.md"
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
              "## Bets"

### Call 46

Command:
    grep -c "direction" .sdlc/setup.json; grep -n "template" .sdlc/setup.json | head -5
Exit: 0
Output:
    2
    78:  "templates": {

### Call 47

Command:
    sed -n 70,100p .sdlc/setup.json; grep -n "direction" .sdlc/setup.json
Exit: 0
Output:
      },
      "templates": {
        "changelog.md": "sha256:48b581908d580275",
        "checks.md": "sha256:d2cbc1875958c570",
        "direction.md": "sha256:c5ad891b8c064f84",
        "findings.md": "sha256:3184b40a834fcc2f",
        "inbox.md": "sha256:77c328fccf86dfd3",
        "intent.md": "sha256:bfb0464c4b5e5f71",
        "issue.md": "sha256:8244f74828b145b1",
        "notes.md": "sha256:b7a4be5bca95078c",
        "plan.md": "sha256:c8f2e95ebf1071df",
        "retro.md": "sha256:8e93d7de4549d43a",
        "spec.md": "sha256:700e676d1ec5ee22"
      },
      "created": [],
      "gitignore_line": false,
      "attribution": true
    }
    18:    "docs.direction",
    81:    "direction.md": "sha256:c5ad891b8c064f84",

### Call 48

Command:
    uv run --quiet --script scripts/sdlc.py record --help 2>&1 | head -20; grep -n "sdlc.py record" docs/CONTRIBUTING.md | head -3
Exit: 0
Output:
    usage: sdlc.py record [-h] [--created [CREATED ...]] [--gitignore-line]

    options:
      -h, --help            show this help message and exit
      --created [CREATED ...]
                            the paths setup created
      --gitignore-line      setup added .claude/worktrees/ to .gitignore

### Call 49

Command:
    uv run --quiet --script scripts/sdlc.py record && git diff --stat .sdlc/setup.json && git diff .sdlc/setup.json | head -30
Exit: 0
Output:
    diff --git a/.sdlc/setup.json b/.sdlc/setup.json
    index f4a39697..6efe423a 100644
    --- a/.sdlc/setup.json
    +++ b/.sdlc/setup.json
    @@ -1,5 +1,5 @@
     {
    -  "version": "1.13.0",
    +  "version": "1.14.1",
       "config_keys": [
         "archive.command",
         "archive.target",
    @@ -78,7 +78,7 @@
       "templates": {
         "changelog.md": "sha256:48b581908d580275",
         "checks.md": "sha256:d2cbc1875958c570",
    -    "direction.md": "sha256:c5ad891b8c064f84",
    +    "direction.md": "sha256:795c8351e1a36492",
         "findings.md": "sha256:3184b40a834fcc2f",
         "inbox.md": "sha256:77c328fccf86dfd3",
         "intent.md": "sha256:bfb0464c4b5e5f71",

### Call 50

Command:
    grep -n "^def _\|^SKILLS\|^ROOT" tests/test_skills.py | head -30; grep -n "def test.*retro\|def test.*intent" tests/test_skills.py | head
Exit: 0
Output:
    322:def _names(text: str, word: str) -> bool:
    517:def _intent_steps() -> tuple[str, str, str]:
    637:def _function(source: str, name: str) -> str:
    646:def _core_sources() -> list[str]:
    652:def _defining(sources: list[str], name: str) -> str:
    1253:def _rule_regex(rule: str) -> re.Pattern:
    1260:def _bash_rules(skill: Path) -> list[str]:
    1391:def _manifest(root: Path) -> dict:
    1692:def _evidence_commands(prompt: str) -> list[str]:
    2303:def _steps(skill: str, file: str = "SKILL.md") -> dict[str, str]:
    412:def test_retros_rating_has_no_preview() -> None:
    496:def test_intent_asks_with_a_number_the_tool_just_gave() -> None:
    504:def test_spec_and_a_tier_one_intent_start_plan_mode_after_their_wait() -> None:
    526:def test_intent_asks_as_before_without_the_factory() -> None:
    537:def test_intent_offers_the_factory_when_it_is_enabled() -> None:
    555:def test_intent_by_hand_is_the_old_yes() -> None:
    564:def test_intent_for_the_factory_stays_in_the_main_checkout() -> None:
    578:def test_intent_moves_the_session_and_close_brings_it_back() -> None:
    705:def test_release_and_retro_read_no_change_s_measured_numbers(name: str) -> None:
    721:def test_intent_takes_a_theme_s_seeds_as_one_change() -> None:

### Call 51

Command:
    sed -n 2303,2320p tests/test_skills.py; sed -n 721,740p tests/test_skills.py
Exit: 0
Output:
    def test_intent_takes_a_theme_s_seeds_as_one_change() -> None:
        """062 R7: several ids name several seeds; the `idea:` line lists them all, so ship deletes
        every one."""
        text = " ".join((ROOT / "skills" / "intent" / "SKILL.md").read_text(encoding="utf-8").split())
        assert "several ids name several, a theme's seeds taken as one change" in text
        assert "`idea: [2026-10-24-4, 2026-11-12-2]`" in text
        assert "`sdlc.py ship` deletes each entry by it" in text


    def test_intent_never_edits_the_register() -> None:
        """100 R1: an open change's `idea:` line alone marks its seed taken, so intent never edits the
        register on the change's branch, where every inbox commit on the base branch would conflict
        with it at rebase."""
        for name in ("SKILL.md", "batch.md"):
            text = " ".join((ROOT / "skills" / "intent" / name).read_text(encoding="utf-8").split())
            for said in ("becomes `[building]`", "Building in .sdlc/work/", "Edit` each entry",
                         "`[building]` tags"):  # fmt: skip
                assert said not in text, f"{name} still says {said!r}"

### Call 52

Command:
    cat >> tests/test_skills.py <<'EOF'


    def test_retro_skill_records_intent_titles() -> None:
        """341 R11: an Intent disposition is an `I` line of the direction doc, carried, struck when
        opened, numbered from `next_ids.I`, written whatever the host's template, named at the WAIT
        and reported with the id `/sdlc:intent` takes."""
        steps = _steps("retro")
        assert "`- I<n>. <title>` line under the direction doc's `## Proposed intents`" in steps["3"]
        for said in (
            "every open `I` id",
            "`Done: <change>`",
            "`direction.next_ids.I`",
            "even when the template has no `## Proposed intents` heading",
            "each with its id",
        ):
            assert said in steps["4"], said
        assert ", record these <P> intent titles" in steps["5"]
        assert "`run /sdlc:intent I<n> to open it`" in steps["7"]
        assert "`run /sdlc:intent to open it`" not in steps["7"]


    def test_intent_skill_writes_proposed() -> None:
        """341 R12: `/sdlc:intent I<n>` starts from the proposal's title in `direction.intents`,
        stops on an id not open there, and shows and writes `proposed: [I<n>]`."""
        steps = _steps("intent")
        assert "`direction.intents`" in steps["0"]
        assert "an `I<n>` id that isn't open there" in steps["0"]
        assert "`proposed: [I<n>]`" in steps["3"]
        assert "`proposed: [I<n>]`" in steps["5"]
    EOF
    uv run --group dev pytest -q tests/test_skills.py -k "records_intent_titles or writes_proposed" 2>&1 | tail -4
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_retro_skill_records_intent_titles - assert ...
    FAILED tests/test_skills.py::test_intent_skill_writes_proposed - assert '`dir...
    2 failed, 517 deselected in 0.39s

### Call 53

Command:
    sed -n 90,100p skills/retro/SKILL.md; sed -n 410,420p skills/retro/SKILL.md; grep -n "preview" skills/retro/SKILL.md | head
Exit: 0
Output:
      change's `work` class (fix, capability, process or debt) and the shares; the median days from
      landing to release, the unreleased apart; and how many of the last retrospective's seeds and
      milestones were done or dropped, against carried or vanished. Each has its `n` and what it left
      out (`unmeasured`, `why`, `missing`), null where nothing could be read: never read as zero.
    - `experience`: `last`, the last retrospective's rating of how working with the process felt
      (`date`, `rating` 1 to 4 or null, and the person's `line`), null with no earlier one or one

    Draft the whole direction doc from `templates["direction.md"]` in `config`, every section filled
    and no `<` prompt line left, and every new seed exactly as it will be appended, with its id. Take
    the ids for all of them in one call, `<N>` being how many:

    ```bash
    uv run --quiet --script "${CLAUDE_PLUGIN_ROOT}"/scripts/sdlc.py next-entry --count <N>
    ```

    Every id the current doc has open is still there, open or struck with its status; one already
    struck may be left out. With a product doc, draft its outcome lines the same way: each open one carried or
    452:each new seed's heading line as the `preview` of each yes option, which is the approval's `yes`
    453:alone. The rating has no preview. A preview past 40 lines keeps its approving part and ends
    460:after what the preview holds, and stop; a rating typed after the yes is the rating's answer.

### Call 54

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("skills/retro/SKILL.md")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''  landing to release, the unreleased apart; and how many of the last retrospective's seeds and
      milestones were done or dropped, against carried or vanished.''',
    '''  landing to release, the unreleased apart; and how many of the last retrospective's seeds,
      milestones and proposed intents were done or dropped, against carried or vanished. An intent's
      row is `done` with the `change` whose `proposed:` line names it; a `same_title` on a row names a
      change whose title matches but which doesn't name it, a question for you, never a count.''')
    rep('''- `direction`: the current direction doc's goals and milestones by id (`items`, each `open`,''',
    '''- `direction`: the current direction doc's goals, milestones and proposed intents by id (`items`, each `open`,''')
    rep('''or the goals and outcomes a milestone's `Serves:` line names), its format `problems`, the `next_ids` to give new ones, and''',
    '''or the goals and outcomes a milestone's `Serves:` line names), its format `problems`, the `next_ids` to give new ones (`G`, `M` and `I`), and''')
    rep('''- **Intent**: a proposed title for `/sdlc:intent`, for one that needs a decision now. Don't open it:
      that skill has its own approval.''',
    '''- **Intent**: a proposed title for `/sdlc:intent`, for one that needs a decision now, written as a
      `- I<n>. <title>` line under the direction doc's `## Proposed intents`, so the next
      retrospective's follow-through scores it. Don't open it: that skill has its own approval.''')
    rep('''Every id the current doc has open is still there, open or struck with its status; one already
    struck may be left out.''',
    '''Every id the current doc has open is still there, open or struck with its status; one already
    struck may be left out. That holds for its proposed intents too: carry every open `I` id, and
    strike each one follow-through scored `done` (its row names the change) as
    `- ~~I<n>. …~~ Done: <change>`. Number each new intent title from `direction.next_ids.I`, and
    write the `## Proposed intents` section after *Milestones* even when the template has no
    `## Proposed intents` heading (a host's own override may lack it); with no titles, it says "None
    proposed".''')
    rep('''as an intent title. Show each doc's changes, followed by the intent titles, and list the status''',
    '''as an intent title. Show each doc's changes, followed by the intent titles, each with its id
    (`I4. <title>`), and list the status''')
    rep('''out. Before `then commit`, always add''',
    '''out. When there are new intent titles, add `, record these <P> intent titles` after the seeds
    (or the re-rank), `<P>` being how many; with none, leave it out. Before `then commit`, always add''')
    rep('''each new seed's heading line as the `preview` of each yes option''',
    '''each new seed's heading line, then each new intent title's `- I<n>.` line, as the `preview` of each yes option''')
    rep('''proposed intent titles with `run /sdlc:intent to open it`. Name each''',
    '''proposed intent titles, each with its id and `run /sdlc:intent I<n> to open it`. Name each''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_skills.py -k "records_intent_titles" 2>&1 | tail -8
Exit: 0
Output:
    >           assert said in steps["4"], said
    E           AssertionError: `Done: <change>`
    E           assert '`Done: <change>`' in '4 — Draft and show it Draft the whole direction doc from `templates["direction.md"]` in `config`, every section fille...s Evidence, Recommendation and Disposition, a `seed` with the id it takes; and

    tests/test_skills.py:2782: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_retro_skill_records_intent_titles - Asserti...
    1 failed, 518 deselected in 0.21s

### Call 55

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("skills/retro/SKILL.md")
    s = p.read_text()
    old = '''strike each one follow-through scored `done` (its row names the change) as
    `- ~~I<n>. …~~ Done: <change>`.'''
    assert s.count(old) == 1
    s = s.replace(old, '''strike each one follow-through scored `done` with `Done: <change>`, the change its row names
    (`- ~~I4. …~~ Done: 052`).''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_skills.py -k "records_intent_titles" 2>&1 | tail -2
Exit: 0
Output:
    .                                                                        [100%]
    1 passed, 518 deselected in 0.17s

### Call 56

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("skills/intent/SKILL.md")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''argument-hint: "[what the change is about, the path to a brief file, or a batch: <id> … as <slug> tier <n>; …]"''',
    '''argument-hint: "[what the change is about, the path to a brief file, a proposed intent's I<n>, or a batch: <id> … as <slug> tier <n>; …]"''')
    rep('''on the draft's `depends_on:` line, the group's numbers once each, shown in Step 3. Note''',
    '''on the draft's `depends_on:` line, the group's numbers once each, shown in Step 3.

    **An argument that is a proposed intent's id** (`I3`, as a retrospective's report names it) takes
    that proposal from the direction doc: read `direction.intents` from the same `status --json`, and
    start the draft from its `title`, which Step 1's interview then fills out. On an `I<n>` id that
    isn't open there (struck, gone, or never written), name it and stop, as for an unknown seed id.
    The draft carries `proposed: [I<n>]`, the line the next retrospective's follow-through reads to
    score the proposal done. Note''')
    rep('''Show the `reworks:` line too when Step 1 named an earlier change, and the `idea:` line when the''',
    '''Show the `reworks:` line too when Step 1 named an earlier change, the `proposed: [I<n>]` line
    when the argument was a proposed intent's id, and the `idea:` line when the''')
    rep('''the approved issue fields' lines, the `serves:` line, the `origin:` line and any `reworks:` line
    under `depends_on:`, exactly as shown in Step 3.''',
    '''the approved issue fields' lines, the `serves:` line, the `origin:` line, any `reworks:` line and
    any `proposed: [I<n>]` line under `depends_on:`, exactly as shown in Step 3.''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_skills.py 2>&1 | tail -4
Exit: 0
Output:
    tests/test_skills.py:779: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_skills.py::test_intent_asks_what_a_change_reworks_and_writes_it
    1 failed, 518 passed in 3.07s

### Call 57

Command:
    sed -n 765,782p tests/test_skills.py
Exit: 0
Output:
        text = " ".join((ROOT / "skills" / "status" / "SKILL.md").read_text(encoding="utf-8").split())
        assert "**`Ready to build`**" in text and "**`Needs a decision`**" in text
        assert "the person's call, never yours" in text
        assert "9. The first `Ready to build` line, else the first `Needs a decision` line" in text
        assert "one an idea or a bug, the command that takes them as one change" in text
        assert "`held by seed <lead>'s draft`, which is no command to recommend" in text, "306"


    def test_intent_asks_what_a_change_reworks_and_writes_it() -> None:
        """R7: rework is what people declare, so intent asks when the problem traces back, inside the
        interview (no new stop), and writes the line with the other frontmatter lines."""
        steps = _steps("intent")
        assert "When the problem traces to an earlier change" in steps["1"]
        assert "`reworks: [041]`" in steps["1"]
        assert "`reworks:` line" in steps["3"] and "`reworks:` line under `depends_on:`" in steps["5"]


    @pytest.mark.parametrize("skill", SKILLS, ids=_id)

### Call 58

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("skills/intent/SKILL.md")
    s = p.read_text()
    old = '''the approved issue fields' lines, the `serves:` line, the `origin:` line, any `reworks:` line and
    any `proposed: [I<n>]` line under `depends_on:`, exactly as shown in Step 3.'''
    assert s.count(old) == 1
    s = s.replace(old, '''the approved issue fields' lines, the `serves:` line, the `origin:` line, any `proposed: [I<n>]`
    line and any `reworks:` line under `depends_on:`, exactly as shown in Step 3.''')
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_skills.py 2>&1 | tail -2
Exit: 0
Output:
    ...............                                                          [100%]
    519 passed in 3.02s

### Call 59

Command:
    cat >> tests/test_retro.py <<'EOF'


    def test_reference_describes_every_follow_through_kind() -> None:
        """341 R13: REFERENCE.md's `follow_through` paragraph names each kind it scores, and no longer
        says the intent titles go unrecorded."""
        text = (ROOT / "docs" / "REFERENCE.md").read_text(encoding="utf-8")
        para = next(p for p in text.split("\n\n") if "`follow_through` scores" in p)
        flat = " ".join(para.split())
        for kind in ("seeds", "milestones", "intents"):
            assert kind in flat, kind
        assert "`proposed:`" in flat and "`same_title`" in flat
        assert "nothing records" not in flat
    EOF
    uv run --group dev pytest -q tests/test_retro.py::test_reference_describes_every_follow_through_kind 2>&1 | tail -3; grep -n "Proposed intents\|direction_open\|\`goals\`\|G1\.\|status --json" docs/REFERENCE.md | head -20
Exit: 0
Output:
    =========================== short test summary info ============================
    FAILED tests/test_retro.py::test_reference_describes_every_follow_through_kind
    1 failed in 1.17s
    736:hold it until they land. `status --json` gives each idea's and bug's standing as `next_up.seeds`,
    1874:Goals and milestones in the direction doc keep ids across retrospectives (`- G1. …`, `### M1. …`
    1883:A goal ends with the outcomes in the product doc it answers to (`- G1. … (O1, O3)`), and a

### Call 60

Command:
    sed -n 1870,1895p docs/REFERENCE.md
Exit: 0
Output:
    `Dropped: <reason>` or `Revised → M5: <reason>`, never silently gone: `retro` reports what each
    milestone's seeds and changes became (`direction.milestones`: a change `closed`, `open` or
    `unknown`; a seed `shipped` (a closed change names it on `idea:`, or, by id alone, fixed it,
    on its intent's `fixes:` or its `Close` commit's `Sdlc-Fixes:`), `open`, `dropped` when it left
    the register in an `inbox-commit` `Retire`, matched by id or by its title as the register held it, or `vanished` with none of
    these), and `retro-commit` refuses a doc that drops an open id. `status` says a milestone has
    nothing left in its groups when every row is `closed`, `shipped`, `dropped` or `vanished`.
    A goal ends with the outcomes in the product doc it answers to (`- G1. … (O1, O3)`), and a
    milestone has a `Serves:` line beside `Groups:` naming its goal, its outcomes or both
    (`Serves: G1, O4`). With a product doc, `retro`'s `product.uncited` reports each open goal or
    milestone that reaches no open outcome, and `product.none_themes` groups the changes serving
    `none` by their seeds' themes; an uncited item is reported, never refused.

    ## Metrics

    `/sdlc:close` measures the change it lands and writes the numbers as `Sdlc-*` trailers on its
    `Close` commit (a dropped change's on its `Drop` commit), so history keeps them after the
    transcripts are gone. By default it reads this repo's Claude Code session transcripts on the
    machine, for numbers only: never message text, a path or a session id
    (`metrics.transcripts = false` turns it off). Per stage it records four clocks:

### Call 61

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("docs/REFERENCE.md")
    s = p.read_text()
    def rep(old, new):
        global s
        assert s.count(old) == 1, old
        s = s.replace(old, new)
    rep('''dropped, `vanished` when gone from the doc, unmeasured when a grouped change is
    unknown, and `carried` otherwise. `share` is done and dropped over the `n` scored. `missing` names
    each source that couldn't be read, and always the intent titles a retrospective proposes, which
    nothing records; with no earlier retrospective `since`, `share`, `seeds` and `milestones` are null.''',
    '''dropped, `vanished` when gone from the doc, unmeasured when a grouped change is
    unknown, and `carried` otherwise; and the intents it proposed, each `- I<n>.` line open in its
    direction doc (`intents`): `done` with the `change` when a change closed in the window or open now
    names it on its intent's `proposed:` line, `dropped` with the `change` when only a dropped one
    does, then `done` when struck Done, `dropped` when struck Dropped or Revised, `vanished` when gone
    from the doc, and `carried` otherwise. A change whose title matches a proposal's but whose
    `proposed:` doesn't name it never counts: it is named under the row's `same_title`, a question for
    the person. `share` is done and dropped over the `n` scored, all three kinds together. `missing`
    names each source that couldn't be read; a retrospective whose direction doc has neither a
    `## Proposed intents` heading nor an `I` line recorded no intent titles, so its `intents` is null
    and `missing` says so once. With no earlier retrospective `since`, `share`, `seeds`, `milestones`
    and `intents` are null.''')
    rep('''`Dropped: <reason>` or `Revised → M5: <reason>`, never silently gone: `retro` reports what each''',
    '''`Dropped: <reason>` or `Revised → M5: <reason>`, never silently gone. So does each intent title a
    retrospective proposes, `- I1. …` under `## Proposed intents`, until `/sdlc:intent I1` opens it
    (writing `proposed: [I1]` on the change's intent) or it is struck; `status --json` lists the open
    ones as `direction.intents`. `retro` reports what each''')
    p.write_text(s)

    p = Path("docs/RETRO-SCORECARD.md")
    s = p.read_text()
    old = '''- **Status:** not captured: intents, since nothing records the titles a retrospective proposes.
      Seeds and milestones are: `follow_through`'s verdicts and share.'''
    assert s.count(old) == 1
    s = s.replace(old, '''- **Status:** captured: `follow_through`'s verdicts and share for seeds, milestones and intents,
      each intent a `- I<n>.` line of the direction doc, linked to the change that opens it by its
      `proposed:` line. A retrospective from before the titles were recorded leaves its intents
      unread.''')
    p.write_text(s)

    p = Path("docs/FEATURES.md")
    s = p.read_text()
    old = '''- **`origin:`**:'''
    assert s.count(old) == 1
    s = s.replace(old, '''- **`proposed:`**: the proposed intents a change opens, on its intent (`proposed: [I3]`), written by `/sdlc:intent I3` from a `- I3.` line of the direction doc, which the next retrospective's follow-through reads to score the proposal. Specified: `scripts/retro.py`. Depends on: `intent.md`, `direction doc`.
    - **`origin:`**:''')
    p.write_text(s)
    EOF
    sed -n 86,96p docs/RETRO-SCORECARD.md; uv run --group dev pytest -q tests/test_retro.py::test_reference_describes_every_follow_through_kind tests/test_feature_map.py 2>&1 | tail -3
Exit: 0
Output:
    ### Last retro's follow-through
    - **What:** of the seeds, milestones and intents the last retrospective proposed, the share now
      done or dropped, against carried or vanished.
    - **Why:** a retrospective whose recommendations don't happen is cost without value.
    - **Where:** `direction.milestones`, the register, the last report.
    - **Status:** captured: `follow_through`'s verdicts and share for seeds, milestones and intents,
      each intent a `- I<n>.` line of the direction doc, linked to the change that opens it by its
      `proposed:` line. A retrospective from before the titles were recorded leaves its intents
      unread.

    ...........                                                              [100%]
    11 passed in 0.63s

### Call 62

Command:
    uv run --group dev pytest -q -n 4 tests/test_retro.py tests/test_next_up.py tests/test_sdlc.py tests/test_inbox.py tests/test_skills.py tests/test_defaults.py tests/test_feature_map.py tests/test_nothing_local.py tests/test_autopilot.py 2>&1 | tail -6
Exit: 0
Output:
    tests/test_autopilot.py:2304: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_retro.py::test_statuses_reasons_successors_and_next_ids - A...
    FAILED tests/test_retro.py::test_a_doc_without_ids_or_no_doc_is_a_first_retrospective
    FAILED tests/test_autopilot.py::test_goals_come_from_the_real_status_json - A...
    3 failed, 1484 passed in 419.86s (0:06:59)

### Call 63

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_statuses_reasons_successors_and_next_ids tests/test_retro.py::test_a_doc_without_ids_or_no_doc_is_a_first_retrospective tests/test_autopilot.py::test_goals_come_from_the_real_status_json 2>&1 | grep -E "^E " | head -20
Exit: 0
Output:
    E       AssertionError: assert {'G': 'G4', '...4', 'I': 'I1'} == {'G': 'G4', 'M': 'M4'}
    E
    E         Omitting 2 identical items, use -vv to show
    E         Left contains 1 more item:
    E         {'I': 'I1'}
    E         Use -v to get more diff
    E       AssertionError: assert ([] == []
    E
    E         Use -v to get more diff and {'G': 'G1', '...1', 'I': 'I1'} == {'G': 'G1', 'M': 'M1'}
    E
    E         Omitting 2 identical items, use -vv to show
    E         Left contains 1 more item:
    E         {'I': 'I1'}
    E         Use -v to get more diff)
    E       AssertionError: assert {'goals': [],...problems': []} == {'goals': [],...problems': []}
    E
    E         Omitting 3 identical items, use -vv to show
    E         Left contains 1 more item:
    E         {'intents': []}
    E         Use -v to get more diff

### Call 64

Command:
    grep -n "{\"G\": \"G4\", \"M\": \"M4\"}\|{\"G\": \"G1\", \"M\": \"M1\"}" tests/test_retro.py; sed -n 2290,2306p tests/test_autopilot.py
Exit: 0
Output:
    964:    assert out["next_ids"] == {"G": "G4", "M": "M4"}
    985:    assert direction["items"] == [] and direction["next_ids"] == {"G": "G1", "M": "M1"}

    Serves: G3
    """


    @needs_uv
    def test_goals_come_from_the_real_status_json(tmp_path) -> None:
        """R1 through the real `sdlc.py`: `status --json` gives `direction`, its open goals and
        milestones, a milestone's grouped seeds resolved to the register's open ids (a quoted title
        to its id, a seed no longer in the register left out), never a struck item; with no doc,
        every list is empty."""
        root = _repo(tmp_path)
        code, data, said = factory._sdlc(["status", "--json"], root)
        assert code == 0, said
        assert data["direction"] == {"goals": [], "milestones": [], "problems": []}
        (root / ".sdlc" / "DIRECTION.md").write_text(DIRECTION, encoding="utf-8")
        _git(root, "add", "-A")

### Call 65

Command:
    sed -n 2306,2330p tests/test_autopilot.py
Exit: 0
Output:
        assert [g["id"] for g in direction["goals"]] == ["G1", "G3"], "never a struck goal"
        assert direction["goals"][0]["serves"] == ["O1"]
        assert {"id", "name", "title", "serves"} <= set(direction["goals"][0])
        assert [m["id"] for m in direction["milestones"]] == ["M1", "M3"], "never a struck milestone"
        m1, m3 = direction["milestones"]
        assert m1["seeds"] == [S1, S2], "a title resolved to its id; a gone seed left out"
        assert m1["serves"] == ["G1", "O1"] and m3["seeds"] == [S3]
        assert m1["title"] == "Drafts reopen where they were left"
        assert direction["problems"] == []
        items, why = ap.status_items(root)
        assert why is None and items, "next_up is still read"


    PRODUCT = """# Product

    > The doc.

    ## Outcomes

    - O1. **Kept.** No draft is lost

### Call 66

Command:
    python3 - <<'EOF'
    from pathlib import Path
    p = Path("tests/test_autopilot.py")
    s = p.read_text()
    old = '''    assert data["direction"] == {"goals": [], "milestones": [], "problems": []}
        (root / ".sdlc" / "DIRECTION.md").write_text(DIRECTION, encoding="utf-8")'''
    assert s.count(old) == 1
    s = s.replace(old, '''    # 341 R2: the open proposed intents apart, under `intents`, never among the goals.
        assert data["direction"] == {"goals": [], "milestones": [], "intents": [], "problems": []}
        (root / ".sdlc" / "DIRECTION.md").write_text(DIRECTION, encoding="utf-8")''')
    p.write_text(s)
    p = Path("tests/test_retro.py")
    s = p.read_text()
    for a, b in (('{"G": "G4", "M": "M4"}', '{"G": "G4", "M": "M4", "I": "I1"}'),
                 ('{"G": "G1", "M": "M1"}', '{"G": "G1", "M": "M1", "I": "I1"}')):
        assert s.count(a) == 1
        s = s.replace(a, b)
    p.write_text(s)
    EOF
    uv run --group dev pytest -q tests/test_retro.py::test_statuses_reasons_successors_and_next_ids tests/test_retro.py::test_a_doc_without_ids_or_no_doc_is_a_first_retrospective tests/test_autopilot.py::test_goals_come_from_the_real_status_json 2>&1 | tail -2
Exit: 0
Output:
    ...                                                                      [100%]
    3 passed in 4.07s

### Call 67

Command:
    uv run --group dev ruff format scripts tests && uv run --group dev ruff check scripts tests
Exit: 1
Output:
    1 file reformatted, 161 files left unchanged
    E501 Line too long (102 > 100)
        --> scripts/sdlc.py:8643:101
         |
    8642 | def doc_items(text: str, kinds: str) -> dict:
    8643 |     """The ids of `kinds` (of `G`, `M`, `O`, `I`) a doc holds, with their statuses. An id written with
         |                                                                                                     ^^
    8644 |     the wrong mark, or of a kind this doc doesn't hold, is a problem and is skipped."""
    8645 |     items: list[dict] = []
         |

    Found 1 error.

### Call 68

Command:
    uv run --group dev ruff check scripts tests && uv run --group dev ruff format --check scripts tests
Exit: 0
Output:
    All checks passed!
    162 files already formatted

### Call 69

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 341
Exit: 0
Output:
    ........................................................................ [ 25%]
    ........................................................................ [ 27%]
    ........................................................................ [ 28%]
    ........................................................................ [ 29%]
    ........................................................................ [ 31%]
    ........................................................................ [ 32%]
    ........................................................................ [ 33%]
    ........................................................................ [ 34%]
    ........................................................................ [ 36%]
    ........................................................................ [ 37%]
    ........................................................................ [ 38%]
    ........................................................................ [ 40%]
    ........................................................................ [ 41%]
    ........................................................................ [ 42%]
    ........................................................................ [ 43%]
    ........................................................................ [ 45%]
    ........................................................................ [ 46%]
    ........................................................................ [ 47%]
    ...................
    Command did not complete within its 600s timeout and was moved to the background (ID: bmv6zjhir). Output is being written to: /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-341-retro-intent-titles/89026e3e

### Call 70

Command:
    f=/private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-341-retro-intent-titles/89026e3e-656b-4159-8d45-02e2edc2139a/tasks/bmv6zjhir.output; for i in $(seq 110); do grep -qE "passed|failed|error" "$f" && tail -c 300 "$f" | grep -qE "in [0-9.]+s" && break; sleep 5; done; grep -E "^FAILED|^ERROR|passed|failed" "$f" | tail -15
Exit: 0
Output:
    All checks passed!

### Call 71

Command:
    f=/private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-341-retro-intent-titles/89026e3e-656b-4159-8d45-02e2edc2139a/tasks/bmv6zjhir.output; for i in $(seq 110); do grep -qE " (passed|failed).* in [0-9.]+s" "$f" && break; sleep 5; done; grep -E "^FAILED|^ERROR| passed| failed" "$f" | tail -15
Exit: 0
Output:
    All checks passed!

### Call 72

Command:
    f=/private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-341-retro-intent-titles/89026e3e-656b-4159-8d45-02e2edc2139a/tasks/bmv6zjhir.output; tail -5 "$f"; grep -n "F" "$f" | grep -E "^[0-9]+:[.F]+ +\[" | head
Exit: 0
Output:
    ........................................................................ [ 95%]
    ........................................................................ [ 97%]
    ........................................................................ [ 98%]
    ...............
    [killed]
    21:................................................F....................... [ 20%]

### Call 73

Command:
    uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 341
Exit: none (it ran in the background)
Output:
    Command running in background with ID: bh3u0drvc. Output is being written to: /private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-341-retro-intent-titles/89026e3e-656b-4159-8d45-02e2edc2139a/tasks/bh3u0drvc.out

### Call 74

Command:
    grep -rln '"closes": \[\]\|"origin": None, "fixes"\|origin=None\b' tests | head; grep -rn "set(rec) ==\|sorted(rec) ==\|rec.keys()" tests | head
Exit: 0
Output:
    tests/test_preflight.py
    tests/test_risk.py
    tests/test_base_ci.py
    tests/test_board.py:2114:        assert set(rec) == before[rec["dir"]] | dispatch | gained, rec["dir"]

### Call 75

Command:
    sed -n 2085,2116p tests/test_board.py
Exit: 0
Output:
        _git(root, "add", "-A")
        _git(root, "commit", "-q", "-m", "init")
        _change(root, "001-reopen-drafts", 1, "plan", "Reopen drafts")
        out, _ = _status(root, monkeypatch, capsys)
        assert out.rstrip().endswith("■ Needs you: 0\n    nothing"), out[-200:]


    @pytest.mark.portable
    def test_status_records_only_gain_keys(repo, monkeypatch, capsys) -> None:
        """R12: each open record gains `needs` and `answered`, and every other key stays as it was."""
        _needs_folders(repo)
        before = {r["dir"]: set(r) for r in sdlc.analyze(repo)["open"]}
        _, a = _status(repo, monkeypatch, capsys)
        # 291 R12: what each waits on to land, and its hold; 303 R9: what an approving hold approves.
        dispatch = {"behind", "touched_ago", "quiet", "stopped", "mending", "parked", "gate",
                    "shipping", "waits_on", "held", "held_approves"}  # fmt: skip
        for rec in a["open"]:
            gained = {"needs", "answered", "column", "mend_running"}
            assert set(rec) == before[rec["dir"]] | dispatch | gained, rec["dir"]
            assert isinstance(rec["needs"], list) and isinstance(rec["answered"], bool)

### Call 76

Command:
    f=/private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-341-retro-intent-titles/89026e3e-656b-4159-8d45-02e2edc2139a/tasks/bh3u0drvc.output; for i in $(seq 115); do grep -qE " (passed|failed|error)" "$f" && grep -qE "in [0-9.]+s" "$f" && break; sleep 5; done; tail -3 "$f"
Exit: 0
Output:
    341-retro-intent-titles: waiting for a gate slot (1 of 1 in use)
    341-retro-intent-titles: place 1 in line for a gate slot (normal; 1 open changes wait on it; waited 0s)

### Call 77

Command:
    ps -eo pid,ppid,etime,command | grep -E "factory.py check|check.sh|pytest" | grep -v grep | head
Exit: 0
Output:
    17578 17464       53:08 claude -p Change folder: .sdlc/work/341-retro-intent-titles. Worktree: <path-to-clone>/.claude/worktrees/341-retro-intent-titles. Build it: plan.md first (Tier 2), then the code, test first.\0
    38030 65324       00:00 /Library/Developer/CommandLineTools/usr/bin/git -C <tmp>/pytest-of-<user>/pytest-46/popen-gw9/test_the_step_memos_change_no_0/off/host/.claude/worktrees/002-bb co
    64866  7798       18:33 bash ./round-check.sh
    65272 64866       18:26 uv run --quiet --group dev pytest -q -n 10 tests/test_adoption.py tests/test_archive.py tests/test_autopilot.py tests/test_base_ci.py tests/test_board.py tests/test_board_browser.py tests/test_bugs.py tests/test_comm
    65273 65272       18:26 <path-to-clone>/.claude/worktrees/342-cost-by-plugin-version/.venv/bin/python <path-to-clone>/.claude/worktrees/342-cost-by-plugin-version/.venv/bin/pytest -q -n 10 tes
    96518 17578       09:50 /bin/zsh -c source <home>/.claude/shell-snapshots/snapshot-zsh-1797036103683-2nnu8h.sh 2>/dev/null || true && \builtin setopt NO_EXTENDED_GLOB NO_BARE_GLOB_QUAL NO_BRACE_CCL NO_MAGIC_EQUAL_SUBST NO_RC_QUOTE
    96519 96518       09:50 uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 341
    96527 96519       09:50 <home>/.cache/uv/environments-v2/factory-50ad7c8134dc9305/bin/python3 <path-to-clone>/plugins/factory/scripts/factory.py check 341

### Call 78

Command:
    f=/private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-341-retro-intent-titles/89026e3e-656b-4159-8d45-02e2edc2139a/tasks/bh3u0drvc.output; for i in $(seq 118); do grep -qE "in [0-9.]+s( \(|$)" "$f" && break; sleep 5; done; tail -4 "$f" | cut -c1-200
Exit: 0
Output:
    ........................................................................ [ 40%]
    ........................................................................ [ 41%]
    ........................................................................ [ 42%]
    ...........................................

### Call 79

Command:
    f=/private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-341-retro-intent-titles/89026e3e-656b-4159-8d45-02e2edc2139a/tasks/bh3u0drvc.output; for i in $(seq 118); do grep -qE "in [0-9.]+s( \(|$)" "$f" && break; sleep 5; done; grep -E "F" "$f" | grep -E "\[ *[0-9]+%\]" | head -3; tail -4 "$f" | cut -c1-200
Exit: 0
Output:
    ............F........................................................... [ 20%]
    ........................................................................ [ 95%]
    ........................................................................ [ 97%]
    ........................................................................ [ 98%]
    .......................

### Call 80

Command:
    f=/private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-341-retro-intent-titles/89026e3e-656b-4159-8d45-02e2edc2139a/tasks/bh3u0drvc.output; for i in $(seq 118); do grep -qE "in [0-9.]+s( \(|$)|^(FAILED|ERROR)" "$f" && break; sleep 5; done; sleep 20; grep -E "^(FAILED|ERROR)|passed|failed|^E " "$f" | head -20
Exit: 0
Output:
    All checks passed!
    E       AssertionError: {
    E           "change": "001-plain",
    E           "main_checkout": "<tmp>/pytest-of-<user>/pytest-47/popen-gw0/test_with_no_tracker_a_change_0/plain",
    E           "archive": {
    E             "target": "none",
    E             "location": null,
    E             "kept_because": "archive.target is none"
    E           },
    E           "refusals": [
    E             "remove folder failed: git commit failed: error: cannot run gpg: No such file or directory\nerror: gpg failed to sign the data:\n(no gpg output)\nfatal: failed to write commit object"
    E           ],
    E           "done": [
    E             "merge",
    E             "verify",
    E             "measure"
    E           ],
    E           "skipped": [
    E             "remove folder",
    E             "remove worktree",

### Call 81

Command:
    f=/private/tmp/claude-501/-Users-jafaeldon-projects-personal-sdlc--claude-worktrees-341-retro-intent-titles/89026e3e-656b-4159-8d45-02e2edc2139a/tasks/bh3u0drvc.output; grep -E "^(FAILED|ERROR)| passed| failed" "$f"; grep -n "^____" "$f" | head
Exit: 0
Output:
    All checks passed!
    E             "remove folder failed: git commit failed: error: cannot run gpg: No such file or directory\nerror: gpg failed to sign the data:\n(no gpg output)\nfatal: failed to write commit object"
    FAILED tests/test_adoption.py::test_with_no_tracker_a_change_runs_where_gh_doesnt_exist
    1 failed, 5505 passed, 61 skipped in 1364.19s (0:22:44)
    87:___________ test_with_no_tracker_a_change_runs_where_gh_doesnt_exist ___________

### Call 82

Command:
    git config --show-origin --get commit.gpgsign; git config --show-origin --get gpg.program; git config --show-origin --get gpg.format
Exit: 1
Output:
    file:<home>/.gitconfig	true

### Call 83

Command:
    uv run --group dev pytest -q tests/test_adoption.py::test_with_no_tracker_a_change_runs_where_gh_doesnt_exist
Exit: 1
Output:
    E             "coverage": "none: no transcripts for this repo",
    E             "trailers": [
    E               "Sdlc-Mode: manual",
    E               "Sdlc-Coverage: none: no transcripts for this repo",
    E               "Sdlc-Totals: elapsed=601 required=3 target=4 allowance=1",
    E               "Sdlc-Rework: final=0",
    E               "Sdlc-Happy: intent=unknown build=unknown test=unknown ship=unknown close=unknown first=0 of=0",
    E               "Sdlc-Lead: lead=1 ready_wait=0 source=git",
    E               "Sdlc-Runtime: plugin=1.14.1"
    E             ]
    E           }
    E         }
    E
    E       assert 1 == 0
    E        +  where 1 = CompletedProcess(args=['uv', 'run', '--quiet', '--script', '<path-to-clone>/.claude/worktrees/...\n      "Sdlc-Lead: lead=1 ready_wait=0 source=git",\n      "Sdlc-Runtime: plugin=1.14.1"\n    ]\

    tests/test_adoption.py:454: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_adoption.py::test_with_no_tracker_a_change_runs_where_gh_doesnt_exist
    1 failed in 42.03s

### Call 84

Command:
    ls .sdlc/work/341-retro-intent-titles/; test -f .sdlc/work/341-retro-intent-titles/notes.md && cat .sdlc/work/341-retro-intent-titles/notes.md; cat templates/notes.md | head -20
Exit: 0
Output:
    intent.md
    plan.md
    runs
    spec.md
    # Notes

    > What happened while this change was built that its intent, spec and plan don't say. Free-form,
    > with one rule: anything left undone is an unticked `- [ ]` line. `/sdlc:ship` gives each one a
    > disposition, carried to a `.sdlc/work/inbox.md` seed or dropped with a reason, and `sdlc.py ship`
    > refuses while one is still unticked.

### Call 85

Command:
    uv run --group dev pytest -q tests/test_retro.py::test_direction_items_read_proposed_intents tests/test_next_up.py::test_proposed_intents_leave_goals_and_milestones_alone tests/test_retro.py::test_retro_commit_refuses_dropping_an_open_proposed_intent tests/test_sdlc.py::test_change_records_read_proposed tests/test_retro.py::test_follow_through_scores_the_proposed_intents tests/test_retro.py::test_a_matching_title_is_a_question_not_a_count tests/test_retro.py::test_follow_through_counts_intents_in_its_share tests/test_retro.py::test_an_older_retrospective_s_intents_are_unmeasured_once tests/test_retro.py::test_follow_through_scores_the_last_retrospective_s_seeds tests/test_retro.py::test_the_report_shows_the_value_figures_in_its_window tests/test_retro.py::test_the_templates_example_parses_to_its_ids tests/test_retro.py::test_the_template_itself_holds_no_items tests/test_skills.py::test_retro_skill_records_intent_titles tests/test_skills.py::test_intent_skill_writes_proposed tests/test_retro.py::test_reference_describes_every_follow_through_kind tests/test_retro.py::test_statuses_reasons_successors_and_next_ids tests/test_retro.py::test_a_doc_without_ids_or_no_doc_is_a_first_retrospective tests/test_autopilot.py::test_goals_come_from_the_real_status_json
Exit: 0
Output:
    .....................                                                    [100%]
    21 passed in 98.01s (0:01:38)

### Call 86

Command:
    uv run --group dev pytest -q -n 4 tests/test_skills.py tests/test_defaults.py tests/test_feature_map.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 10%]
    ........................................................................ [ 21%]
    ........................................................................ [ 32%]
    ........................................................................ [ 43%]
    ........................................................................ [ 54%]
    ........................................................................ [ 65%]
    ........................................................................ [ 76%]
    ........................................................................ [ 87%]
    ........................................................................ [ 98%]
    ..........                                                               [100%]
    658 passed in 2.50s

### Call 87

Command:
    uv run --group dev ruff check . && uv run --group dev ruff format --check .
Exit: 0
Output:
    All checks passed!
    397 files already formatted

### Call 88

Command:
    uv run --quiet --script scripts/sdlc.py drift
Exit: 0
Output:
        "review": {
          "path": ".sdlc/REVIEW.md",
          "layout": "answers",
          "guide": "<path-to-clone>/.claude/worktrees/341-retro-intent-titles/guide/review.md"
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
              "## Bets"
            ]
          }
        }
      }
    }

### Call 89

Command:
    ! git grep -n "NO_INTENTS" -- scripts
Exit: 0
Output:
    (Bash completed with no output)

