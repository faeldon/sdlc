# Decisions

- [x] D1 (builder round 1, default): A name in a test's command line is read through the value assigned to it, not only literal strings as the Approach says. Going ahead with this unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: read names through their values — catches the common `[sys.executable, str(FACTORY_PY), …]` shape, including names imported from `factory_helpers`; looks in the function first, then the module, then the helpers' module-level values, and passes only through path conversions (`str()`, `Path()`, `.as_posix()`), which avoided two false matches
  - OPTION: literal strings only, as the Approach says — simpler, but drops tests that really start `factory.py`, such as `test_factory_gate` and `test_factory_seed`
  - WHY: the selector's rule is that any doubt widens, and leaving out tests that start a script would narrow the gate below what it should cover
