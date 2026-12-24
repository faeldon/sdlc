VERDICT: PASS

## Notes

- **End-to-end path:** the Approach names no command a person runs, so I called `Tracker.defused` in `scripts/trackers/github.py` directly.
  - It quoted the reference after a task box in all 84 cases I tried: the markers `-`, `+`, `*`, `1.`, `1)`, `> -` and an indented `-`, each with `[ ]`, `[x]` and `[X]`, and all four reference forms.
  - A second pass added nothing, and only backticks were added.
  - `see\n- [ ] #12` and `Fixes [the bug](#12)` were sent unchanged, as the intent's Outcome says.
  - My first attempt at this script failed because it looked for `defused` on the module instead of on `Tracker`. That was my script's error, not the change's, and the corrected run is the one cited below.
- **Named tests:** the `defused`, `pair_apart` and `no_pair` selection in `tests/test_pull_request.py` passed, with 171 passed and 306 deselected.
- **`checks.md`:** the change folder has none, so there is no acceptance check to predict.
- **Suite:** the gate record `build/land-1.gate.md` is a PASS. It ran `./check.sh --rest` and reused round 1's attempt on tree `a4fd4766bc97aeda`. I did not run the gate or the whole suite.
- **GitHub behaviour:** whether GitHub closes an issue through a task box can't be told offline. The intent says it needn't be, because the quoting errs towards a match.

## Evidence

$ uv run --group dev pytest tests/test_pull_request.py -q -k 'defused or pair_apart or no_pair'

$ PYTHONDONTWRITEBYTECODE=1 uv run --quiet --no-project python -c '
import importlib.util
s=importlib.util.spec_from_file_location("g","scripts/trackers/github.py");g=importlib.util.module_from_spec(s);s.loader.exec_module(g)
d=g.Tracker.defused
bad=0;n=0
for m in ["-","+","*","1.","1)","> -","  -"]:
  for b in ["[ ]","[x]","[X]"]:
    for r in ["#12","o/r#12","gh-12","https://github.com/o/r/issues/12"]:
      t=f"Fixes:\n{m} {b} {r}";o=d(t);n+=1
      if o!=f"Fixes:\n{m} {b} `{r}`" or d(o)!=o or o.replace("`","")!=t: bad+=1;print(repr(t),repr(o))
print(n,"cases",bad,"bad")
for t in ["Fixes:\n- [ ] #12","see\n- [ ] #12","Fixes [the bug](#12)"]: print(repr(t),"->",repr(d(t)))
'

$ git diff e8f036b6691e003e6fa8cf93d113e9a004378b6d...HEAD -- scripts tests
