# Findings

> What 607's review at ship found: ship's own four passes, read with four finders, each finding
> checked by an adversarial verifier that reproduced it, and the docs reviewer.
> Behaviour check: ran
> Docs review: ran

## F1. [important] [correctness] A sub-agent's or a background run's stage line can turn the main agent's red run green

`staged_calls()` gives each call the first unused line of its key that agrees with its exit. Two kinds of line have no call in `calls` to use them up: a `run_in_background` call (its exit stays None, so it is skipped, but its capture writes a line) and a sub-agent's call (`session_calls()` leaves it out; the builder has `Agent(Explore, Plan)`). When both runs end in a green `tail`, both exits are 0, so the agreement check passes the earlier green line to the later red run, where the record before 607 refused it.

Evidence: plugins/factory/scripts/evidence.py:514; reproduced with C = `uv run pytest -q 2>&1 | tail -5`, stage text `K 0 0` then `K 1 0`: calls [background, exit 0] got [None, [0, 0]], and citing `uv run pytest -q` passed; a sub-agent shape (one call, exit 0) got [0, 0] and passed. The real run's `1 0` line was left unused.
Class: a false green from state no call accounts for; the spec's "the agreement check guards a sub-agent line" holds only when the exits differ.
Disposition: fixed

## F2. [important] [correctness] The rebuilt script trusts a parse the shell doesn't share, so a syntax error's stderr changes

`staged_script()` joins the capture onto the command's last line after `capture_joiner()` checks only that `_split()` reads the joined text. For a command whose last line the shell can't parse (`echo a | cat >`, `cat 2>`, `echo a | ! cat`), the shell reads the error together with the capture: bash reports `` unexpected token `;' `` and prints the whole joined line, the capture's code and the stage file's path, where the bare script says `` `newline' ``; zsh's error names a `;` the agent never wrote. R2 requires the same stderr. The same class: the eval word is rebuilt from Python `shlex`'s parse of it, so a double-quoted word (`eval "echo \$HOME | cat"`, a quoting Claude Code doesn't use today) would be rebuilt to run `echo \$HOME`, changing the output.

Evidence: plugins/factory/scripts/factory.py:10134 and :10328; the syntax cases reproduced in /bin/bash 3.2 and /bin/zsh 5.9 through `staged_script()` against the fixture's script shape; the double-quoted word through `_tool_parts()` and `staged_script()`.
Class: a reader of what an agent writes, built for one shape (REVIEW.md): the split's, and `shlex`'s, reading taken for the shell's.
Disposition: fixed

## F3. [important] [correctness] Two of the new checks can't fail: R2's exit in bash, and R6's "no stages, today's bytes"

In `STAGED_ALIKE`, the one captured pipe whose last stage exits non-zero is `set -e; echo a | false`, and in bash errexit ends it before the capture: with the capture's exit restore removed, only that zsh case fails, so where zsh isn't installed (the tests skip it) a capture that turned every red pipe green would pass. In `test_a_calls_stages_round_trip_through_the_record`, the "today's bytes" assertion compares `plain` with a copy that strips a `stages` key `plain` never has, so it compares two equal inputs.

Evidence: tests/test_machine.py:5365; tests/test_evidence_record.py:2686 (`_call()` at :684 returns no `stages` key); the restore's removal reproduced against a copy of `staged_script()`.
Class: a test that passes without the code.
Disposition: fixed

## F4. [nit] [context] evidence.py's docstring says a `;` before the pipe is refused, four lines after saying a pipe after `;` is read

The new *A pipe's stage exits* paragraph ends "A `;` before it, a background run and a call the split keeps whole are refused as ever", while `_final_stages()` reads a pipe after `;`, as the paragraph said above. What stays refused is a cited command before a `;`.

Evidence: plugins/factory/scripts/evidence.py:113 against :107
Class: wording that reverses a rule.
Disposition: fixed
By: ship-docs

## F5. [nit] [context] `_agent_shell()` and `_run_unheld()` still say the script runs as Claude Code wrote it

`cmd_command_run()` now hands both the staged script. Output, exit and cwd stay the same (R2), but the claim about the script's text is no longer true.

Evidence: plugins/factory/scripts/factory.py:10071 and :10296, against :10328
Class: docstrings left behind by a change in what a function is handed.
Disposition: fixed
By: ship-docs

## F6. [nit] [correctness] A stage line is written in three `printf` calls, so piped calls running at once garble each other's lines

