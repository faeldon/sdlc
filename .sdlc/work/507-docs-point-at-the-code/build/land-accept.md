ACCEPT: PASS

## Attempt 1

Held: Every name the factory paragraph held is still said: `python3 - "$(git merge-base HEAD main)" <<'PY' import ast, re, subprocess, sys from pathlib import Path def squeeze(text): return " ".join(text.split()) old = subprocess.run(["git", "show", f"{sys.argv[1]}:AGENTS.md"], capture_output=True, text=True, check=True, encoding="utf-8").stdout start = old.index("**The factory: `plugins/factory/`.**") end = old.find("\n\n", start) spans = sorted(set(squeeze(s) for s in re.findall(r"`([^`]+)`", old[start:end]))) texts = [Path("AGENTS.md").read_text(encoding="utf-8"), Path("plugins/factory/README.md").read_text(encoding="utf-8")] texts += [p.read_text(encoding="utf-8") for p in sorted(Path("docs").glob("*.md"))] documented = set() for pattern in ("scripts/*.py", "scripts/trackers/*.py", "plugins/factory/scripts/*.py"): for path in sorted(Path(".").glob(pattern)): tree = ast.parse(path.read_text(encoding="utf-8")) for node in ast.walk(tree): if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)): doc = ast.get_docstring(node) if doc: texts.append(doc) if not isinstance(node, ast.Module): documented.add(node.name) corpus = squeeze("\n".join(texts)) missing = [] for span in spans: if span in corpus: continue call = re.fullmatch(r"[A-Za-z_][\w.]*\(\)", span) if call and span[:-2].rsplit(".", 1)[-1] in documented: continue missing.append(span) for span in missing: print(f"not said anywhere: `{span}`") print(f"{len(spans) - len(missing)} of {len(spans)} spans found") sys.exit(1 if missing else 0) PY` isn't read-only: `$` outside single quotes
Build: 3ad94744bef4f26d
By: precheck

- held: Every name the factory paragraph held is still said: `python3 - "$(git merge-base HEAD main)" <<'PY' import ast, re, subprocess, sys from pathlib import Path def squeeze(text): return " ".join(text.split()) old = subprocess.run(["git", "show", f"{sys.argv[1]}:AGENTS.md"], capture_output=True, text=True, check=True, encoding="utf-8").stdout start = old.index("**The factory: `plugins/factory/`.**") end = old.find("\n\n", start) spans = sorted(set(squeeze(s) for s in re.findall(r"`([^`]+)`", old[start:end]))) texts = [Path("AGENTS.md").read_text(encoding="utf-8"), Path("plugins/factory/README.md").read_text(encoding="utf-8")] texts += [p.read_text(encoding="utf-8") for p in sorted(Path("docs").glob("*.md"))] documented = set() for pattern in ("scripts/*.py", "scripts/trackers/*.py", "plugins/factory/scripts/*.py"): for path in sorted(Path(".").glob(pattern)): tree = ast.parse(path.read_text(encoding="utf-8")) for node in ast.walk(tree): if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)): doc = ast.get_docstring(node) if doc: texts.append(doc) if not isinstance(node, ast.Module): documented.add(node.name) corpus = squeeze("\n".join(texts)) missing = [] for span in spans: if span in corpus: continue call = re.fullmatch(r"[A-Za-z_][\w.]*\(\)", span) if call and span[:-2].rsplit(".", 1)[-1] in documented: continue missing.append(span) for span in missing: print(f"not said anywhere: `{span}`") print(f"{len(spans) - len(missing)} of {len(spans)} spans found") sys.exit(1 if missing else 0) PY` isn't read-only: `$` outside single quotes

## Attempt 2

Verdict: PASS
Build: 3ad94744bef4f26d

- Every name the factory paragraph held is still said: exit 0, passed
    263 of 263 spans found
- The pins on the map still exist: exit 0, passed
    (no output)
- The invariants and the import are unchanged: exit 0, passed
    (no output)
- No test calls a moved name a copy: exit 0, passed
    (no output)
- Only docstrings change in the scripts: exit 0, passed
    (no output)

## Attempt 3

Verdict: PASS
Build: 9f3c5178d70719f3
By: train

- Every name the factory paragraph held is still said: exit 0, passed
    263 of 263 spans found
- The pins on the map still exist: exit 0, passed
    (no output)
- The invariants and the import are unchanged: exit 0, passed
    (no output)
- No test calls a moved name a copy: exit 0, passed
    (no output)
- Only docstrings change in the scripts: exit 0, passed
    (no output)
