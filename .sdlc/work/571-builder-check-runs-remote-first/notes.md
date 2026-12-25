# Notes

> What the build of 571 left for later.

## Left for later

- [x] A round attempt taken from a remote `check` carries the `Changed:` digest of the paths the → seed: 2026-12-25-19
  remote was told before the builder's report existed, so a landing's own changed paths (which
  hold `build/round-N.md`) won't match it and `land_rest_for()` runs the full `check` instead.
  That is safe, and this repo sets no `land_rest`. Not checked: whether a gate's own round
  attempt fares any better once reviews are written after it. Worth a look for a host that sets
  `land_rest`.