The key, the exits and the newline are three writes to the file the session shares. 40 shells appending at once left about a fifth of 8,000 lines malformed in bash and zsh alike. `STAGE_LINE_RE` drops a malformed line, so the call falls back to the `part-run` refusal, the mend this change removes.

Evidence: plugins/factory/scripts/factory.py:10156
Class: concurrency on shared per-session state.
Disposition: fixed

## F7. [nit] [contract] `capture_joiner()` skips any command holding the letters `trap`, not the word

`"trap" in command.lower()` also matches `bootstrap` or `strap`, so `pytest tests/test_bootstrap.py | tail -5` is never captured, where R1 says "holds the word `trap`".

Evidence: plugins/factory/scripts/evidence.py:493
Class: a rule wider than its spec; safe, since the call is refused as before 607.
Disposition: fixed

## F8. [nit] [context] The prompts say stage exits are recorded for each call, and the refusal says "weren't recorded" where they were but don't apply

builder.md and resolver.md say the factory records a pipe's stage exits "for each call it runs through its command wrapper", but `capture_joiner()` writes none for a pipe ending in a comment, a heredoc pipe, or a call holding a compound word. And a call whose final pipe follows `||`, or `&&` in a red call, carries `Stages:` that `_final_stages()` declines, yet the refusal says they "weren't recorded". The advice, run it unpiped, is right in every case, so a rare shape costs one mend.

Evidence: plugins/factory/agents/builder.md:346; plugins/factory/agents/resolver.md:74; plugins/factory/scripts/evidence.py:1465
Class: a new rule stated without its exceptions.
Disposition: fixed
By: ship-docs

## F9. [pre-existing] [correctness] An untold piped run can let a red producer pass

`_expected_run()` takes the latest run whose exit is told, so an earlier green `pytest -q` outranks a later `pytest -q 2>&1 | tail -5` whose stage exits weren't recorded; and a cited pipe that isn't the call's final pipeline (`pytest -q | tail -5 && ruff check . | tail -1`, citing `pytest -q | tail -5`) is judged by its last stage. Both pass a red pytest at HEAD and with this diff; 607 narrows the first where stages exist.

Evidence: plugins/factory/scripts/evidence.py:1101; driven on HEAD's and the worktree's module alike.
Class: a false green from a run whose exit isn't told.
Disposition: recorded

## F10. [nit] [correctness] F1's count rule drops a rerun's stages after an identical call that never ran

`want` counts every call of a key, `timed` only those with an exit, so a call Claude Code denied or cancelled (`_refused()`), which never reached `command-run` and wrote no line, leaves its rerun with no stages: a red producer is then refused as `part-run` rather than `exited 1`, a mend. Evidence is lost, never passed.

Evidence: plugins/factory/scripts/evidence.py:536; `staged_calls([denied P, P exit 0], "K 1 0")` gives [None, None], where before F1's fix the rerun got [1, 0].
Class: a rule wider than its cause.
Disposition: fixed

## F11. [nit] [correctness] A run that went unstaged can still take a sub-agent's identical line

Staging now also needs `_shell_parses()`, False on a fork failure or a 10 s stall, so one run of a command can go unstaged while a sub-agent's byte-identical run writes `K 0 0`: the counts balance and the main call takes it, a red producer behind a green tail read green. It needs a failed `-n` run, a sub-agent running the same command, and the two exits to differ.

