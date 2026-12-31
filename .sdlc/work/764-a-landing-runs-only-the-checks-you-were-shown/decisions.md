# Decisions

- [x] D1 (builder round 1, finding): `factory._git_z()` reads a `\r` in a path as `\n` (text mode), whatever its docstring says; 764's refusal still catches such a name, but every other caller of `_git_z()` gets the wrong path. → decided: seen at landing
