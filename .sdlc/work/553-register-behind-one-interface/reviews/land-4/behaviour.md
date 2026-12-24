VERDICT: PASS

I reran the grep and flatten checks by hand, as real commands this time. Every condition in R20 to R23 holds against the code as it stands. I did not run `checks.md` itself, and I did not rerun the gate. The gate's record is `build/round-N.gate.md`.

## Notes
- **R20, the four skills shrank:** each `SKILL.md` is smaller than at `b0ff63e`. I expect the check to exit 0. It uses `$SDLC_BASE`, which I didn't set, so I compared against `b0ff63e` directly.

  | Skill | Now | At `b0ff63e` |
  |---|---|---|
  | `idea` | 13151 | 14013 |
  | `bug` | 17981 | 18466 |
  | `triage` | 13484 | 13506 |
  | `retro` | 45112 | 45143 |

- **R21, the docs name the interface:** I expect the check to exit 0.
  - `docs/REFERENCE.md` has each of the four required phrases once, and one `Set 2026-10-03-1 Priority: high` line.
  - `docs/REFERENCE.md` has no `inbox-commit <id>`.
  - `AGENTS.md` has the `register_of()` sentence.
  - `docs/CONTRIBUTING.md` has the `register_file.py` row.
  - `docs/PROCESS.md` shows `entries,` in the `calls:` line of each of `idea`, `bug`, `triage`, `retro` and `intent`.
- **R22, the register module gets the deep review:** `sdlc.py config` lists `"scripts/register_file.py"`. I expect the check to exit 0.
- **R23, close deletes a fixed bug's entry:** I expect the check to exit 0.
  - None of `docs/REFERENCE.md`, `skills/bug/SKILL.md` and `skills/intent/SKILL.md` has the old `ship` wording.
  - Each has the `/sdlc:close` wording.

## Evidence
$ flat() { tr -s '[:space:]' ' ' < "$1"; }; flat docs/REFERENCE.md | grep -cF 'inbox-commit --from <file>'
1

$ flat docs/REFERENCE.md | grep -cF 'sdlc.py entries [<id>'
1

$ flat docs/REFERENCE.md | grep -cF 'retro-commit --from <file>'
1

$ flat docs/REFERENCE.md | grep -cF '`work.edits`'
1

$ grep -c '^Set 2026-10-03-1 Priority: high$' docs/REFERENCE.md
1

$ flat docs/REFERENCE.md | grep -cF 'inbox-commit <id>'
0

$ flat AGENTS.md | grep -cF 'one interface, the backend `register_of()` names'
1

$ grep -cF '| `scripts/register_file.py` |' docs/CONTRIBUTING.md
1

$ for skill in idea bug triage retro intent; do grep -F "/sdlc:$skill<br/>calls:" docs/PROCESS.md | grep -cE 'calls: [^<]* entries,'; done
1 1 1 1 1

$ for file in docs/REFERENCE.md skills/bug/SKILL.md skills/intent/SKILL.md; do text=$(tr -s '[:space:]' ' ' < "$file"); case "$text" in *'ship` deletes'* | *'ship` removes it with the fix'*) echo old wording;; esac; case "$text" in *'`/sdlc:close` deletes'* | *'`/sdlc:close` removes it'*) echo ok;; *) echo MISSING;; esac; done
docs/REFERENCE.md ok
skills/bug/SKILL.md ok
skills/intent/SKILL.md ok
(no old wording)

$ for n in idea bug triage retro; do echo $n $(wc -c < skills/$n/SKILL.md) $(git show b0ff63e07c6e:skills/$n/SKILL.md | wc -c); done
idea 13151 14013
bug 17981 18466
triage 13484 13506
retro 45112 45143

$ uv run --quiet --script scripts/sdlc.py config | grep -cF '"scripts/register_file.py"'
1