Evidence: plugins/factory/scripts/factory.py:10349; `staged_calls([P exit 0], "K 0 0")` gives [[0, 0]] with no line of its own.
Class: a false green from state no call accounts for (F1's, narrowed).
Disposition: fixed

## F12. [nit] [correctness] zsh's `-n` exits 1 for a negated pipe, so in zsh `! a | b` never gets its capture

`_shell_parses()` reads `-n`'s exit, but zsh applies `!` to the pipeline it didn't run: `zsh -n -c '! grep x f | wc -l'` exits 1 with no error, where bash exits 0. In zsh, the shell agents here run in, R7's `! grep x f | wc -l` gets no stage line and falls back to the refusal.

Evidence: plugins/factory/scripts/factory.py:10180; zsh 5.9: `! true` and `! grep x f | wc -l` exit 1 with empty stderr, `echo a | cat >` exits 1 with `parse error near` on stderr.
Class: a shell's answer read for what it doesn't say.
Disposition: fixed

## F13. [nit] [correctness] bash's `set -v`, or an alias on `for` or `do`, on an earlier line reaches the capture

bash reads an eval's word command by command, so `set -v` on an earlier line echoes the joined line, the capture and the stage file's path, to stderr, and `alias for=…` with `expand_aliases` turns the capture into a syntax error (exit 1 where the bare run exits 0). zsh parses the word whole and is unaffected. Each needs it in the agent's own multi-line command.

Evidence: plugins/factory/scripts/factory.py:10159; reproduced in /bin/bash 3.2 through `staged_script()` and `_shell_parses()`.
Class: a shell option set inside the command it is joined to.
Disposition: fixed

## F14. [nit] [correctness] command-run now reads the agent's command before it knows a capture follows, and a word `shlex` can't split stops the call

F11's fix moved `tool_command()` out of the `staged != command` guard, so it runs for every Bash call told a stage file, and raises `ValueError` on an eval word `shlex` can't close (an ANSI-C `$'…'` quote), which nothing catches: the agent's command never runs. Claude Code quotes the word plainly today, which `shlex` always reads.

Evidence: plugins/factory/scripts/factory.py:10359; `eval $'echo \'a\' | cat' < /dev/null && pwd -P >| /dev/null` raises `No closing quotation` from `cmd_command_run()`, where bash runs it with exit 0.
Class: a guard lost when code moved out of a short-circuit.
Disposition: recorded

## F15. [nit] [correctness] A run that wrote no line of its own can take another run's line

`staged_calls()` hands out readable lines in order, so a run whose capture never wrote (errexit stopped it, or it ran without its capture and left its key alone) can take the next run's line, or a sub-agent's of the same command, when the exits agree: a whole-pipe citation of the later run then passes on a red producer, and the record shows `Stages:` on a run whose pipe never ran.

Evidence: plugins/factory/scripts/evidence.py:541; `[P exit 2, P exit 0]` with `K 2 0` give `[[2, 0], None]`, and `K\nK 1 0` with `[exit 1, exit 0]` give `[[1, 0], None]`.
Class: a false green from state no call accounts for (F1's and F11's).
Disposition: recorded

## F16. [nit] [correctness] F10's count leaves out only calls Claude Code refused, so a rerun after a hook's refusal still loses its line

A call a PreToolUse hook refused never reached `command-run` either, but `_refused()` is false for it, so `want` counts it and its rerun gets no stages: a red producer is refused as a part-run, a mend. Evidence is lost, never passed.

Evidence: plugins/factory/scripts/evidence.py:544; `staged_calls([hook-refused P, P exit 0], "K 1 0")` gives `[None, None]`.
Class: a fix narrower than its cause (F10's).
Disposition: recorded

## F17. [nit] [correctness] `READING_RE` reads only the first option word after `set`, so `set -e -v` still gets a capture

`set -e -v`, `set -x -v`, `set -euo pipefail -o verbose` and `shopt -o -s verbose` turn `verbose` on past the first option word, so bash still echoes the capture's text, and the stage file's path, to stderr.

Evidence: plugins/factory/scripts/evidence.py:489; each gets joiner `;`, and its staged run's stderr echoes the capture where the bare run's doesn't.
Class: a pattern narrower than the syntax it matches.
Disposition: recorded

## Evidence

The behaviour check ran the spec's path through the real CLI: a Bash-tool-shaped script (the
captured fixture's prefix) run directly in bash and through `command-run`, then its stage line
attached, written to a record, read back and judged.

$ bash -c "$(cat red.sh)"   # eval 'cat missing.txt | wc -l'
    stderr: cat: missing.txt: No such file or directory
    stdout:        0

$ uv run --quiet --script plugins/factory/scripts/factory.py command-run --root <worktree> --change 607-piped-runs-count-as-evidence --stages stages.txt -- "$(cat red-run.sh)"
    stdout same: yes  stderr same: yes  cwd same: yes
    stage file: 135739c76a6d9c2a 1 0   (sha256 key of the command: 135739c76a6d9c2a)

$ uv run python judge.py <worktree> stages.txt   # staged_calls, evidence_run_text, read_evidence_record, _run_in, _wrong
    attached stages: [1, 0]
    Exit: 0 / Stages: 1 0, read back as [1, 0]
    cite 'cat missing.txt': its last run exited 1
    cite 'cat missing.txt | wc -l': its last run exited 1
    cite 'wc -l': passes

$ uv run --quiet --script plugins/factory/scripts/factory.py command-run --root <worktree> --change 607-piped-runs-count-as-evidence --stages stages2.txt -- "$(cat g2.sh)"   # eval 'echo ok | wc -l'
           1
    stage file: d6c0182ad8d455aa 0 0
    cite 'echo ok', 'echo ok | wc -l', 'wc -l': each passes

$ git status --short
    the same before and after: the check wrote nothing in the worktree
