Doc searches and acceptance checks rerun, and the full gate is green. Here is the full report again.

# 607: build round 1

Piped test runs (`pytest … | tail`) now count as evidence when the factory recorded each pipe stage's exit. A red `pytest` behind a green `tail` is judged red. Calls with no recorded stage exits are judged exactly as before. In this session the full gate passed through `factory.py check 607` (10342 passed, 89 skipped). The remote gate couldn't run because the mirror's workflow file differs, so the check ran on this machine. Both `checks.md` checks passed through `sdlc.py accept 607`.

One thing to know first: in the first session I ran the gate through `| tail`. It looked green but was red. A second run without the pipe showed the failure, which is the exact problem this change fixes.

## Slices built, in plan order

1. **Matching a line to its call (R5)**, in `evidence.py`:
   - `stage_key()` is the first 16 hex characters of the command's sha256.
   - `staged_calls()` gives a call the first unused line with its key, but only when that line agrees with the call's exit.
2. **The record (R6):** a call with stage exits gets a `Stages: <exit> …` line after its `Exit:` line, and the reader reads it back. A call without stage exits is written byte for byte as before, and every committed fixture reads back with none.
3. **The judge (R7, R8, R9):**
   - `_final_stages()` decides when stage exits apply: no compound command, one exit per stage, and the final pipe known to have run last.
   - `_run_in()` judges one cited stage by its own exit. Several stages in a row (including the whole pipe or the whole call) are judged by the first one.
   - The pipe refusal keeps the `CITED_PART_RUN` prefix. It now says the stage exits weren't recorded and to run the command without the pipe. It no longer offers `set -o pipefail`.
4. **The capture (R1, R2, R3)**, in `factory.py`:
   - `_tool_parts()` parses the Bash tool's script once, and `tool_command()` now uses it.
   - `staged_script()` rebuilds the script with the capture inside the `eval`'s word. It reads `PIPESTATUS` in bash and `pipestatus` in zsh.
   - `cmd_command_run(…, stages)` runs the rebuilt script on both the held path and the slot-free path. Everything it decides (slot-free or not, the log line, the size) is read from the script as handed, not the rebuilt one.
   - `command-run` takes a new `--stages` flag.
   - `_agent_shell_path()` is split out of `_agent_shell()` so `command-run` can tell bash from zsh.
   - Refactor: `_final_start()` and `_compound()` are shared by `capture_joiner()` and `_final_stages()`.
5. **The session (R4):** `_claude()` creates an empty `sdlc-factory-command-stages-<key>.txt` before the session and names it in the wrapper. When the session ends, it reads the file and removes it, on every way out. A fallback session's calls carry `stages: None`.
6. **The whole path (R12):** one test runs a real failing command through `command-run`, the stream reader, `staged_calls()`, the record and the judge.
7. **Prompts and docs (R10, R11):**
   - 582's rule is reworded in `builder.md` and `resolver.md`.
   - `evidence.py`'s docstring gains a section, *A pipe's stage exits (607)*.
   - In the factory README, the *Shown, not said* and *Per-command slots* bullets are updated, and so is the `command-run` entry in `docs/FEATURES.md`.
   - `checks.md` has both sections.
   - `EVIDENCE_NAMES` lists the new names.
   - The pinned prompt text in `test_the_evidence_prompts_ask_for_citations`, and the old refusal words in two tests, are updated as R9 and R10 require.

## How each requirement's test was shown to fail

Each break was a small edit, put back afterwards.

- **R1:** with `command-run` handing over the script unchanged, `test_a_piped_call_records_its_stage_exits` went red (the stage file was empty). With the split check switched off, `test_no_stage_line_for_a_shape_it_cant_read` went red (a command ending in a comment got a capture).
- **R2:** joining the capture with a newline made `test_a_staged_command_behaves_as_it_would[set -x; echo a | cat-zsh]` red. It stayed red after the stderr-order fix below.
- **R3:** sizing the rebuilt script instead of the original made `test_what_command_run_decides_reads_the_script_as_handed` red.
- **R4:** leaving the stage file in place made `test_no_stage_file_is_left_after_a_session[ok/failed]` red.
- **R5:** making `_agrees()` accept everything made `test_stage_lines_go_to_the_calls_they_belong_to` red.
- **R6:** dropping the `Stages:` read made `test_a_calls_stages_round_trip_through_the_record` red.
- **R7:**
  - With `_final_stages()` never applying, `test_a_recorded_stage_exit_judges_its_citation` went red.
  - With the "ran last" guard removed, `test_stage_exits_dont_apply_where_the_pipe_may_not_have_run_last` went red.
  - Removing the compound-command guard did not make that test fail at first, so I added a case with a shell keyword. It then went red.
