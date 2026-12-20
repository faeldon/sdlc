
Open questions resolved:
- **Which fix for the behaviour check's commonest shape?** The prompt rule (R11). The code settles it: `agent` writes the record of a session's calls only after the session ends, so the script can't hand the calls over before the first reply. Handing them over at the mend would only cut reasks, and a fresh mend can already cite an earlier run's calls, since the judge reads every run. If you want the "both" option anyway, it is one more requirement: the mend's never-ran problem names the evidence record to cite from.
- **Does the record go on `runs/mend-causes`' line or in a file of its own?** A file of its own, `runs/never-ran.jsonl`. `autonomy_counts()` splits the causes line at its last space, a command holds spaces and newlines, and changing the line's format would change what an existing record means.

Left for you:
- **Is the `&&` chain reading (R8–R10) wanted now?** The intent's 9 builder refusals mix chains with `| tail` added or dropped, and the split between them isn't given. If the `| tail` cases outnumber the chains, R8 isn't the builder's commonest fix. Without R8–R10, the change still records and counts every shape. Also yours: whether loosening exact matching for `&&` chains is acceptable at all (see Contracts touched).
- **Do R6's six shapes match how you split the transcripts?** In your reading, "nearest call a different command" falls under `alike` or `unseen`, and "same command, other arguments" under `alike`. If you want those two told apart by more than the first word, say what the rule should be.
- **Should R8's reading also apply to the behaviour check?** As drafted it does, with a failing command staying a finding.

Nits: none were offered for these paths, and none are taken in. The spec has no `Nits taken in:` line.

Design notes: none were named in the prompt, so none were read.
