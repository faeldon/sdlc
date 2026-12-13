VERDICT: PASS

The change is prose only, and it does what the intent's Outcome and Approach say. The four prompts and the spec skill each carry the new rule. It agrees with *Acceptance* in `guide/process.md`, under which only a deliberate revert breaks such a check, so it goes in `checks.md`.

The Approach names no end-to-end command, so I ran the closest path. I scaffolded a Tier 2 change in a scratch repo with `sdlc.py new`, and the generated `spec.md` shows the new clause in its Requirements prompt. `drift` reports nothing to refresh and nothing breaking. `tests/test_defaults.py` and `tests/test_skills.py` pass.

## Notes

I ran none of the `checks.md` sections. I judged each by reading the text it looks for:

- **The spec-writer sends a revert-only requirement to checks.md:** expected to exit 0. The sentence is in `spec-writer.md`, wrapped across lines, and the check joins the lines before matching.
- **The spec template asks the same:** expected to exit 0. The clause is in `templates/spec.md`.
- **The spec skill asks the same:** expected to exit 0. The clause is in `skills/spec/SKILL.md`.
- **reviewer-test asks for checks.md even when the spec names the test:** expected to exit 0. The clause is in `reviewer-test.md`.
- **The builder writes checks.md over a spec's suite test, and says so:** expected to exit 0. The sentence is in `builder.md`.

Other points:

- **The suite:** the gate record (`build/round-1.gate.md`) shows PASS at round scope. I didn't rerun it.
- **Real agent sessions:** I didn't run a spec-writer, builder or reviewer session against the new wording, because each is a paid model call.
- **Already filed:** the gaps in `reviewer-code.md` and `approver.md`, and the older "naming the test that would fail without it" opening in `spec-writer.md`, are already recorded for this change. I don't raise them again.

## Evidence

$ cd <path-to-clone> && uv run --quiet --script scripts/sdlc.py drift
$ S=$(mktemp -d) && W=<path-to-clone> && git -C "$S" init -q -b main && git -C "$S" -c user.name=t -c user.email=t@example.com commit -q --allow-empty -m init && cd "$S" && uv run --quiet --script "$W/scripts/sdlc.py" new reopen-drafts --tier 2 && cat "$S"/.sdlc/work/*/spec.md; echo "$S"
$ cd <path-to-clone> && uv run --group dev pytest tests/test_defaults.py -q -p no:cacheprovider
$ cd <path-to-clone> && uv run --group dev pytest tests/test_skills.py -q -p no:cacheprovider
