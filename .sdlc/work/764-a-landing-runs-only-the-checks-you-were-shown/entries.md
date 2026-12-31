# 764-a-landing-runs-only-the-checks-you-were-shown — entries

## [2026-12-31-33] [nit] read `_git_z()` output with `newline=""` so a `\r` in a path survives

Left undone by 764-a-landing-runs-only-the-checks-you-were-shown, filed as a nit when it landed: `factory._git_z()` reads git's `-z` output through a text-mode call, so universal newlines turn a `\r` in a path into `\n`: its docstring says "read as git printed them", which isn't so for such a name. 764's patch-round refusal still catches it (as `\n`), but shows the wrong character, and every other `_git_z()` reader gets the wrong path. Reading with `newline=""` (or bytes) in `_git_call()`'s `z` mode would fix it for all.
See .sdlc/work/764-a-landing-runs-only-the-checks-you-were-shown/notes.md in its commit.

Theme: robustness
Paths: plugins/factory/scripts/factory.py
Cost: S
Value: med
Raised by: 764-a-landing-runs-only-the-checks-you-were-shown

## [2026-12-31-34] [nit] stop `monkeypatch.undo()` restoring `SDLC_FACTORY_AGENT_SESSION` in the put-back patch test

Left undone by 764-a-landing-runs-only-the-checks-you-were-shown, filed as a nit when it landed: `tests/test_train_gate.py::test_a_put_back_change_takes_its_patch_into_its_landing_commit` fails when run inside an agent's session: its `monkeypatch.undo()` also undoes the `as_the_person` fixture's removal of `SDLC_FACTORY_AGENT_SESSION`, so its `--by person` begin is refused. With that variable unset it passes, as it did before 764.
See .sdlc/work/764-a-landing-runs-only-the-checks-you-were-shown/notes.md in its commit.

Theme: robustness
Paths: tests/test_train_gate.py
Cost: S
Value: med
Raised by: 764-a-landing-runs-only-the-checks-you-were-shown

## [2026-12-31-35] [nit] `checks_unshown()` hashes `checks.md` again, not the `checks_sha` the member entry recorded seconds earlier, so a file flipped back in between passes the comparison while the train clears what the entry recorded; compare `state["changes"][name]["checks_sha"]` instead

Raised by the security review of 764-a-landing-runs-only-the-checks-you-were-shown, round 1: plugins/factory/scripts/train.py:1009: `checks_unshown()` hashes `checks.md` again, not the `checks_sha` the member entry recorded seconds earlier, so a file flipped back in between passes the comparison while the train clears what the entry recorded; compare `state["changes"][name]["checks_sha"]` instead

Theme: robustness
Paths: plugins/factory/scripts/train.py
Cost: S
Value: med
Raised by: 764-a-landing-runs-only-the-checks-you-were-shown (contract)
