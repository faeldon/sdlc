# Decisions

- [x] D1 (builder round 1, finding): Read live on this repo, `pr-check --setup` got every fact with no `why` (`requires_pr` false, `protected` false, `organisation` true), so the field names and error messages the fake copies match GitHub. But one author filled the single 100-commit page well inside the 90 days, so `capped` held and it recommended nothing. Under R3/R4 as written, a busy repo with one author never gets a recommendation; a follow-up could read until the window ends or two people are seen. → decided: seen at landing
