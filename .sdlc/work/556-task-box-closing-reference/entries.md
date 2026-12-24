# 556-task-box-closing-reference — entries

Retire 2026-12-24-14: taken in by 556-task-box-closing-reference

## [2026-12-24-26] [nit] nothing guards the reason `*` is named only with a box.

Raised by the test review of 556-task-box-closing-reference, round 1: tests/test_pull_request.py:445: nothing guards the reason `*` is named only with a box. With `*` added back to `[-+*]`, every case here should still give the same output, but matching `"fix\n" + "* " * 20 + "x"` took 0.8 s in my trial and grew about fourfold per two more stars. A case in `test_prose_with_no_pair_is_sent_as_it_is` with a long run such as `"Fix:\n" + "* " * 40 + "x"` would hang on that regression

Theme: tests
Paths: tests/test_pull_request.py
Cost: S
Value: med
Raised by: 556-task-box-closing-reference (correctness)
