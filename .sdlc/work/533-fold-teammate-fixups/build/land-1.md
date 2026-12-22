I merged the one conflict in `docs/REFERENCE.md`, the **The push** paragraph under close's pull request section. The other side here is what's already on main, 532-pr-landing-hardening.

**What I kept from each side:**
- **533:** its new rule, that a commit somebody else pushed is never overwritten except one a yes named, once its content is in the change's commit. This replaces main's "refused, listed and never overwritten", which is no longer true once fixups can be folded. The refusal and listing of other commits is still described in *A teammate's commits*, just above.
- **532:** its added pointer, *(Automatically delete head branches in its settings)*, at the end of the paragraph. I rewrapped the lines to fit it in.

Both sides' intent is kept, so no spec is left short. I edited no other file. The selected docs tests pass, no conflict markers remain, and the old "aren't taken up" wording is gone. I didn't run the full suite; the train's gate runs it at the tip.

**Noticed and left alone:** 534 also edits the *Its limits* list, and its diff was built with 533's old "A teammate's commits on the change's branch aren't taken up" bullet still there. If stacking 534 conflicts in that list, both removals should hold:
- 533 removed the teammate bullet and added "GitHub can merge before close folds".
- 534 removed "A release still pushes the base branch".

## Evidence

```
$ uv run --group dev pytest -q tests/test_release.py tests/test_factory_docs.py tests/test_metrics.py tests/test_host_cases.py tests/test_findings.py tests/test_retro.py tests/test_update.py tests/test_holding.py tests/test_config_resolution.py tests/test_skills.py tests/test_surface.py tests/test_nits.py tests/test_modules.py tests/test_feature_map.py tests/test_defaults.py tests/test_factory_seed.py -k "reference or REFERENCE or docs or documented" 
$ ! grep -n -E '^(<<<<<<<|=======|>>>>>>>)' docs/REFERENCE.md && ! grep -n "aren't taken up" docs/REFERENCE.md && grep -n -E "Co-authored-by|Automatically delete|but for one a yes" docs/REFERENCE.md
```
