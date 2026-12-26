I resolved the one conflict, in `plugins/factory/README.md`. It sat in the list of files a run records, at the `runs/spike.jsonl` and `runs/ejections.jsonl` entries. I ran no tests: the change is README text only, and I did not run the full gate.

**What I kept from each side**
- **584 (this change):** the whole new `runs/spike.jsonl` entry, word for word.
- **The train's earlier changes:** the updated `runs/ejections.jsonl` wording, "each time a landing train put the change back, or its begin left it out (a refusal): when (at), its". The rest of that entry, which both sides share, is unchanged.

**How I combined them:** the two sides added different entries, and only the first lines of `ejections.jsonl` differed. 584's side had the older wording of that line. I kept the `spike.jsonl` entry first, as 584 placed it, then the `ejections.jsonl` entry in the newer wording. I did not read the other changes' specs or diffs. The conflict was a plain adjacent edit, so I did not need them.

Nothing was left out, and I noticed nothing else to flag.

## Evidence

```
$ ! grep -n -E '^(<<<<<<<|=======|>>>>>>>)' plugins/factory/README.md
```
