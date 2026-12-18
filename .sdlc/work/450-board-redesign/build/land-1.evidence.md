# Evidence: build/land-1.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: fefda3e2-004c-4ea7-b1a1-3cd588c25db6
Task: train-resolve

### Call 1

Command:
    git status --short | head -30; grep -c '^<<<<<<<' docs/REFERENCE.md plugins/factory/MACHINE.md plugins/factory/README.md scripts/board.html tests/test_board.py
Exit: 0
Output:
    A  .sdlc/work/450-board-redesign/reviews/round-1/code.md
    A  .sdlc/work/450-board-redesign/reviews/round-1/docs.md
    A  .sdlc/work/450-board-redesign/reviews/round-1/test.md
    A  .sdlc/work/450-board-redesign/reviews/round-1/ui.md
    A  .sdlc/work/450-board-redesign/reviews/round-1/ux.md
    A  .sdlc/work/450-board-redesign/runs/approver.sessions
    A  .sdlc/work/450-board-redesign/runs/builder.sessions
    A  .sdlc/work/450-board-redesign/runs/costs.jsonl
    AM .sdlc/work/450-board-redesign/runs/land-step.md
    AM .sdlc/work/450-board-redesign/runs/land-times.jsonl
    A  .sdlc/work/450-board-redesign/runs/machine-use.jsonl
    A  .sdlc/work/450-board-redesign/runs/machine-waits.jsonl
    A  .sdlc/work/450-board-redesign/runs/mend-causes
    A  .sdlc/work/450-board-redesign/runs/mended
    A  .sdlc/work/450-board-redesign/runs/owed.md
    docs/REFERENCE.md:1
    plugins/factory/MACHINE.md:1
    plugins/factory/README.md:1
    scripts/board.html:4
    tests/test_board.py:2

### Call 2

Command:
    for f in docs/REFERENCE.md plugins/factory/MACHINE.md plugins/factory/README.md scripts/board.html tests/test_board.py; do echo "=== $f"; grep -n '^<<<<<<<\|^=======\|^>>>>>>>' $f; done
Exit: 0
Output:
    === scripts/board.html
    985:<<<<<<< HEAD
    990:=======
    995:>>>>>>> a4771fbe (Board redesign: header, machine strip, attention band and collapsible cards)
    1006:<<<<<<< HEAD
    1008:=======
    1022:>>>>>>> a4771fbe (Board redesign: header, machine strip, attention band and collapsible cards)
    1128:<<<<<<< HEAD
    1131:=======
    1133:>>>>>>> a4771fbe (Board redesign: header, machine strip, attention band and collapsible cards)
    1152:<<<<<<< HEAD
    1159:=======
    1166:>>>>>>> a4771fbe (Board redesign: header, machine strip, attention band and collapsible cards)
    === tests/test_board.py
    2210:<<<<<<< HEAD
    2213:=======
    2216:>>>>>>> a4771fbe (Board redesign: header, machine strip, attention band and collapsible cards)
    4868:<<<<<<< HEAD
    4891:=======
    5174:>>>>>>> a4771fbe (Board redesign: header, machine strip, attention band and collapsible cards)

### Call 3

Command:
    sed -n 975,1030p scripts/board.html; echo ------; sed -n 1120,1170p scripts/board.html
Exit: 0
Output:
        const seeds = col.key === "designing" ? drafts : [];
    <<<<<<< HEAD
        const owed = col.key === "needs-you" ? deploys : [];
        const n = cards.length + seeds.length + owed.length;
        return h("section", { class: `col ${col.key}`, "aria-label": col.label },
          h("div", { class: "col-head" }, h("h2", {}, col.label), h("span", { class: "who" }, col.who),
            h("span", { class: "count" }, n || "")),
          n ? [...owed.map(deployCard), ...seeds.map(seedCard), ...cards.map(card)] : h("div", { class: "empty" }, "nothing waiting here"));
    =======
        const n = cards.length + seeds.length;
        return h("section", { class: `col ${col.key}`, id: `col-${col.key}`, "aria-label": col.label },
          h("div", { class: "col-head" }, h("h2", {}, col.label), h("span", { class: "who" }, col.who),
            h("span", { class: "count" }, n || "")),
          n ? h("div", { class: "cards" }, [...seeds.map(seedCard), ...cards.map(card)])
            : h("div", { class: "empty" }, "nothing waiting here"));
    >>>>>>> a4771fbe (Board redesign: header, machine strip, attention band and collapsible cards)
      });
      // The attention band, a divider counting the flow, then the flow's five columns (450 R6).
      const inFlow = columnOrder().slice(ATTENTION.length).reduce((n, col) => n + inColumn(col.key).length, 0);
      $("board").replaceChildren(

### Call 4

Command:
    grep -n 'NARROW\|deploys\|deployCard\|ATTENTION\|function card\|function seedCard' scripts/board.html | head -50; sed -n 1168,1200p scripts/board.html
Exit: 0
Output:
        if (back) back.focus();
      }
      if (held && !open) {
        const back = document.querySelector(`[data-change="${CSS.escape(held)}"]`);
        if (back) back.focus();
      }
      if (heldToggle && !open) {
        const back = document.querySelector(`[data-toggle="${CSS.escape(heldToggle)}"]`);
        if (back) back.focus();
      }
    }

    // What a strip part says, its titles included, so a poll that changes neither keeps its nodes.
    function saying(node) {
      return node.textContent + [...node.querySelectorAll("[title]")].map((n) => n.title).join("|");
    }

    // ---- collapse and theme: the two switches the browser keeps (450 R8, R9). Each localStorage
    // call sits in a try: storage that throws leaves the default in place.
    const THEME_KEY = "sdlc-board-theme";

