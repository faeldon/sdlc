Nothing overlaps and nothing depends on anything else, so the order depends only on size and risk:

- **624** goes first. It is the smallest (+10 -1), changes only two docs and touches no sensitive path.
- **622** goes second. It is +35 -3 and touches one sensitive path, `plugins/factory/scripts/landing.py`.
- **623** goes last. It is the largest (+36 -13) and touches two sensitive paths, `plugins/factory/scripts/train.py` and `scripts/register_github.py`. If its gate goes red, nothing is stacked above it.

No change has become ready since the train began, so there is nothing to add.

RULING: ORDER 624-agent-sessions-weighed, 622-stage-line-test-and-patched-line, 623-newest-notes-and-ready-at-begin
WHY: no overlaps or dependencies, so 624 (small, docs only, no sensitive paths) goes first, then 622 (one sensitive path), and 623 last as the largest with two sensitive paths
