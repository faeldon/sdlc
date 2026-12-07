# Decisions

- [x] D1 (builder round 1, default): Offer a theme's group when it has two or more entries, at least one an idea or bug (so one idea plus one nit counts). Going ahead with this unless told otherwise. → decided: the assumed default, confirmed when landing
  - OPTION: two or more entries, one an idea or bug — matches the intent's "all its entries"; flips the old test that said an idea and a nit are no group
  - OPTION: two or more ideas or bugs, nits added on top — keeps the old rule exactly; a theme with one idea and its nits is never offered as one change
  - WHY: the intent says a theme could be offered as one change with all its entries, and a group of nits alone already has its own nits line
- [x] D2 (builder round 1, default): A draft's lead, on its own line, names build with the draft's whole group (`/sdlc-factory:build <lead> <held ids>`). Going ahead with this unless told otherwise. → settled by the approver: the intent's "status never points the person at a command that would refuse" answers it. `seed` refuses the lead alone and accepts the draft's whole group, which `test_status_names_a_seeds_draft_where_seed_refuses_it` pins and the behaviour check ran end to end in both rounds.
  - OPTION: name the draft's whole group — the one call `seed` takes again, so the line never points at a refusal
  - OPTION: name the lead alone, as before — `seed` refuses it because the lead's folder holds another group
  - WHY: Moves O3, never point the person at a command that would refuse
