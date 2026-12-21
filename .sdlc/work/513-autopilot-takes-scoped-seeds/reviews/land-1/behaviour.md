VERDICT: PASS

The end-to-end path does what the spec says, up to the point where paid agent sessions would start. I ran preview and begin on a scratch repo with one ranked (`ready`) seed and one unranked (`decide`) seed, both named in `--seeds`:

- **No ranking:** `--preview` reported `needed: true`, gave no question and said which file to write.
- **With a ranking:** `shown` listed the two seeds in the ranking's order right after the goal, each with its priority, source and why. The question carried the ranking clause and `(yes / change the ranking / no)`. The unranked seed came first, ahead of the ranked bug.
- **`--begin`:** it refused with no `--ranking` and with a wrong hash. With the shown hash it began the run, printed the ranking and removed the ranking file.
- **Register and checkout:** `git status` and the register diff were empty afterwards.
- **A broken ranking:** an invalid priority and a missing candidate gave no question, and one fix-it warning for each.

I didn't run `autopilot --run`, which starts paid agent sessions. For the planner's order check, the run under a ranking and the summary, I ran the change's named tests: 6 passed.

## Notes

- **checks.md.** I ran none of them. I read each section against the diff of the files it looks at:
  - `planner-reads-the-ranking`: I expect it to pass. The planner's doc has all three phrases.
  - `readme-autopilot-takes-named-seeds`: I expect it to pass. *What it takes* and *How it plans* hold all four strings.
  - `agents-md-ninth-write`: I expect it to pass. *Writes before a WAIT* says nine and names the ranking file, and the next paragraph says "outside the nine above".
- **Gate.** The gate record I found, `build/round-1.gate.md`, is PASS with `Scope: round`. I did not rerun it.
- **Not run.** A real `autopilot --run` under a ranking, and the skill's dialog with `change the ranking`. The spec leaves both to the person.

## Evidence

The second command wrote the script that the third one ran. That script uses `setup.sh` and `rank.sh`, which earlier calls wrote in the same scratch directory: a three-seed register, `[autopilot] enabled = true`, and a two-line ranking. The last command is the broken-ranking case.

```
$ uv run --group dev pytest tests/test_autopilot.py -q -p no:cacheprovider -k "planner_keeps or approved_order or ranked_run or summary_lists or drafts_the_ranking or grants_no_other or quotes_the_preview"
$ cat > "$TMPDIR/b513/e2e.sh" <<'EOF'
B="$TMPDIR/b513"
F=<path-to-clone>/.claude/worktrees/513-autopilot-takes-scoped-seeds/plugins/factory/scripts/factory.py
A="--usd 5 --hours 1 --goal theme:drafts --seeds 2026-11-21-1 2026-11-21-3"
sh "$B/setup.sh" "$B/e2e" && cd "$B/e2e" || exit 1
show() { python3 -I -c 'import json,sys; d=json.load(sys.stdin); print("needed", d["ranking"]["needed"], "hash", d["ranking"]["hash"]); print("question", d["question"]); print("warnings", d["warnings"]); print(d["shown"].split("Bounds:")[0])'; }
echo "== preview, no ranking"; uv run --quiet --script $F autopilot --preview $A | show
sh "$B/rank.sh" "$B/e2e"
echo "== preview, ranking"; uv run --quiet --script $F autopilot --preview $A | show
H=$(shasum -a 256 .sdlc/reports/autopilot-ranking.md | cut -d' ' -f1)
echo "== begin, no --ranking"; uv run --quiet --script $F autopilot --begin $A; echo "exit $?"
echo "== begin, wrong hash"; uv run --quiet --script $F autopilot --begin $A --ranking 0000000000000000000000000000000000000000000000000000000000000000; echo "exit $?"
echo "== begin, shown hash $H"; uv run --quiet --script $F autopilot --begin $A --ranking $H; echo "exit $?"
echo "== after"; ls .sdlc/reports; git status --short; echo "register diff:"; git diff --stat -- .sdlc/work/inbox.md
EOF
sh "$TMPDIR/b513/e2e.sh"
$ cd "$TMPDIR/b513" && sh setup.sh "$TMPDIR/b513/repo2" && sh rank.sh "$TMPDIR/b513/repo2" && cd repo2 && printf '1. 2026-11-21-1 — urgent — named — x\n' > .sdlc/reports/autopilot-ranking.md && uv run --quiet --script <path-to-clone>/.claude/worktrees/513-autopilot-takes-scoped-seeds/plugins/factory/scripts/factory.py autopilot --preview --usd 5 --hours 1 --seeds 2026-11-21-1 2026-11-21-3 | python3 -I -c 'import json,sys; d=json.load(sys.stdin); print(d["question"]); print(d["warnings"])'
```
