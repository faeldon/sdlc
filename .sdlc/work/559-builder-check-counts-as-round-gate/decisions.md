# Decisions

- [x] D1 (builder round 1, finding): An attempt taken from a check holds no test output, since `check` prints to the session that ran it, as the spec chose. `agents/reviewer-test.md` still tells the test reviewer to read the gate's record for its test count, which such a record doesn't have. The record says where the output went, but a reviewer may ask about it. → decided: seen at landing
- [x] R1 (person, patch): update test_land's expected gate attempt for the new `source` key, and check no other test pins the attempt's old shape
