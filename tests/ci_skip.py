"""714: whether `check.yml` skips its suite on a push to the base branch, the `scope` job's step.

A push to the base branch that GitHub's merge of a pull request made needs no second run of the
suite when the pull request's head was tested with the same tree: its `[git] pr_checks` jobs ran
there, and the base branch's ruleset required them before the merge. `decide()` says `skip` only
when every condition holds, in this order, reading GitHub through the `read` it is given only once
the push is to the base branch:

- the event is a push and its ref is the base branch;
- the checked-out `.sdlc/config.toml` names a non-empty `[git] pr_checks` list of strings;
- a pull request listed for the pushed commit is merged onto the base branch, and its
  `merge_commit_sha` is the pushed commit;
- its head is another commit (a direct landing pushes the head itself);
- the head's tree is the pushed commit's;
- on the head, every name in `pr_checks` has a check run by GitHub Actions, and each such run
  completed as `success`: `skipped`, `neutral`, pending, missing and failed are not passed.

`main()` fails towards running: any error, from `gh` or a field or the config, writes
`skip=false`, and it always exits 0. The workflow skips the suite only on a positive `true`.
Standard library alone, so the runner needs no install; it makes no git call and writes nothing
but the one `GITHUB_OUTPUT` line.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tomllib
from collections.abc import Callable, Mapping
from pathlib import Path

GH_TIMEOUT = 60
APP = "github-actions"


def gh_read(path: str):
    """The JSON `gh api <path>` prints; raises when gh fails or prints none."""
    done = subprocess.run(
        ["gh", "api", path],
        capture_output=True,
        encoding="utf-8",
        errors="replace",
        timeout=GH_TIMEOUT,
        check=False,
    )
    if done.returncode != 0:
        raise RuntimeError(f"gh api {path} exited {done.returncode}: {done.stderr.strip()[:200]}")
    return json.loads(done.stdout)


def _tree(read: Callable, repo: str, sha: str) -> str:
    return read(f"repos/{repo}/commits/{sha}")["commit"]["tree"]["sha"]


def decide(
    *, event: str, ref: str, base: str, sha: str, repo: str, config: str, read: Callable
) -> tuple[bool, str]:
    """(skip, why) for the push of `sha` to `ref`. Pure but for `read(path)`, the JSON of a `gh
    api` path, called only once the push is to `base`; a field missing raises."""
    if event != "push" or not base or ref != f"refs/heads/{base}":
        return False, f"not a push to the base branch ({event} {ref})"
    names = tomllib.loads(config).get("git", {}).get("pr_checks")
    if not isinstance(names, list) or not names or not all(isinstance(n, str) for n in names):
        return False, "the config names no [git] pr_checks"
    pulls = read(f"repos/{repo}/commits/{sha}/pulls")
    if not isinstance(pulls, list):
        raise ValueError("the pull requests for the commit are not a list")
    merged = [
        p
        for p in pulls
        if p["merged_at"] and p["base"]["ref"] == base and p["merge_commit_sha"] == sha
    ]
    if not merged:
        return False, f"no pull request onto {base} was merged as {sha}"
    pull = merged[0]
    head = pull["head"]["sha"]
    if head == sha:
        return False, f"#{pull['number']}'s head is the pushed commit: a direct landing"
    tree = _tree(read, repo, sha)
    if _tree(read, repo, head) != tree:
        return False, f"#{pull['number']}'s head {head} has another tree than {sha}"
    found = read(f"repos/{repo}/commits/{head}/check-runs?filter=latest&per_page=100")
    runs = found["check_runs"]
    for name in names:
        own = [r for r in runs if r["name"] == name and r["app"]["slug"] == APP]
        if not own:
            return False, f"no {name} check ran on #{pull['number']}'s head {head}"
        if any(r["status"] != "completed" or r["conclusion"] != "success" for r in own):
            return False, f"{name} did not pass on #{pull['number']}'s head {head}"
    return True, (
        f"#{pull['number']} was merged as {sha}, its head {head} shares tree {tree}, "
        f"and {', '.join(names)} passed there"
    )


def main(
    env: Mapping[str, str] | None = None,
    read: Callable | None = None,
    config: Path | None = None,
) -> int:
    """Write `skip=true` or `skip=false` to `GITHUB_OUTPUT`, print why, and exit 0."""
    env = os.environ if env is None else env
    try:
        skip, why = decide(
            event=env.get("GITHUB_EVENT_NAME", ""),
            ref=env.get("GITHUB_REF", ""),
            base=env.get("DEFAULT_BRANCH", ""),
            sha=env["GITHUB_SHA"],
            repo=env["GITHUB_REPOSITORY"],
            config=(config or Path(".sdlc/config.toml")).read_text(encoding="utf-8"),
            read=read or gh_read,
        )
    except Exception as e:
        skip, why = False, f"the lookup failed, so the suite runs: {type(e).__name__}: {e}"
    print(f"skip={'true' if skip else 'false'}: {why}")
    out = env.get("GITHUB_OUTPUT")
    if out:
        try:
            with open(out, "a", encoding="utf-8", newline="\n") as f:
                f.write(f"skip={'true' if skip else 'false'}\n")
        except OSError as e:
            print(f"could not write {out}, so the suite runs: {e}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
