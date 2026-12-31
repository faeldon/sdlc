VERDICT: PASS

I found no CHANGE lines. I read the docs and the diff but ran no commands.

## Notes
- NIT: plugins/factory/README.md:~2030: the new "cancel" sentence runs one source line far past the wrapped width, and the line after it is also long. Re-wrap them. {docs S low}
- NIT: plugins/factory/README.md, *Resuming after a crash*: `--resume` can also exit 1 with a refusal when the loop can't be started (`RESUME_FAILED`). The text says only "exit 0", which is true of the five states it lists. One clause would cover the failure. {docs S low}
- Done well:
  - The README's *Resuming after a crash* covers the five `said` states, the `loop.log` location, the unchanged state and the busy-lock guard.
  - It also covers why no skill or allow rule grants `--resume`.
  - The SKILL.md edit tells the session how to present `resume` and not to run it. The FEATURES.md line matches the behaviour.
  - The old README claim that a timer "could resume a begun one" is rewritten to match.
  - The edited README and SKILL.md text agrees with the code: the `--begin` `resume` hint (`every: hour`), the cancel file's removal moving from `_run_loop` to `--begin`, and `--run`'s `still_working` refusal.
- Docs read: AGENTS.md, plus greps of README.md, docs/CONTRIBUTING.md and docs/REFERENCE.md for autopilot flags. I found no other doc that lists the autopilot flags. I also read the changed docs, `intent.md` and the diff.
