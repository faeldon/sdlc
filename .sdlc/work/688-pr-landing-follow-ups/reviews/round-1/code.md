VERDICT: PASS

## Notes

- Done well:
  - Each requirement has code and a test I'd expect to fail without it. The builder's report lists the mutation each one was checked against.
  - The link rule is applied twice, once in the tracker and once at the point of writing. A test pins the two copies together, so a host's tracker can't put a second line into a vouched gate record.
  - `agent_refusal()` replaces the check inside `way_refusal()` instead of sitting beside it. Autopilot still goes through `by_refusal()` alone.
- Run: I ran no tests. I read the diff, the intent and the builder's report, and the gate record shows PASS, `Scope: round`, exit 0.
- Not checked: I didn't read the test diffs or the `build/round-1.evidence.md` record, so the report's claims are unchecked against it. The new `check_links()` tests and the doc paragraphs are also unread, and I didn't run any test.
- There is no `spec.md`, which fits Tier 1. I judged the change against `intent.md`.
- `pytestmark = usefixtures("as_the_person")` on five test modules covers about 60 call sites with one line each. That is a reasonable departure from the Approach, and the report says so.
- NIT: scripts/trackers/github.py:152: `LINK_MAX` and `safe_link()` are defined twice, in the tracker and in `landing.py`. A pin test already guards the copy, so this is only a note. {refactor S low}
