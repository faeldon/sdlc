The build already follows D3, so patch round 1 needed no edit. AGENTS.md's list of writes made before a WAIT still says "Eight" and doesn't name `land-check --asking`. The write is mentioned in one other place only: a sentence in the *Updates* paragraph, which I added in round 1 at a reviewer's request. That sentence says it is the same kind of write as the state files already listed there. It doesn't add it to the eight.

Nothing changed this round, so there are no tests to rerun. I ran no git command. The decision, `spec.md` and `decisions.md` are untouched.

- BUILT: D3: `land-check --asking`'s write stays off AGENTS.md's list of writes before a WAIT; no edit was needed.

`- UNTESTABLE: none`

## Evidence

```
$ ! awk '/^\*\*Writes before a WAIT\.\*\*/,/^$/' AGENTS.md | grep -q "land-check"
$ grep -q "Writes before a WAIT.\*\* Eight" AGENTS.md
```
