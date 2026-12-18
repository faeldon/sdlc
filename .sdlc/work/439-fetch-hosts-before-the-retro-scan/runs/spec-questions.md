
Resolved:
- **Which remote: `origin` always, or the base branch's upstream?** The base branch's configured upstream when it names a remote, else `origin`, else `no-remote`. Git already records that pairing as `%(upstream)`, which the scan can read with the `for-each-ref` it is allowed. A host that tracks `upstream` rather than `origin` is fetched from where its base actually comes from.
- **Fetch only the base branch, or the remote's default refs?** Only the base branch, through one explicit refspec into `refs/remotes/`. The scan reads nothing else. The default refspecs can write tags and, on a mirror-style config, local branches, which the intent's constraints forbid.
- **Should the retro skill offer the fetch, or only mention it?** Only mention it (R13). The intent's Outcome already settles it: `--fetch` "is run by the person, never by a skill", and "the retro itself never fetches". Offering it behind the skill's own prompt would need an `allowed-tools` rule for a command that writes, and would change the retro's WAIT.

Left for you:
- **The timeout.** I set `HOST_FETCH_TIMEOUT` to 60 seconds per host. A host whose SSH key needs a passphrase may prompt in the terminal and run into that limit, and it then shows as `unreachable`. A longer limit waits longer on a dead remote. Say if you want a different number.
- **How stale a tracking ref is.** A host fetched months ago is still counted as read `at remote`. Reporting the age of each tracking ref (a count of hosts per age band) would make that visible, but it is a new figure the intent didn't ask for. I left it out.
- **Nits.** The prompt offered none, so I took none in and the Requirements have no `Nits taken in:` line.
