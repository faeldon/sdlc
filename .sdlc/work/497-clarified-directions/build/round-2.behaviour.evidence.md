# Evidence: reviews/round-2/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines. A reply's `## Evidence` cites commands; the script checks each against this record's last run of it. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 936b95a5-9079-4705-8132-2fb6a371f50e
Task: review

### Call 1

Command:
    cd <path-to-clone>/.claude/worktrees/497-clarified-directions; sed -n 8840,8900p plugins/factory/scripts/factory.py; ls .sdlc/work/497-clarified-directions; cat .sdlc/work/497-clarified-directions/build/round-2.gate.md | head -20
Exit: 75
Output:
    497-clarified-directions: the machine's slots stayed short for 302.5s, so the command didn't run

### Call 2

Command:
    cd <path-to-clone>/.claude/worktrees/497-clarified-directions; sed -n 8840,8900p plugins/factory/scripts/factory.py
Exit: 0
Output:
        except OSError as e:
            return emit({**out, "refusals": [f"the records ledger couldn't take the write: {e}"]}, 1)
        path.write_text(text, encoding="utf-8", newline="\n")
        for read in (words_path, folder / TELL_FROM_FILE):
            with suppress(OSError):  # written: a file left behind is no reason to send it twice (438)
                read.unlink()
        return emit({**out, "words": words, "clarified_from": said, "refusals": []})


    @command(
        "tell",
        "write the person's words from runs/tell.md into decisions.md, mid-run",
        arg("id"),
        arg("--to", required=True, help="`direction`, or an open finding's D<n>"),
        arg("--clarified", action="store_true",
            help="runs/tell.md holds a text the person approved as shown, and runs/tell-from.md "
                 "their own words"),
    )  # fmt: skip
    def cli_tell(root: Path, args) -> int:
        return cmd_tell(root, args.id, args.to, args.clarified)

### Call 3

Command:
    cd <path-to-clone>/.claude/worktrees/497-clarified-directions; grep -n "blank" tests/test_factory_decisions.py | head; sed -n 905,912p docs/REFERENCE.md; grep -n "are a direction" docs/REFERENCE.md; cat .sdlc/work/497-clarified-directions/checks.md | head -60
Exit: 0
Output:
    ## The queue's instructions take an approved wording

    R11: the build skill's *Words about the queue* and `orienting.md`'s *Recording instructions* say an
    instruction is recorded on the person's words or a text they approved as shown, how a clarified
    one is written, and that it is shown in one dialog; only a revert of that prose could fail it.

    ```sh
    q=$(sed -n '/^### Words about the queue/,/^## Step 4/p' plugins/factory/skills/build/SKILL.md | tr -s '[:space:]' ' ') && o=$(sed -n '/^### Recording instructions/,/^### Claude Code/p' plugins/factory/prompts/orienting.md | tr -s '[:space:]
    ```

    ## The docs name the clarified form

    R12: the factory README's two sections, REFERENCE's *A factory run's words mid-run*, the builder's
    *The person's direction* and FEATURES' `tell` and `instruct` entries name the clarified form, and
    none still gives `tell`'s old refusals alone; only a revert of those docs could fail it.

    ```sh
    d=$(awk '/^\*\*Your direction for a running build\.\*\*/,/^$/' plugins/factory/README.md | tr -s '[:space:]' ' ') && i=$(awk '/^\*\*Your instructions about the queue\.\*\*/,/^$/' plugins/factory/README.md | tr -s '[:space:]' ' ') && r=$(awk
    ```

### Call 4

Command:
    cd <path-to-clone>/.claude/worktrees/497-clarified-directions; sed -n 2476,2482p docs/REFERENCE.md; uv run --group dev pytest tests/test_factory_decisions.py -q -k "clarified" -p no:cacheprovider 2>&1 | tail -5
Exit: 0
Output:
    **A factory run's words mid-run.** Three kinds of words reach a run while it builds, each recorded
    in the change's `decisions.md`.

    - **Directions.** The person's words for a change at `stage: build`, given to the supervisor, are a
      direction, `- [x] R<n> (person, direction): <words>`, the line holding their words or, with
      `--clarified` (below), a text they approved as shown. The supervisor writes them to the change's
      `runs/tell.md` and `factory.py tell NNN --to direction` appends the line, recording a
    ..........                                                               [100%]
    10 passed, 190 deselected in 51.09s

