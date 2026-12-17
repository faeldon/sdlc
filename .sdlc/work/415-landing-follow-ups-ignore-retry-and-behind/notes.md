# Notes

> What the build noticed and left out of the change.

## Left for later

- [x] `factory._tree_hashes()` still counts a path the base ignores in its two other readers: the → nit: 2026-12-17-12
  gate's before/after compare (whether the gate changed the tree) and the build's identity digest
  for acceptance (`accept_build()`). Neither is the review
  staleness this change was for, but a gate's ignored output written between the build gate and
  the landing could still move the digest; filter them through `landing._unlanded()` if a landing
  is ever seen held on it.
