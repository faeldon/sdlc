# Decisions

- [x] R1 (person, patch): trim AGENTS.md's Architecture section so it stays within its 400 lines when stacked on main; the landing gate failed test_agents_md_architecture_stays_a_map at 404
- [x] R2 (person, patch): fix the landing gate's failure in land-3.gate.md: AGENTS.md's Architecture section must stay within 400 lines and every line within 100 columns (tests/test_feature_map.py's test_agents_md_architecture_stays_a_map and test_agents_md_fits_100_columns), both on this branch and as it will stack on the current base branch's AGENTS.md, so trim 561's own additions rather than anything another change wrote
