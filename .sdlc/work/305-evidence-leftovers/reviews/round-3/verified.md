- KEPT: behaviour: C1: plugins/factory/scripts/factory.py:4383 and scripts/factory_records.py:1425: through a linked checkout, a path to an in-checkout symlink that points outside is left unmarked, so it reads differently from the direct run; mark the leading part that reaches the main checkout, keep the rest as written, and test it

## Notes

- **The defect:** `_through_links()` calls `Path(m[0]).resolve()` on the whole token, which follows a link such as `venv-python` out of the checkout. `relative_to(home)` then raises `ValueError`, and the token is returned unchanged.
- **Why the two runs differ:** the direct path is marked by `_marked(text, main, …)` on its literal prefix before any resolving. The linked path doesn't match that prefix, so it never becomes `<path-to-clone>/venv-python`. This misses Outcome 2 of the intent. The `factory_records.py` copy has the same code.
- **Test gap:** `test_a_main_checkout_through_a_symlink_is_marked` covers linked paths, globs and trailing slashes, but no symlink inside the checkout.
- **For the fix:** resolving the whole path also rewrites an in-checkout link that points to another place in the checkout as its target. Matching only the leading part covers that case too.
- **What I ran:** `git status`, `git diff` on the two scripts, greps, the tail of `build/round-3.gate.md` (validation passed), and `ls -l .venv/bin/python`, which is a link out of the checkout, as the change says. I didn't reproduce the refusal, since that needs a new symlink on disk. I settled it by reading the code.
