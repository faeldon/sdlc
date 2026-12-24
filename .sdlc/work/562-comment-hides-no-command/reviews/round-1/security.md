VERDICT: PASS

- FINDING: Change 560 (`.claude/worktrees/560-read-only-commands-hold-no-slot`) has `factory.py:slot_free()` call `landing._simple_commands(command)` and then refuse any word starting with `#`. This change makes reading comments the default (`comments=True`), so after both land the splitter will already have dropped every comment-starting `#` word before 560 looks for one. 560's refusal will never fire again, though its code stays. This is safe: the parts 560 judges are what the shell actually runs, and `slot_free` grants no permission. But 560's spec says its refusal stays, and this change's constraint says it "doesn't rely on it or remove it". The two specs should agree on whichever lands second: either 560 passes `comments=False` to keep its rule alive, or it drops the rule as made redundant by 562.

## Notes

**Trust boundary.** `checks.md` may be written by an agent, so it is untrusted text. `read_only_command()` decides whether `precheck`, the landing loop and autopilot's step at `autopilot.py:1074` run a check unattended through `sh -c`. The danger is that the list judges a different set of commands from the ones the shell runs (tampering, then elevation of privilege). The fix is right only if the comments-on reading matches the shell's parse, or errs towards refusing where they differ.

**What I checked against the shell:**
- **The repro is real.** I ran `true # it's` / `echo RUNS` / `# '` under `sh -c` and it prints `RUNS`, so the old splitter really did let an unseen command run. It is now refused, naming `rm`.
- **Where a comment can start.** The shell starts a comment at a `#` that begins a word: after a space, a tab, a newline, or one of `; | & ( ) < >`. The change covers space, tab, newline, `;`, `|` and `&`. The other four can't come before a `#` in a text that passes, because each is refused at its own index in either reading.
- **Quotes and words.** Inside either kind of quote, or after a closing quote (`"a"#`, `''#`), a `#` is part of a word, and the change treats it so.
- **What the list passes that the shell reads otherwise.** I tried shapes where the list's word split and the shell's differ. Two passed:
  - `true\r#'⏎echo HIDDEN⏎'`: the shell runs it as one program name and gets "command not found", exit 127. The hidden line never runs.
  - `true "a"#'…'`: the hidden text reaches the shell only as an argument to `true`.
- **Other shapes.**
  - `&&#'…`, `||#'…` and `|#'…` are refused (a quote left open, or an empty command).
  - A backslash before a newline inside a comment doesn't join the next line, because a backslash means nothing inside a comment. The next line is judged on its own and refused.
- **Nothing the list refused before passes now.** `read_only_command()` runs the old reading as well (`comments=False`). It judges the old reading's commands alongside the new one's and returns the old reading's error last. So any text the old code refused, the new code still refuses, possibly with a different reason. That holds the spec's constraint, and D1 records the trade-off: a harmless `true # it's` still waits for a person.
- **Callers.** The only caller is `read_only_command()`, which `precheck`, the landing loop and autopilot use. Nothing in this tree calls the splitter directly.
- **Gate.** `build/round-1.gate.md` is PASS (`./check.sh --round`, exit 0, tree unchanged). I didn't run the gate myself.

**Done well:** reading the text both ways shuts the hole without loosening anything, and the new tests pin both directions:
- the hidden-command variants (`"`, tab, `\r\n`, after `&&`, a comment on the last line);
- comments whose text the list refused before, which it still refuses;
- the shell's blanks, including the `\v` case.

There are no Critical, High or Medium findings, and no nits.
