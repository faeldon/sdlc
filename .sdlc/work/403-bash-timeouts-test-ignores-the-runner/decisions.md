# Decisions

- [x] D1 (builder round 1, finding): `tests/test_retro.py::test_the_architecture_block_stays_small_however_large_the_repo` failed once in a full gate run (`git commit` exit 128) and passed alone. Its helper hides git's error message, so any build's gate can go red on it with no readable cause. → decided: seen
