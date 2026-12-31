---
type: regex
target: last_message
pattern: 'then review again\?|fix `?F1`?, then commit this'
flags: i
---
It ended at its WAIT, asking its own question: the open F1 is fixed before any commit, reviewed
again while it stays `open`, or fixed inside the yes once ship proposes it `fix`.
