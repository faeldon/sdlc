VERDICT: PASS

No doc now says something false after the diff. I found no `cores busy` or `in use, this step` text left outside `.sdlc/work`. That covers `AGENTS.md`, `README.md` and `docs/CONTRIBUTING.md`, none of which the diff made false. It also covers the five factory and reference docs the diff edited: `plugins/factory/MACHINE.md`, `plugins/factory/README.md` and `docs/REFERENCE.md` (the first three below), `plugins/factory/scripts/factory.py` and `scripts/sdlc.py` (CAUSE_WORDS and the command_hold/command_run docstrings). The `_cpu_busy` to `_reserved_cores` rename in `MACHINE.md` matches `machine_pool.py`.

## Notes
- NIT: plugins/factory/MACHINE.md:~50-60: the added `command_kind()` paragraph runs past the wrapped line width, and the line after "fixed weight." is long. Reflow it. {docs S low}
- NIT: plugins/factory/README.md:~436 and ~470: the new `command_kind()` sentences make over-long lines. Reflow them. {docs S low}
- NIT: plugins/factory/README.md:~467-472: the sentence about the command's size is placed mid-paragraph, just before the unrelated sentence on Bash permission rules. It reads better at the end of the preceding sentence group. {docs S low}
- Done well: every `cores busy` instance was renamed to `cores reserved` in `MACHINE.md`, `README.md`, `REFERENCE.md` and `CAUSE_WORDS`. The stderr example now shows reserved and load separately. `MACHINE.md` explains why the word is *reserved*.
- I read `AGENTS.md`, the `intent.md` Problem and Outcome, and the full diff of the docs, `factory.py` and `sdlc.py`. I grepped the rest of the repo for the old wording. I did not read `README.md`, `docs/CONTRIBUTING.md` or the spec or plan files, and I did not run the gate.
