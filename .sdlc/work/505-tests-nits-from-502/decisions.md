# Decisions

- [x] D1 (builder round 1, finding): the nit behind the "unlisted" half is wrong. The default `[light] rounds` (2) are below `rounds` (3), so with no sensitive list, breaking either the question's or the preview's no-sensitive-list rule already turns that half red. I kept it and pinned the premise, rather than removing a test that does catch a bug. → decided: seen
  - OPTION: Keep the half and the premise pin, as built — a test that does catch a bug stays, and a change of defaults can't make it vacuous.
  - OPTION: Remove the half, as the nit proposed — less test code, but it loses a check that already fails when the rule breaks.
  - WHY: The builder showed the half can fail, so removing it would drop real coverage.
