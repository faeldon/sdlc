The comment rule is in both prompts, and the factory's full `check` passed. Since then I have only rerun commands, with no edits. Nothing is committed.

The prompt called this Tier 2, but the intent is Tier 1 and touches three files, so I wrote no `plan.md` and built from the Approach.

**Built, in one slice:**
- **`plugins/factory/agents/builder.md`:** a new **Comments.** paragraph sits right after "Test behaviour, not implementation", where the prompt says how to write code. The builder writes a comment only for an external reference (a URL, an upstream bug), a constraint the code can't show (a platform's, performance, an invariant held elsewhere), or a pointer to the requirement that sets it. It never writes one that restates the code or a docstring, tells its history or narrates it, or justifies a shortcut. A shortcut's reason goes in a `- DECISION:` line or a `notes.md` line.
- **`plugins/factory/agents/reviewer-code.md`:** the readability pass now asks for a `CHANGE` line, never a nit, for each comment the diff adds outside those three kinds. Comments already in the code are left. There is no new reply line, verdict or mend cause.
- **`tests/test_skills.py`:** `test_a_comment_is_written_only_where_the_code_cant_say_it`, beside `test_the_factory_reviewers_weigh_their_nits`. It checks the builder's rule paragraph names the three kinds allowed, the three refused, and where a shortcut's reason goes. It checks the reviewer's readability pass names the check, the `CHANGE` line, "never a nit", and that existing comments are left.

**How I know the test can fail:**
- **Test first:** before the prompts changed, the test failed because the builder's prompt had no `**Comments.**` rule.
- **Builder's prompt (allowed kinds):** I changed "an external reference" to "a link" and the test failed with `AssertionError: an external reference`.
- **Builder's prompt (refused kinds):** I changed "tells its history" to "tells its past" and the test failed with `AssertionError: history`. That run also showed the test reads only the rule's own paragraph. My first version read 900 characters, which ran into the next paragraph, so I fixed that.
- **Reviewer's prompt:** I changed "comments already there are left" to "all comments are judged" and the test failed on that assertion.
- Each edit was put back and the test passed again.

**Tests run:** the new test and `test_the_factory_reviewers_weigh_their_nits`, 2 passed (rerun unpiped for this reply). Then the full `factory.py check 613`, which ended with "Validation passed".

**Docs:** the diff adds no count, list or command. A search of `README.md`, `docs/` and the factory's README found nothing that restates either prompt's passes; it is cited below in negated form.

The change folder `.sdlc/work/613-…/` shows as untracked in `git status`. I left it alone, as the rules require.

Nothing is left in `notes.md`.

- UNTESTABLE: none
- SKIP REVIEW: behaviour: the diff is prose in two agent prompts plus one wording test; no code path, script or runtime behaviour changes.

## Evidence

```
$ uv run --group dev pytest tests/test_skills.py::test_a_comment_is_written_only_where_the_code_cant_say_it tests/test_skills.py::test_the_factory_reviewers_weigh_their_nits -q
$ ! git grep -n -i "builder.md.*bytes\|readability pass\|comment only where" -- README.md docs plugins/factory/README.md
$ uv run --quiet --script <path-to-clone>/plugins/factory/scripts/factory.py check 613
```
