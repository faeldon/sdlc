VERDICT: PASS

The kept change was made. `_add_section` in `scripts/sdlc.py` (line 11606) now checks `path.is_dir()` first. It puts the release's files back and refuses with "<path> is a folder, not a file: name the changelog's file". A directory path is never added to `rel.created`, so the put-back can't try to unlink a directory. `tests/test_release_units.py:565` covers it, with a `reader` unit whose changelog is a folder. I read that test but didn't run it, and I didn't run any tests.

## Notes
- NIT: scripts/register_github.py:256: a failed reading that began before a newer successful one still saves `why` and `tried` over that newer copy. The holders stay, but `status` then says GitHub couldn't be reached even though a later reading got through. Giving the failure save the same `_newer()` check (leaving the newer copy's `why` as it is) would close this. {robustness S low}
- NIT: docs/REFERENCE.md:2817: the rewrapped paragraph leaves one line at 133 characters, past the file's usual width of about 100. {docs S low}
- The directory nit I raised in round 1 (`scripts/sdlc.py:11634`) is resolved by the fix above.
- What's done well: the refusal comes before any write and names the fix. The docstring says only a path that wasn't there is listed as created.
