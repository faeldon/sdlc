VERDICT: CHANGES

- CHANGE: scripts/guard.py:96: the guard denies a skill's own write steps after the person types the skill. Real sessions record a typed command as `<command-message>sdlc:intent</command-message>` followed by `<command-name>/…`, but `metrics.COMMAND_RE` only matches `<command-name>/` at the start of the text, so `active_skill()` skips the typed command. With that shape, `sdlc.py new` after `/sdlc:intent` prints `deny`, while spec R5 says it prints nothing. All 112 typed `sdlc` commands in this machine's transcripts have this shape, so every skill run would be refused at its first write. Fix: allow the leading `<command-message>` block, for other plugins' commands too so they still end the span, and add that real shape to the R5 and R6 tests in `tests/test_guard.py`, which only build the `<command-name>`-first shape.

## Notes

- **End-to-end path:** I ran `guard.py` as the hook runs it, on a `new` step, with a one-entry transcript in each shape. The real shape was denied. The shape the tests build printed nothing, which is why all 47 tests in `tests/test_guard.py` pass.
- **Other paths:** `ls` printed nothing. `sdlc.py drift` lists nothing under `breaking`, `refresh` or `report`.
- **`checks.md`, *User-only steps are documented* (read, not run):** I expect it to pass. Each sentence it looks for is in the diff of `guide/process.md`, `skills/setup/drafts.md`, `docs/REFERENCE.md`, `AGENTS.md` and `docs/FEATURES.md`, and `git grep` found no remaining "the plugin's one hook". It only checks the docs, so it can't catch the failure above.
- **Gate:** `build/round-1.gate.md` records a pass with `Scope: round` (`./round-check.sh`). I did not run the gate or the whole suite.
- **Not run:** spec Verification 1–6 need a live session with the person. Check 2 (`/sdlc:intent`, then `new` with no extra prompt) would fail on the code as it stands.
- **Worth knowing, follows from R7 as written:** `STEP_RE` matches anywhere in a command, so a `grep` or commit message containing `sdlc.py new` is also denied outside `/sdlc:intent`. I read this from the code and did not run it.

## Evidence

$ python3 -I - "$PWD" <<'EOF'
import json, subprocess, sys, tempfile
from pathlib import Path

root = Path(sys.argv[1])
name = "<command-name>/sdlc:intent</command-name>"
args = "<command-args>reopen drafts</command-args>"
shapes = {
    "typed, as real sessions record it (command-message first)":
        f"<command-message>sdlc:intent</command-message>\n{name}\n{args}",
    "typed, as the tests build it (command-name first)": f"{name}\n{args}",
}
with tempfile.TemporaryDirectory() as tmp:
    for label, text in shapes.items():
        t = Path(tmp) / "s.jsonl"
        t.write_text(json.dumps({"type": "user", "message": {"role": "user", "content": text}}) + "\n")
        hook = {"tool_name": "Bash", "transcript_path": str(t), "tool_input": {
            "command": f'uv run --quiet --script "{root}"/scripts/sdlc.py new reopen-drafts'}}
        r = subprocess.run(["uv", "run", "--quiet", "--script", str(root / "scripts/guard.py")],
                           input=json.dumps(hook), capture_output=True, encoding="utf-8")
        print(f"{label}: exit {r.returncode}: {r.stdout.strip() or '(nothing printed)'}")
EOF

$ python3 -I - <<'EOF'
import collections, json, re
from pathlib import Path

count = collections.Counter()
for f in (Path.home() / ".claude" / "projects").glob("*/*.jsonl"):
    for line in f.open(errors="replace"):
        if "<command-name>/sdlc" not in line:
            continue
        try:
            e = json.loads(line)
        except ValueError:
            continue
        if e.get("type") != "user" or e.get("isMeta"):
            continue
        c = (e.get("message") or {}).get("content")
        t = c if isinstance(c, str) else " ".join(
            b.get("text", "") for b in c or [] if isinstance(b, dict) and b.get("type") == "text")
        first = re.match(r"\s*<(command-[a-z]+)>", t)
        if first and re.search(r"<command-name>/sdlc[^<]*</command-name>", t):
            count[first[1]] += 1
print("typed sdlc commands in real transcripts, by their first tag:", dict(count))
EOF

$ uv run --group dev pytest -q -n 1 tests/test_guard.py

$ uv run --quiet --script scripts/sdlc.py drift

$ echo '{"tool_name":"Bash","tool_input":{"command":"ls"}}' | uv run --quiet --script scripts/guard.py
