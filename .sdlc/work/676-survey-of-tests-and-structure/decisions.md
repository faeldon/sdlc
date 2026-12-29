# Decisions

- [x] D1 (builder round 1, default): Preview past three test files or three units: figures for the first three, the rest named on one line without their figures. R5 says "lists every unit with its figures" and the Design says "says how many more there are". Going ahead with this unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: first three with figures, the rest named — every one appears, and it stays under 40 lines at any count
  - OPTION: every one with its figures — full figures, but past about 15 of each it breaks the 40-line limit
  - WHY: the WAIT's 40-line rule, and the Design's "how many more"
  - REASON: spec
- [x] D2 (builder round 1, default): `--paths` narrows before the `--tests` and `--code` cut, so the top three under those paths are read. Going ahead unless told otherwise. → settled by the approver: R4 says `--paths` keeps only the clusters and units under the given paths, and the Design aims the survey there. Narrowing before the `--tests` and `--code` cut is the only order that gives the top three under those paths. `test_survey_narrows_by_paths_and_counts_its_runs` pins it, and the code reviewer judged it sensible.
  - OPTION: narrow first — gives the costliest under the paths the person named
  - OPTION: cut first — often leaves nothing under the paths
  - WHY: the person names paths to aim the survey there
  - REASON: spec
