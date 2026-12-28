# Evidence: reviews/patch-1/behaviour.md

> Written by factory.py from each agent session's own stream: every shell call (`Bash` or `PowerShell`) it ran, its exit and its output's last lines, for the reviewers and the person to check the reply's claims against. Never edited: `land` refuses a record it didn't write.

## Run 1

Session: 96d23f69-3589-4f08-9ea7-7ca6ea497f61
Task: patch-review

### Call 1

Command:
    cat .sdlc/work/651-reviews-run-where-they-catch/build/patch-1.md; git diff 28f47aef9a65918aa6984c5351be756801283469 --stat; ls .sdlc/work/651-reviews-run-where-they-catch .sdlc/work/651-reviews-run-where-they-catch/build
Exit: 0
Output:
    runs
    spec.md

    .sdlc/work/651-reviews-run-where-they-catch/build:
    land-accept.md
    patch-1.ask.md
    patch-1.evidence.md
    patch-1.gate.md
    patch-1.md
    round-1.behaviour.evidence.md
    round-1.evidence.md
    round-1.files
    round-1.gate.md
    round-1.md
    round-1.panel.md
    round-2.behaviour.evidence.md
    round-2.evidence.md
    round-2.files
    round-2.gate.md
    round-2.md

### Call 2

Command:
    cat .sdlc/work/651-reviews-run-where-they-catch/build/patch-1.gate.md; cat .sdlc/work/651-reviews-run-where-they-catch/checks.md; cat .sdlc/work/651-reviews-run-where-they-catch/decision.md | head -40; git diff 28f47aef9a65918aa6984c5351be756801283469 -- plugins/factory/scripts
Exit: 0
Output:
    -        due, why = patch_review_due(root, cfg, paths, patch_lines(root, ask["base"], now))
    +        due, why = patch_review_due(root, cfg, paths, patch_lines(root, ask["base"], now), hit)
             base = factory._base(root)
             docs = factory.reviewed_docs(root, base) if base else []
             joins = factory.docs_review(docs, [], paths, root)
    -        roles = train_round_reviewers(raised_roles(ask, factory.read_ledger(folder)), joins)
    +        raised = train_round_reviewers(raised_roles(ask, factory.read_ledger(folder)), joins)
    +        roles = with_security(raised, cfg["reviewers"], bool(hit))
         where = factory.patch_path(folder, k, "reviews")
         missing = [r for r in roles if not _reply_current(root, folder, where, r, built)]
         out.update(review={"due": due, "why": why, "roles": roles}, missing=missing)
    @@ -643,7 +676,8 @@ def train_round_reviewers(raised: list[str], docs_joins: bool) -> list[str]:
         """The reviewers of a round a landing train opened (581 R7, 651 R6), in `REVIEWERS` order:
         the roles that raised the kept lines it builds (`raised_roles()`), and `docs` where the docs
         reviewer joins on its paths (`docs_joins`, `docs_review()` with no rounds behind). Never the
    -    full panel because a review is due, nor a role for its paths or its red alone. Pure."""
    +    full panel because a review is due, nor a role for its paths or its red alone, but for
    +    security on a sensitive path, which its caller adds (`with_security()`, D1). Pure."""
         roles = {*raised, *(["docs"] if docs_joins else [])}
         return [r for r in factory.run_records.REVIEWERS if r in roles]

### Call 3

Command:
    uv run --group dev pytest -q -n ${SDLC_CPUS:-2} tests/test_patch_round.py -k "security_read or say_who_reviews" 2>&1 | tail -5; uv run --group dev pytest -q tests/test_land.py tests/test_train.py -k "question or asked or ONE or terms" -n ${SDLC_CPUS:-2} 2>&1 | tail -3; git diff 28f47aef9a65918aa6984c5351be756801283469 -- docs plugins/factory/README.md | grep '^[+-]' 
Exit: 0
Stages: 0 0
Output:
    -is amended into its landing commit before the train moves on; the tip is gated again. Up to 3
    +builder patches it, its gate and the reviewers whose kept lines it builds (and security on a
    +`[review] sensitive` path) run together, and the done round is amended into its landing commit
    +before the train moves on; the tip is gated again. Up to 3
    --- a/plugins/factory/README.md
    +++ b/plugins/factory/README.md
    -  the reviewers whose kept lines it builds (and the docs reviewer where it joins; none on a round
    -  that answers a red alone, or changes no code, 651) run together, its arbiter weighs what they
    +  the reviewers whose kept lines it builds (and the docs reviewer where it joins, and security on a
    +  `[review] sensitive` path; none on a round that changes no code, or answers a red alone off a
    +  sensitive path, 651) run together, its arbiter weighs what they
    -builds (each kept line's role, and the role whose line each answer answers), or the run's full
    -panel when none did (your words alone, a carried fix, a builder's or an approver's question); a
    -round that changes nothing outside the change folders is never reviewed (651). Then
    +builds (each kept line's role, and the role whose line each answer answers), with the security
    +reviewer added on a sensitive path while the run's panel holds it, or the run's full panel when
    +none did (your words alone, a carried fix, a builder's or an approver's question); a round that
    +changes nothing outside the change folders is never reviewed (651). Then
    -| `check` | a train's round alone: `gate --patch` and each of its reviewers, the roles whose kept lines it builds (`agent --task patch-review`), started together, each reply counted for the build its session read and only as `agent` wrote
    +| `check` | a train's round alone: `gate --patch` and each of its reviewers, the roles whose kept lines it builds and security on a sensitive path (`agent --task patch-review`), started together, each reply counted for the build its sessio

