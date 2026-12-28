I resolved the conflict in `docs/REFERENCE.md`, the only file listed. I ran no tests, because the change is prose only.

The conflict was one sentence about which Bash calls take no gate slot. Both sides rewrote it:
- **665's side, taken as is:** a slot-free read may be inside the checkout or a regular file outside it. A path under `/dev`, a FIFO or a directory outside the checkout still takes a slot.
- **664's side, added after it:** a remote check (`check.sh --remote`, or `factory.py check` where the base branch names `round_remote`) also takes no slot, because its run here holds a gate slot of its own.

664's wording described reads as "inside the checkout" only, which 665 had widened. I dropped that older wording and kept 665's, so the sentence is true for both changes. I removed all conflict markers.

I didn't read either change's spec or diff with `git show`. I judged the merge from the two sides of the conflict alone.

## Evidence

`grep -n -E '^(<<<<<<<|=======|>>>>>>>)' docs/REFERENCE.md` found three markers, at lines 663, 667 and 672. I read lines 658–677 of the file, then made one edit that replaced the whole conflicted block. The Edit tool reported success. I didn't re-run the grep afterwards.
