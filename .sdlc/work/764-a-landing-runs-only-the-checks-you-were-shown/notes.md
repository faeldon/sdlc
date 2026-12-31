# Notes

> The builder's notes on 764: what it left for a later change.

## Left for later

- [x] `factory._git_z()` reads git's `-z` output through a text-mode call, so universal newlines → nit: 2026-12-31-33
  turn a `\r` in a path into `\n`: its docstring says "read as git printed them", which isn't so
  for such a name. 764's patch-round refusal still catches it (as `\n`), but shows the wrong
  character, and every other `_git_z()` reader gets the wrong path. Reading with `newline=""`
  (or bytes) in `_git_call()`'s `z` mode would fix it for all.
- [x] `tests/test_train_gate.py::test_a_put_back_change_takes_its_patch_into_its_landing_commit` → nit: 2026-12-31-34
  fails when run inside an agent's session: its `monkeypatch.undo()` also undoes the
  `as_the_person` fixture's removal of `SDLC_FACTORY_AGENT_SESSION`, so its `--by person` begin
  is refused. With that variable unset it passes, as it did before 764.
