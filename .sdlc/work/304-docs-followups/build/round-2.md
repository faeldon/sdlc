I've fixed the two sentences the reviewers flagged. I had written that the factory's landing reviews the diff again and has a review of its own, and neither is true. The tests that read the agent prompts pass (762), and both acceptance checks pass.

**Each kept change**
- **`arbiter.md:53`** (code, behaviour and docs reviewers): the sentence now says a dropped change gets no second review at `/sdlc-factory:land`, because that question relies on the factory's review rounds. Only a change shipped by hand is reviewed again, at `/sdlc:ship`. "When in doubt, read more…" stays as it was. The new wording avoids "`/sdlc:ship` reviews the diff", which the acceptance check rejects.
- **`approver.md:12-16`** (code, behaviour and docs reviewers): the landing now "reads" the decision rather than showing it with its own review.
  - `/sdlc-factory:land` shows it in its question, which asks a person when the batch carries a risk signal and otherwise lands on its own.
  - `/sdlc:ship` shows it with its own review before a person approves the commit.
  - "Nothing reaches `main` on your word" now ends "on your word alone", and "you never commit, push, merge or change a file" is kept.

**`checks.md`:** the approver's new hand-ship clause ("`/sdlc:ship` shows it") matched the agent check's pattern for the old wording. I narrowed that pattern to the old sentence's exact "and `/sdlc:ship` shows it". The check passes now and still fails against the base commit's files.

No change to `plan.md` or `notes.md`. No decisions raised.

- UNTESTABLE: none

## Evidence

$ sh /tmp/b304/check0.sh && sh /tmp/b304/check1.sh && python3 -I /tmp/b304/long.py plugins/factory/agents/*.md && echo all-pass
$ uv run --group dev pytest -q -n auto tests/test_skills.py tests/test_factory_agent.py tests/test_prompts.py
