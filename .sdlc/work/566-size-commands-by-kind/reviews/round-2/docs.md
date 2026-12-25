VERDICT: PASS

The docs match the diff, and I found no stale lines. These are the checks behind that:
- The docs name the `suite` and `small` kinds, and say a suite counts the history's older `command` rows. They also name the `cores reserved` cause and the new `waiting for cores (… reserved, load …)` wording. All of that matches the code and `command_kind()`.
- The docs word the `-n` rule as "`-n` above 1", which matches the code's `-n` handling, `auto` included.
- `docs/REFERENCE.md` has `cores reserved` in the gate-queue cause list. The old `cores busy` is gone from every doc I read.
- The pytest path and option parsing from the code findings changes what counts as a test path. Neither README.md nor MACHINE.md names that rule, so the docs stay true either way.

## Notes
- NIT: plugins/factory/MACHINE.md:~50-60: the added `command_kind()` paragraph runs past the wrapped line width, and the line after "fixed weight." is long. Reflow it. {docs S low}
- NIT: plugins/factory/README.md:~436 and ~470: the new `command_kind()` sentences make over-long lines. The `waiting for cores (1.0 of 10 reserved, load 9.5; …` line is also long. Reflow them. {docs S low}
- NIT: plugins/factory/README.md:~467-472: the sentence about the command's size is placed mid-paragraph, just before the unrelated sentence on Bash permission rules. It reads better at the end of the preceding sentence group. {docs S low}
- NIT: plugins/factory/MACHINE.md:~187: the `waiting for cores` bullet's last sentence is over-long. Reflow it. {docs S low}

Done well: the rename from `cores busy` to `cores reserved` is applied everywhere, and MACHINE.md says why the new cause is worded that way.

I read the diffs of MACHINE.md, README.md and REFERENCE.md. I also read `command_kind()` in factory.py. I read AGENTS.md as given in context, and ran no commands beyond `git diff`, `grep` and `awk`.
