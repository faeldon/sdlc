# 594-landing-scans-every-pushed-file — entries

## [2026-12-26-32] [nit] read each pushed file's committed content (`git cat-file blob HEAD:<path>`) rather than the working tree, so symlinks are checked by their target text and a dirty tree can't hide a hit

Raised by the security review of 594-landing-scans-every-pushed-file, round 1: plugins/factory/scripts/train.py:1430: read each pushed file's committed content (`git cat-file blob HEAD:<path>`) rather than the working tree, so symlinks are checked by their target text and a dirty tree can't hide a hit

Theme: robustness
Paths: plugins/factory/scripts/train.py
Cost: M
Value: med
Raised by: 594-landing-scans-every-pushed-file (contract)
