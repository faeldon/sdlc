The kept change is made, word for word.

VERDICT: PASS

## Notes
- NIT: scripts/sdlc.py:8571: `cmd_base` now sets `behind` after `trunk_refusal()`. A trunk refusal therefore reports `behind: None` where it used to report the count. The key is still there and nothing reads it on that path, so I'd leave it. {robustness S low}
- Done well: the paragraph now covers every case in which the base is left unmoved. It says the pull is only forward, never forced, and not a landing.
- I ran no tests. The change in this round is docs only, and I read the diff of `docs/REFERENCE.md`.
