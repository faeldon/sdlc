Check notes.md and decisions.md exist: not in the folder list, so none are open.

DECISION: READY

**Why:** The spec-writer's brief now says to return plain text with no code fence, and it allows only an optional preamble line before the opening `---`. A new test pins that wording. All three round-1 reviews are `VERDICT: PASS`, and the gate record shows PASS. `split_draft()` and `_wrapped_end()` are untouched, as the intent requires. The reviewers found nothing that suggests the spec was wrong. I did not read the diff or run any tests myself.

**Open items:** none.

**Decisions to confirm:** none. There is no `decisions.md` in the change folder, so no blocking decision or open default exists.

**For the person at ship:**
- Look first at the *What you return* section of `plugins/factory/agents/spec-writer.md`.
- Then look at `test_the_spec_writer_is_told_not_to_wrap_its_draft` in `tests/test_factory_agent.py`.
- The change touches no published interface.

- IMPACT: patch — a wording change to the spec-writer's brief, so a draft reaches its person as written, without a recheck run.

There is no `notes.md` in the change folder, so no undone items need a disposition.