- **R8:** making the whole pipe's exit always 0 made `test_with_no_stages_a_pipe_judges_as_before` red.
- **R9:** the updated `test_a_piped_part_says_how_to_cite_it` and `test_a_cited_part_has_no_better_exit_than_the_call_s` were red against the old words before the code changed.
- **R10, R11:** proved by the two `checks.md` sections, both passing through `sdlc.py accept 607`.
- **R12:** dropping the `Stages:` write made the end-to-end test red: the failing command was refused as `part-run` instead of judged `exited 1`.
- **R13:** proved by the gate.

## The red gate, and its fix

The failing test was `test_a_staged_command_behaves_as_it_would[set -x; echo a | cat-bash]`, on the remote Linux runner. Under `set -x`, the two stages of a pipe write their trace lines at the same moment, so `++ echo a` and `++ cat` can come out in either order, even between two plain runs. That was a race in my test, not a change in behaviour. The test now compares stderr lines in any order and says why. Three local reruns passed, and the newline-join break still fails it.

## Where I departed from the spec

- **The capture joins with `;`, not a new line.** I tried a new line by hand first. A newline inside the `eval` shifts the outer script's line numbers in both shells: zsh's `set -x` trace of the `pwd -P` after it reads `+zsh:2>` instead of `+zsh:1>`, and bash's `$LINENO` shifts too. R2 forbids that. So the capture goes on the command's last line, and only where the parser reads it as one more command after `;`. A command ending in a comment, a heredoc's closing line or a backslash gets no capture and is refused as it is today. This is recorded in `plan.md` and raised as a decision below.
- **R1's `(exit 3) | cat` example can't be captured.** `(…)` is a subshell, which R1's own rule keeps whole. The test uses `sh -c 'exit 3' | cat` instead.
- **Some commands also get no capture:** a compound command, where the judge never uses stage exits and an unfinished `if … then` would give a different syntax error; and any command using `trap`, a rule that also covers zsh's `TRAPZERR`.

## Other notes

- `plan.md` replaces the scaffold. Beyond the above, it notes that a stage line that disagrees with a call stays free for the next run of the same command.
- Nothing is left in `notes.md`.
- No other doc restates `command-run`'s flags or the old refusal words. The only doc that names the per-session files is the factory README's *Per-command slots* bullet, which now lists the stage file. The searches are cited below. Both negated searches were rerun on their own in this session and found nothing (exit 1).
- In the first session I used `sed -i ''` once to add an import, against the instructions. It's the BSD form with an empty suffix, and `git status` shows no stray file.
- The spec's checks for a person need a paid factory build after this lands, so there is no `- PERSON:` line for the landing.
- No `- SKIP REVIEW:` lines: the diff changes how every agent command runs, so the test and behaviour reviews are both needed.
- `- UNTESTABLE: none`

- DECISION: [default: spec] Join the stage capture to the agent's command with `;` on its last line instead of on a new line, so commands ending in a comment, a heredoc's closing line or a backslash get no capture? Going ahead with `;` unless told otherwise.
  - OPTION: `;` on the last line — output stays byte-identical in bash and zsh, `set -x` traces included; pipes ending in a heredoc or comment stay refused as today
  - OPTION: a new line, as the spec says — every pipe gets a capture; after the eval, zsh's `set -x` trace shows a line number one higher, and so does a bash `PS4` that reads `$LINENO`, which R2 forbids
  - WHY: R2 requires the same stderr bytes, and the new-line form fails that in zsh, the shell this machine's agents run in
- DECISION: [default: spec] When a call's first matching stage line disagrees with its exit, leave that line for the next run of the same command rather than using it up? Going ahead with leaving it.
  - OPTION: leave it — a run whose capture `set -e` stopped doesn't take the next run's line; a stage line is only ever used by a call it agrees with
  - OPTION: use it up — simpler to state; a run with no line of its own makes the next run lose its line
  - WHY: R5 says a line is attached only when it agrees; using up a line nobody was given loses evidence for nothing

## Evidence

```
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 607
$ uv run --quiet --script scripts/sdlc.py accept 607
$ ! git grep -n -e "--log" -e "command-log-" -e "COMMAND_LOG" -- docs README.md plugins/factory/README.md AGENTS.md
$ ! git grep -n "or after \`set -o pipefail\`" -- docs README.md plugins AGENTS.md
$ git grep -n "sdlc-factory-command-" -- docs README.md plugins/factory/README.md AGENTS.md
```
