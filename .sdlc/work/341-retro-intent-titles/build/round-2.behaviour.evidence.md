# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 231934c3-7355-4184-918d-2443c7200855
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/341-retro-intent-titles/.sdlc/work/341-retro-intent-titles && ls -R . && cat intent.md spec.md checks.md decisions.md
Exit: 1
Output:
    - `uv run --group dev pytest tests/test_retro.py tests/test_next_up.py tests/test_skills.py tests/test_defaults.py -q -n auto` is green.
    - `uv run --quiet --script scripts/sdlc.py drift` reports nothing for this repo.
    - `uv run --quiet --script scripts/sdlc.py retro --json` on the main checkout (whose last retrospective's doc has no section) shows `follow_through.intents: null` and one intent line in `missing`. The `## Value` text says `intents unread`.

    Checks only you can run:

    - Run `/sdlc:retro` once after this lands. Approve a draft with one proposed title and check that the `Retrospective` commit's direction doc holds `- I1. …` under `## Proposed intents`. Then open it with `/sdlc:intent I1` and check that the
    - `sdlc.py run-cases` for the retro and intent skills' cases, if you want the paid check on their wording.

    cat: checks.md: No such file or directory
    # Decisions

    - [ ] D1 (builder round 1, default): Add no `TEMPLATE_READS["direction.md"]` entry for `## Proposed intents`, as the spec proposes. Going ahead unless told otherwise.
      - OPTION: no entry — a host's own direction template without the heading isn't misread: its titles just read as unmeasured; no `breaking` setup nudge for an optional section
      - OPTION: add the entry — follows AGENTS.md's rule as written; every host that overrides the direction template gets a `breaking` nudge
      - WHY: the spec's Contracts section reasons it the way `retro.md`'s optional pillar sections are treated, and none of them is listed
    - [ ] D2 (builder round 1, default): Count an open change at `stage: dropped` that names a proposal as `dropped`, beside the closed drops `dropped_changes()` gives. Going ahead unless told otherwise.
      - OPTION: dropped — a drop not yet recorded by close reads as what it is
      - OPTION: done — the spec's wording counts any open change; that would credit work that was abandoned
      - WHY: an abandoned change shouldn't score a proposal as done

### Call 2

Command:
    git status --short && git log --oneline main..HEAD | head -20 && ls .sdlc/work/341-retro-intent-titles/build .sdlc/work/341-retro-intent-titles/reviews/round-1
Exit: 0
Output:
     M tests/test_sdlc.py
     M tests/test_skills.py
    ?? .sdlc/work/341-retro-intent-titles/
    .sdlc/work/341-retro-intent-titles/build:
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-2.evidence.md
    round-2.files
    round-2.gate.md
    round-2.md

    .sdlc/work/341-retro-intent-titles/reviews/round-1:
    behaviour.md
    code.md
    docs.md
    test.md
    verified.md

### Call 3

Command:
    git diff --stat && git diff scripts/retro.py scripts/sdlc.py skills/ templates/ docs/REFERENCE.md .sdlc/setup.json tests/test_retro.py tests/test_skills.py
Exit: 0
Output:
       "templates": {
         "changelog.md": "sha256:48b581908d580275",
         "checks.md": "sha256:d2cbc1875958c570",
    -    "direction.md": "sha256:c5ad891b8c064f84",
    +    "direction.md": "sha256:d20b7597c9e2f776",
         "findings.md": "sha256:3184b40a834fcc2f",
         "inbox.md": "sha256:77c328fccf86dfd3",
         "intent.md": "sha256:bfb0464c4b5e5f71",
    diff --git a/docs/REFERENCE.md b/docs/REFERENCE.md
    index 49779611..923c184b 100644
    --- a/docs/REFERENCE.md
    +++ b/docs/REFERENCE.md
    @@ -1464,9 +1464,17 @@ to the register, each `done` (a change in the window names it on `idea:` or `fix
     Done or when every change and seed they group has closed, shipped or been dropped with at least
     one closed or shipped, `dropped` when struck Dropped or Revised or when every row they group was
     dropped, `vanished` when gone from the doc, unmeasured when a grouped change is
    -unknown, and `carried` otherwise. `share` is done and dropped over the `n` scored. `missing` names
    -each source that couldn't be read, and always the intent titles a retrospective proposes, which
    ...
    </persisted-output>

### Call 4

Command:
    git diff scripts/retro.py scripts/sdlc.py
Exit: 0
Output:
         one's `id`, `name`, `title` and `serves`, and a milestone's `seeds`, the register ids its
         `Groups:` line names that are still open in the register (`ref_matches()`), in its order; and
    -    the doc's `problems`. A struck item is never listed; with no doc, every list is empty."""
    +    the doc's `problems`. Its open proposed intents apart, under `intents`, each `{id, title}`,
    +    for `/sdlc:intent I<n>` (341 R2). A struck item is never listed; with no doc, every list is
    +    empty."""
         doc = direction_items(_direction_text(home, cfg))
         entries = [e for e in inbox_entries(home) if not is_nit(e) and e.get("id")]
    -    out: dict[str, list] = {"goals": [], "milestones": [], "problems": list(doc["problems"])}
    +    out: dict[str, list] = {"goals": [], "milestones": [], "intents": [],
    +                            "problems": list(doc["problems"])}  # fmt: skip
         for item in doc["items"]:
             if item["status"] != "open":
                 continue
    +        if item["kind"] == "intent":
    +            out["intents"].append({"id": item["id"], "title": item["title"]})
    +            continue
             row = {k: item[k] for k in ("id", "name", "title", "serves")}
             if item["kind"] == "milestone":
                 seeds = [e["id"] for ref in item["groups"]["seeds"] for e in entries

### Call 5

Command:
    git diff skills/ templates/ docs/REFERENCE.md
Exit: 0
Output:
     > Groups: 009
    +>
    +> - I1. Drafts survive a crash
     > ```
     >
     > A goal ends with the outcomes in the product doc it answers to, and a milestone's `Serves:` line
    @@ -56,6 +58,13 @@ met, ending with the outcomes it answers to, `(O1, O3)`; a closed one struck,
     before ids) it groups, and a `Serves:` line naming the goal it reaches (and so its outcomes) or the
     outcomes themselves. In the order they should land.>

    +## Proposed intents
    +
    +<Each intent title this retrospective proposes for `/sdlc:intent`, as `- I<n>. <title>`, carried
    +from one retrospective to the next until a retrospective strikes it: `- ~~I<n>. …~~ Done:
    +<change>` once the change `/sdlc:intent I<n>` opened is scored done, else `Dropped: <reason>` or
    +`Revised → I<m>: <reason>`. "None proposed" is an answer.>
    +
     ## Next major release

     <What the next release that changes what its users do would contain, and why it is major (see the

### Call 6

Command:
    git diff tests/test_retro.py tests/test_skills.py
Exit: 0
Output:
    +        "even when the template has no `## Proposed intents` heading",
    +        "each with its id",
    +    ):
    +        assert said in steps["4"], said
    +    assert ", record these <P> intent titles" in steps["5"]
    +    assert "`run /sdlc:intent I<n> to open it`" in steps["7"]
    +    assert "`run /sdlc:intent to open it`" not in steps["7"]
    +
    +
    +def test_intent_skill_writes_proposed() -> None:
    +    """341 R12: `/sdlc:intent I<n>` starts from the proposal's title in `direction.intents`,
    +    stops on an id not open there, and shows and writes `proposed: [I<n>]`."""
    +    steps = _steps("intent")
    +    assert "`direction.intents`" in steps["0"]
    +    assert (
    +        "On an `I<n>` id that isn't open there (struck, gone, or never written), name it and stop"
    +        in (steps["0"])
    +    )
    +    assert "`proposed: [I<n>]`" in steps["3"]
    +    assert "`proposed: [I<n>]`" in steps["5"]

### Call 7

Command:
    uv run --group dev pytest -q -n 4 tests/test_retro.py::test_a_change_naming_a_proposal_outranks_the_doc_and_a_drop tests/test_retro.py::test_an_older_retrospective_s_intents_are_unmeasured_once tests/test_retro.py::test_the_report_counts_the_proposed_intents tests/test_retro.py::test_the_report_shows_the_value_figures_in_its_window tests/test_retro.py::test_follow_through_scores_the_proposed_intents tests/test_retro.py::test_the_templates_example_parses_to_its_ids tests/test_retro.py::test_the_template_itself_holds_no_items tests/test_retro.py::test_reference_describes_every_follow_through_kind tests/test_skills.py::test_intent_skill_writes_proposed tests/test_defaults.py
Exit: 0
Output:
    bringing up nodes...
    bringing up nodes...

    ........................................................................ [ 51%]
    ....................................................................     [100%]
    =============================== warnings summary ===============================
    .venv/lib/python3.12/site-packages/_pytest/pathlib.py:95
      <path-to-clone>/.claude/worktrees/341-retro-intent-titles/.venv/lib/python3.12/site-packages/_pytest/pathlib.py:95: PytestWarning: (rm_rf) error removing <tmp>/pyt
      <class 'OSError'>: [Errno 66] Directory not empty: '<tmp>/pytest-of-<user>/garbage-661fb6e9-5bd1-48d7-8861-b4436e41d909'
        warnings.warn(

    -- Docs: https://docs.pytest.org/en/stable/how-to/capture-warnings.html
    140 passed, 1 warning in 70.17s (0:01:10)

### Call 8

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

### Call 9

Command:
    mktemp -d
Exit: 0
Output:
    <tmp>/tmp.cp9gTHrnaK

### Call 10

Command:
    cat > <tmp>/tmp.cp9gTHrnaK/e2e.sh <<'EOF'
    set -e
    W=<path-to-clone>/.claude/worktrees/341-retro-intent-titles
    C="$(dirname "$0")/clone"
    git clone -q "$W" "$C"
    cd "$C"
    git checkout -q -B main origin/main
    # no host command or tracker in the clone
    python3 - <<'PY'
    import re
    p='.sdlc/config.toml'; t=open(p).read()
    out=[]; skip=False
    for line in t.splitlines():
        if line.startswith('['): skip = line.startswith('[retro]')
        if not skip: out.append(re.sub(r'^target\s*=.*', 'target = "none"', line))
    open(p,'w').write("\n".join(out)+"\n")
    PY
    git commit -q -am "Scratch: no host commands"
    S="uv run --quiet --script $W/scripts/sdlc.py"
    echo "== older retrospective"
    $S retro | python3 -c 'import json,sys; f=json.load(sys.stdin)["follow_through"]; print(f["since"], f["intents"], f["missing"])'
    $S retro --report | grep -o 'Follow-through on[^.]*\.[^.]*' | head -2
    echo "== recorded proposals"
    D=$($S config | python3 -c 'import json,sys; print(json.load(sys.stdin)["docs"]["direction"])')
    printf '\n## Proposed intents\n\n- I1. Keep drafts\n- I2. Share drafts\n- I3. Export drafts\n' >> "$D"
    git commit -q -am "Retrospective 2026-12-12"
    $S status --json | python3 -c 'import json,sys; print(json.load(sys.stdin)["direction"]["intents"])'
    mkdir -p .sdlc/work/900-keep-drafts .sdlc/work/901-export-drafts
    printf -- '---\nid: 900\nslug: keep-drafts\ntier: 1\nstage: build\ncreated: 2026-12-12\nupdated: 2026-12-12\nproposed: [I1]\n---\n\n# 900 — Keep drafts\n' > .sdlc/work/900-keep-drafts/intent.md
    printf -- '---\nid: 901\nslug: export-drafts\ntier: 1\nstage: build\ncreated: 2026-12-12\nupdated: 2026-12-12\n---\n\n# 901 — Export drafts\n' > .sdlc/work/901-export-drafts/intent.md
    $S retro | python3 -c 'import json,sys; f=json.load(sys.stdin)["follow_through"]; print(f["n"], f["share"], f["missing"]); [print(r) for r in f["intents"]["rows"]]'
    $S retro --report | grep -o 'Follow-through on[^.]*\.[^.]*' | head -2
    EOF
    echo written
Exit: 0
Output:
    written

### Call 11

Command:
    bash <tmp>/tmp.cp9gTHrnaK/e2e.sh
Exit: 1
Output:
    == older retrospective
    2026-12-11 None ["the retrospective of 2026-12-11 didn't record its intent titles"]
    Follow-through on the retrospective of 2026-12-11: 7 of 13 done or dropped (54%), seeds 4 of 9, milestones 3 of 4 and intents unread.
    == recorded proposals
    <tmp>/tmp.cp9gTHrnaK/e2e.sh: line 24: {'path': '.sdlc/DIRECTION.md', 'exists': True, 'source': 'host'}: No such file or directory

### Call 12

Command:
    cd <tmp>/tmp.cp9gTHrnaK && sed -i '' 's/\["docs"\]\["direction"\])/["docs"]["direction"]["path"])/' e2e.sh && rm -rf clone && grep -n 'docs' e2e.sh
Exit: 0
Output:
    23:D=$($S config | python3 -c 'import json,sys; print(json.load(sys.stdin)["docs"]["direction"]["path"])')
    Shell cwd was reset to <path-to-clone>/.claude/worktrees/341-retro-intent-titles

### Call 13

Command:
    bash <tmp>/tmp.cp9gTHrnaK/e2e.sh
Exit: 0
Output:
    == older retrospective
    2026-12-11 None ["the retrospective of 2026-12-11 didn't record its intent titles"]
    Follow-through on the retrospective of 2026-12-11: 7 of 13 done or dropped (54%), seeds 4 of 9, milestones 3 of 4 and intents unread.
    == recorded proposals
    [{'id': 'I1', 'title': 'Keep drafts'}, {'id': 'I2', 'title': 'Share drafts'}, {'id': 'I3', 'title': 'Export drafts'}]
    7 0.57 []
    {'id': 'I1', 'title': 'Keep drafts', 'verdict': 'done', 'change': '900-keep-drafts'}
    {'id': 'I2', 'title': 'Share drafts', 'verdict': 'carried'}
    {'id': 'I3', 'title': 'Export drafts', 'verdict': 'carried', 'same_title': ['901-export-drafts']}
    Follow-through on the retrospective of 2026-12-12: 4 of 7 done or dropped (57%), seeds 0 of 0, milestones 3 of 4 and intents 1 of 3.