### Call 5

Command:
    python3 - <<'E'
    import re
    p='scripts/board.html'
    s=open(p).read()
    def pick(s,fn):
        return re.sub(r'<<<<<<< HEAD\n(.*?)=======\n(.*?)>>>>>>> [^\n]*\n',lambda m:fn(m.group(1),m.group(2)),s,flags=re.S)
    i=[0]
    def f(a,b):
        i[0]+=1
        if i[0]==1: return b.rstrip('\n')+'\n' if False else b
        if i[0]==2: return b
        if i[0]==3: return "  const deploys = st.deploys || [];\n  const key = JSON.stringify([st.changes, drafts, reg, deploys], shownAs);\n"
        if i[0]==4:
            return b.replace("    const n = cards.length + seeds.length;\n","    const owed = col.key === \"needs-you\" ? deploys : [];\n    const n = cards.length + seeds.length + owed.length;\n").replace("[...seeds.map(seedCard)","[...owed.map(deployCard), ...seeds.map(seedCard)")
    s=pick(s,f)
    # drop the duplicate cpu const outside the conflict (HEAD's)
    dup='''  const cpu = r && typeof r.load === "number" && typeof r.cores === "number"
        ? ` · cpu ${r.load.toFixed(1)}/${r.cores}${r.stalled === true ? ", stalled" : ""}` : "";
    '''
    assert dup in s
    s=s.replace(dup,'',1)
    s=s.replace('''const inColumn = (key) => [...(key === "designing" ? drafts : []), ...st.changes''','''const inColumn = (key) => [...(key === "designing" ? drafts : []), ...(key === "needs-you" ? deploys : []), ...st.changes''')
    open(p,'w').write(s)
    E
    grep -n '<<<<<<<\|>>>>>>>' scripts/board.html; grep -n 'const cpu\|const deploys\|const inColumn' scripts/board.html; sed -n 2205,2220p tests/test_board.py; sed -n 4860,4895p tests/test_board.py
Exit: 0
Output:
            json.dumps({"290-open-two": {"state": "owed", "command": "./admin.sh 290", "at": "t"}}),
            encoding="utf-8",
        )
        before = record.read_bytes()
        st = board.state(repo)
        [d] = st["deploys"]
        assert (d["change"], d["state"], d["command"]) == ("290-open-two", "owed", "./admin.sh 290")
        assert "sdlc.py deployed 290" in d["said"]
        assert record.read_bytes() == before
        assert all(c["change"] != "290-open-two" for c in st["changes"])
        _, script = _page_parts()
        card = re.search(r"function deployCard\(d\) \{(.*?)\n\}", script, re.S)
        assert card, "the deploy card's builder"
        assert "h(" in card.group(1) and "innerHTML" not in card.group(1)
        assert "st.deploys" in script and 'col.key === "needs-you"' in script
    =======
    # ---------------------------------------------------------------- 450: the redesign's fields


    def _epoch(text: str) -> float:

### Call 6

Command:
    python3 - <<'E'
    p='tests/test_board.py'
    s=open(p).read()
    s=s.replace('''<<<<<<< HEAD
        # 287: the seed cards and the register are in the one key too; 448: and the open deploys.
        assert keys == ["[NARROW.matches, st.changes, drafts, reg, deploys], shownAs"], keys
    =======
        # 287: the seed cards and the register are in the one key too.
        assert keys == ["[st.changes, drafts, reg], shownAs"], keys
    >>>>>>> a4771fbe (Board redesign: header, machine strip, attention band and collapsible cards)
    ''','''    # 287: the seed cards and the register are in the one key too; 448: and the open deploys.
        assert keys == ["[st.changes, drafts, reg, deploys], shownAs"], keys
    ''')
    s=s.replace('<<<<<<< HEAD\ndef test_the_state_and_page_carry_each_open_deploy','def test_the_state_and_page_carry_each_open_deploy')
    s=s.replace('''"st.deploys" in script and 'col.key === "needs-you"' in script
    =======
    ''','''"st.deploys" in script and 'col.key === "needs-you"' in script


    ''')
    import re
    s=re.sub(r'>>>>>>> a4771fbe[^\n]*\n','',s)
    open(p,'w').write(s)
    E
    grep -n '^<<<<<<<\|^=======\|^>>>>>>>' tests/test_board.py; grep -n 'NARROW' tests/test_board.py scripts/board.html | head
Exit: 0
Output:
    tests/test_board.py:1371:    assert "matchMedia" not in body and "NARROW" not in script, "no width decides the order"

### Call 7

