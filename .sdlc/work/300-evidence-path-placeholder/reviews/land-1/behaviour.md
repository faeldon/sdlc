VERDICT: PASS

- PREEXISTING: plugins/factory/scripts/factory.py:4322: `_placeholders()` takes the main checkout's path from git, which gives the resolved form. A command that reaches the checkout through a symlink (a scratch repo under `/tmp` on macOS) isn't rewritten to `<path-to-clone>`, so a placeholder citation of it reads as "the session never ran it"

## Notes

The change has no `checks.md`, so there are no acceptance checks to predict. It is Tier 1 with no spec, and the intent names no command a person would run. The closest end-to-end path is `evidence_problems()` judging a reply against a written, vouched record. I drove that with a scratch script, using a real git repo and worktree under `/tmp/bhv300`.

With the scratch path resolved, each outcome in the intent held:

- **Accepted:** a bare `<path-to-clone>` citation of a run in the worktree or the main checkout, the spelled-out worktree form, and the raw path.
- **Refused as never run:** a placeholder standing for an unrelated path, or for another change's worktree.
- **No borrowed result:** a citation naming the worktree still read red after a green run of the same command in the main checkout.
- **Negated citation under `pipefail`:** a red pipeline no longer counts as the earlier stage's result, and the refusal says only to run it on its own. The same command run alone and exiting non-zero is accepted.
- **Plain citation under `pipefail`:** it still reads as exit 1.

My first run of the script used the unresolved `/tmp` path, and some citations that should have matched were refused. That is the `PREEXISTING` line above. This change didn't edit `_placeholders()`.

The behaviour brief now names the placeholder form and says to cite a variable as it ran. D1 is settled and I haven't raised it again.

I didn't run the whole suite. This round's gate record, `build/land-1.gate.md`, shows `./check.sh` passing with exit 0.

## Evidence

$ uv run --group dev pytest -q tests/test_evidence_record.py -k "placeholder or worktree_citation or negated_pipefail or behaviour_brief or piped_part or mend_markers"
$ uv run --group dev pytest -q tests/test_modules.py -k "evidence"
$ uv run --group dev python /tmp/bhv300/e2e.py plugins/factory/scripts/factory.py
