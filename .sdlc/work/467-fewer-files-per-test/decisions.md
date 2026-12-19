# Decisions

- [x] D1 (builder round 1, default): Leave out the shared template repo copied per test? Going ahead without it unless told otherwise. → decided: the assumed default, confirmed
  - OPTION: leave it out — copying a template repo writes the same `.git` files as an init plus a first commit, so it doesn't reduce the file count; after this change `.git` contents are 107,765 of 153,587 files, 57,156 of them objects; no fixture is touched while 465, 466 and the 2026-12-19-27 change also edit tests
  - OPTION: build it for fixtures whose first commit is the same — saves git processes and some time; edits up to ~70 fixture files, with conflict risk against the other changes editing tests
  - WHY: the Outcome allows it only "if the measure shows it still pays", and for files it doesn't
  - REASON: scope
- [x] D2 (builder round 1, default): Put empty `hooks/` and `info/` folders in the template instead of editing each test that writes into `.git/hooks/` or `.git/info/`? Going ahead with the folders in the template unless told otherwise. → settled by the approver: The spec's Outcome accepts "the folder is made where one is needed", and the template with empty `hooks/` and `info/` folders is that. `tests/test_git_template.py` pins both folders and runs a hook that still refuses a commit, and the code review confirms no other test file changed.
  - OPTION: folders in the template — no test file changes; every hook writer (`test_train.py`, `test_land.py`, `test_archive.py`, `test_retro.py`, `test_retro_hosts.py`, `test_setup_lifecycle.py`, `test_adoption.py`) and `test_retro_hosts.py`'s `info/exclude` write keep working; costs 2 empty folders per init
  - OPTION: make the folder in each test — saves two folders per repo; edits about 8 test files that other changes are also editing
  - WHY: the Outcome accepts "the folder is made where one is needed", and the Problem names other changes editing tests at the same time
  - REASON: spec
- [x] D3 (approver round 1, look): `tests/conftest.py: empty_git_template` — D1 is the only reason. Nothing else needs a look: there is no Critical or High finding, no disagreement, and no departure from the spec. → decided: seen
