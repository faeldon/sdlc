I resolved the one conflict in `plugins/factory/README.md`, in the passage on how a gate waits for cores. I ran no tests, since the edit is prose only.

**What each side had**
- **475 (this change)** rewrote the sentence to drop "under the default `gate_jobs`", because the factory no longer reads that key.
- **479 (the base side)** left the sentence as it was and added a new one. It says a check inside an agent's session is the exception: no step ahead that waits for cores holds anything back from it, since the session waiting on the check may hold the very cores that step waits for.

**How I combined them**
- I took 475's wording, "so a gate on its fixed weight never starts ahead of it".
- I kept 479's exception sentence after it, unchanged.
- Both changes keep what their specs ask for. No `gate_jobs` mention remains in the conflicted passage, and 479's added sentence is intact.

I found no leftover conflict markers in the file. I noticed nothing else to flag.

## Evidence

```
$ ! grep -n -E '^(<<<<<<<|=======|>>>>>>>)' plugins/factory/README.md
```
