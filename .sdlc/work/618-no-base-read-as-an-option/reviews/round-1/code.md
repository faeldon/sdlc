VERDICT: PASS

I checked each requirement against the code and the tests. Every `trunk_refusal()` call that can see a refused base now passes `base_source`. The one that doesn't (`sdlc.py:3369`) already passes its own `source`.

## Notes
- NIT: `scripts/sdlc.py:870`: `_base_name_refusal` reports "isn't a branch name git accepts" when git itself is missing, because `_git` returns None. That is harmless, since nothing works without git, but the message would mislead. {robustness S low}
- NIT: `tests/test_factory_spike.py:792`: the resume test passes on today's code in the sense that no file is written (the builder says so). It still fails on the exit code, so it pins the behaviour. No change needed.
- Done well:
  - Both checks sit where the value is read, so no later call can miss them.
  - The leading-`-` check runs before `check-ref-format`, so the option never reaches git at all.
  - `@{-1}` is caught by requiring `check-ref-format` to give the name back unchanged.
  - The once-per-name cache is tested. `_BASE_NAMES` is registered in `RESET`, and a failing module-cache test showed it needed to be.
  - A refused base is never swapped for the detected one, as the intent recommends.
- I ran no tests. I read the gate record, which shows a green round gate (two attempts, `Scope: round`). I checked by hand that `git check-ref-format --branch` works outside a repo for valid names and rejects `HEAD`.
- The builder's note that `/sdlc:setup` doesn't offer to fix a refused `git.base` is outside this change's scope.
