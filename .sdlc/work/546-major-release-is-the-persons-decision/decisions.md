# Decisions

- [x] D1 (security round 2, finding): my prompt quotes the second kept change in full, including a test case copied from the real 048 spec, but `reviews/round-1/verified.md` keeps "only the mark" and says the case isn't needed. The builder followed `verified.md` and said so. A reviewer going by the prompt alone could raise the case again and stop the run as a change kept twice, though it was never kept. → decided: seen at landing
