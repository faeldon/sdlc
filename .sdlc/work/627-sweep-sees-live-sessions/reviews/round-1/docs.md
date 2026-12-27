VERDICT: CHANGES

- CHANGE: [context] docs/CONTRIBUTING.md:106: This paragraph lists what `conftest.py` stands in for every loaded copy of `factory.py`. It names `_claude_version()` and says "no test runs `claude --version`". The diff adds a second stand-in, so no test runs `claude agents --json` either. A test that wants the real reading is marked `real_sessions`, which is registered in `pyproject.toml`. A contributor who writes a sweep test will not find this convention anywhere else. After the `slots_on` sentence, add something like: "`conftest.py` likewise stands in `live_sessions()` (sweep's `claude agents --json`) with no sessions listed, unless the test is marked `real_sessions`."

## Notes
- NIT: plugins/factory/README.md:1956: docs {docs S low}. The edit left this line far longer than the file's wrapped width. Re-wrap it.
- Done well: AGENTS.md's factory paragraph now names the `claude agents --json` exception and `live_sessions()`, and the README, FEATURES.md and the build SKILL.md agree on the `disagree` line. The SKILL.md edit tells the supervisor to report it and take no step.
- Read: the diff of the nine changed files, `intent.md`, and AGENTS.md, README.md, docs/CONTRIBUTING.md and docs/REFERENCE.md (grepped for sweep and `claude` runs). I did not read `factory.py` or the tests in full. I did not run the gate.
