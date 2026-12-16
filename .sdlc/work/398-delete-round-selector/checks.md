# Checks

> The change's acceptance checks: each `## ` section is one, which only a deliberate revert could
> fail, so it stays out of the suite. The landing reruns every one from the checkout root before
> it commits (`/sdlc:ship`, or `/sdlc-factory:land`'s `factory.py accept` for a factory change),
> and a check passes when its one `sh` block exits 0 and leaves the working tree as it
> found it. `sdlc.py` reads each section's name and that block, nothing else.

## The selector, its corpus and their tests are gone

Only putting the files back could fail it.

```sh
test ! -e .sdlc/round-tests.py && test ! -e .sdlc/round-corpus.py && test ! -e .sdlc/round-corpus.json && test ! -e tests/test_round_tests.py
```

## round-check.sh stays, executable, and only hands off to check.sh

Only a revert of its body or its mode could fail it.

```sh
test -x round-check.sh && test "$(git ls-files -s round-check.sh | cut -c1-6)" = 100755 && grep -qx 'exec ./check.sh' round-check.sh && grep -q 'stand-in' round-check.sh && ! grep -q 'SDLC_CHANGED\|round-tests\|ruff\|pytest' round-check.sh
```

## The config names no round check and lists the gate alone as sensitive

Only a revert of the config could fail it.

```sh
! grep -q 'round_check\|round-check\|round-tests\|round check' .sdlc/config.toml && grep -qx '  "check.sh",' .sdlc/config.toml
```

## The Windows script list names neither deleted script

Only a revert of the list could fail it.

```sh
! grep -q 'round-tests.py\|round-corpus.py' tests/test_windows.py
```

## The process doc says a build round's gate is check.sh

Only a revert of the doc could fail it.

```sh
! grep -q 'round-check\|round-tests' .sdlc/SDLC.md && tr -s '[:space:]' ' ' < .sdlc/SDLC.md | grep -qF "A factory build round's gate is \`./check.sh\` too"
```