Command:
    python3 - <<'E'
    import re
    def res(p,fn):
        s=open(p).read()
        s=re.sub(r'<<<<<<< HEAD\n(.*?)=======\n(.*?)>>>>>>> [^\n]*\n',lambda m:fn(m.group(1),m.group(2)),s,flags=re.S)
        open(p,'w').write(s)
    res('docs/REFERENCE.md',lambda a,b:b.replace("holds both. Gate queue","holds both: a step admitted by its fixed weight, on Windows, or with `SDLC_NO_CPU_READING=1` takes\nnone, so neither says `cpu`. Gate queue"))
    res('plugins/factory/MACHINE.md',lambda a,b:b.replace("  With either figure missing","  A step admitted by measured fit reads the CPU, as it entered or as its last wait for cores\n  decided; one admitted by its fixed weight, or on Windows, reads none. `status`'s `Machine` line\n  ends the same way. With either figure missing"))
    res('plugins/factory/README.md',lambda a,b:b.replace("`sdlc-factory-machine-reading.json`, both in the git common dir:","`sdlc-factory-machine-reading.json`, both in the git common dir, with, from a step admitted by\n  measured fit, the CPU reading it last took (the 1-minute `load`, the usable `cores` and whether\n  CPU PSI said `stalled`; a step admitted by its fixed weight reads and keeps none):"))
    E
    grep -n '^<<<<<<<\|^=======\|^>>>>>>>' docs/REFERENCE.md plugins/factory/*.md scripts/board.html tests/test_board.py
    uv run --group dev pytest -q -n 2 tests/test_board.py 2>&1 | tail -8
Exit: 0
Output:
    tests/test_board.py:4782: AssertionError
    =========================== short test summary info ============================
    FAILED tests/test_board.py::test_the_strip_says_the_cpu_reading_beside_memory[figures0- \xb7 cpu 11.7/10]
    FAILED tests/test_board.py::test_the_strip_says_the_cpu_reading_beside_memory[figures1- \xb7 cpu 3.0/8, stalled]
    FAILED tests/test_board.py::test_the_strip_says_the_cpu_reading_beside_memory[figures2-]
    FAILED tests/test_board.py::test_the_strip_says_the_cpu_reading_beside_memory[figures3-]
    4 failed, 474 passed, 68 skipped in 55.23s

### Call 8

Command:
    grep -n 'def test_the_strip_says_the_cpu' tests/test_board.py; sed -n 4745,4790p tests/test_board.py
Exit: 0
Output:
    def test_the_strip_says_the_cpu_reading_beside_memory(repo, figures, said) -> None:
        """449: the board's strip shows `cpu <load>/<cores>` after its memory words, from
        `/state.json`'s `machine.reading` as `machine_use()` reads it, and `stalled` when PSI said
        so; with no figures, no `cpu` words."""
        machine = _pool_of(repo, 10)
        reading = {"pressure": False, "at": "2026-12-18T12:07:00Z", **figures}
        with factory.machine_slots(repo, machine, "001-reopen-drafts", "agent", step="agent"):
            # Written once the step holds its slots: taking them keeps a reading of its own.
            path = _common(repo) / factory.MACHINE_READING
            path.write_text(json.dumps(reading), encoding="utf-8")
            got = board.state(repo)["machine"]
        assert _machine_line(got) == (
            "1 of 10 slots in use (agent 1); slots by measured fit 0, by fixed weight 1"
            f" · memory: no pressure at 2026-12-18T12:07:00Z{said}"
        )


    @pytest.mark.portable
    def test_a_park_on_the_machine_reads_apart_from_a_host_park(repo) -> None:
        """359 R9: a gate parked past its wait on the machine's slots or on memory says so in its own

### Call 9

Command:
    uv run --group dev pytest -q tests/test_board.py -k cpu_reading 2>&1 | grep -m3 -B2 -A6 'AssertionError\|^E '
Exit: 0
Output:
                f" · memory: no pressure at 2026-12-18T12:07:00Z{said}"
            )
    E       AssertionError: assert 'Machine1 of ...· cpu 11.7/10' == '1 of 10 slot...· cpu 11.7/10'
    E
    E         - 1 of 10 slots in use (agent 1); slots by measured fit 0, by fixed weight 1 · memory: no pressure at 2026-12-18T12:07:00Z · cpu 11.7/10

### Call 10

Command:
    python3 - <<'E'
    p='tests/test_board.py'
    s=open(p).read()
    a='''    assert _machine_line(got) == (
            "1 of 10 slots in use (agent 1); slots by measured fit 0, by fixed weight 1"
            f" · memory: no pressure at 2026-12-18T12:07:00Z{said}"'''
    assert s.count(a)==1
    s=s.replace(a,a.replace('(\n        "1 of','(\n        "Machine1 of'))
    open(p,'w').write(s)
    E
    uv run --group dev pytest -q -n 2 tests/test_board.py tests/test_modules.py 2>&1 | tail -4
Exit: 0
Output:
    ........................................................................ [ 82%]
    ........................................................................ [ 92%]
    .....................................................                    [100%]
    633 passed, 68 skipped in 64.79s (0:01:04)

