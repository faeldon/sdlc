"""443: a change's gate goes red only for its own code, never for the words in its name. A
builder's prompt names the factory's script by its absolute path (`check_line()`), and that path
holds the worktree's slug, so a test asserting a word is absent from a prompt reads the prompt
with that path taken out (`unpathed()`) whenever the word is one a slug could hold.
"""

from __future__ import annotations

import ast
import re
from pathlib import Path

from factory_helpers import NAME, _change, factory, slug_holding, unpathed

TESTS = Path(__file__).resolve().parent
# What a slug is made of (`slugify()`): a guard of these alone is one a slug can hold.
SLUG_WORD = re.compile(r"[a-z0-9-]+")
# The names a test gives an agent's prompt.
PROMPT_NAMES = {"prompt", "prompts", "told"}
# The names that hold prompts only where a test fills them with one (`_held()`): elsewhere they
# hold a path, a call's arguments or an environment (nit 2026-12-18-13).
HOLDER_NAMES = {"seen", "sent"}


def test_a_slug_never_reaches_a_swept_assertion(tmp_path, monkeypatch) -> None:
    """Outcome 1: under a worktree whose slug holds every guarded word, a builder's prompt holds
    each word through its path alone, and `unpathed()` takes exactly that path out: the word
    stays where the prompt's own text says it."""
    words = ["later", "2026-12-10-1", "two things", "name it"]
    script = slug_holding(monkeypatch, *words)
    assert "later-2026-12-10-1-two-things-name-it" in script.as_posix()
    root = _change(tmp_path)
    folder = root / ".sdlc" / "work" / NAME
    state, _ = factory.run_state.loop_state(root, "008", None)
    prompt = factory._task(root, folder, state, "build", "builder", None)[0]
    assert script.as_posix() in prompt, "the builder is told the script by its path"
    for word in ("later", "2026-12-10-1"):
        assert word in prompt and word not in unpathed(prompt), word
    assert "<factory.py> check 008" in unpathed(prompt)
    assert "later" in unpathed(prompt + "\nDo it later.\n"), "only the path is taken out"


def _held(node: ast.AST) -> set[str]:
    """The `HOLDER_NAMES` that `node`, nested functions included, fills with an agent's prompt:
    appends the value after `-p` to (`seen.append(argv[argv.index("-p") + 1])`)."""
    return {
        n.func.value.id
        for n in ast.walk(node)
        if isinstance(n, ast.Call)
        and isinstance(n.func, ast.Attribute)
        and n.func.attr == "append"
        and isinstance(n.func.value, ast.Name)
        and n.func.value.id in HOLDER_NAMES
        and any(
            isinstance(c, ast.Constant) and c.value == "-p" for a in n.args for c in ast.walk(a)
        )
    }


def _givers(tree: ast.Module) -> set[str]:
    """The module's helpers that fill a holder with prompts and return it (`_prompts()`)."""
    return {
        n.name
        for n in tree.body
        if isinstance(n, ast.FunctionDef)
        and any(
            isinstance(r, ast.Return) and isinstance(r.value, ast.Name) and r.value.id in _held(n)
            for r in ast.walk(n)
        )
    }


def _prompt_names(node: ast.AST, givers: set[str]) -> set[str]:
    """The names holding a prompt in the top-level statement `node`: `PROMPT_NAMES`, the holders
    it fills itself, and those it takes from a call to one of `givers`."""
    taken = set()
    for n in ast.walk(node):
        targets = (
            n.targets
            if isinstance(n, ast.Assign)
            else [n.target]
            if isinstance(n, ast.AnnAssign)
            else []
        )
        value = getattr(n, "value", None)
        if (
            isinstance(value, ast.Call)
            and isinstance(value.func, ast.Name)
            and value.func.id in givers
        ):
            taken |= {t.id for t in targets if isinstance(t, ast.Name) and t.id in HOLDER_NAMES}
    return PROMPT_NAMES | _held(node) | taken


def _guards(path: Path) -> list[tuple[int, str, str]]:
    """Each `<word> not in <prompt>` in `path` whose word a slug could hold: its line, its word
    and the prompt's expression. A word is a string literal or a module constant naming one; a
    prompt is any name `_prompt_names()` gives for the top-level statement it is in."""
    tree = ast.parse(path.read_text(encoding="utf-8"))
    consts = {
        t.id: n.value.value
        for n in tree.body
        if isinstance(n, ast.Assign) and isinstance(n.value, ast.Constant)
        for t in n.targets
        if isinstance(t, ast.Name) and isinstance(n.value.value, str)
    }
    givers = _givers(tree)
    found = []
    for top in tree.body:
        prompts = _prompt_names(top, givers)
        for node in ast.walk(top):
            if not isinstance(node, ast.Compare):
                continue
            left = node.left
            for op, right in zip(node.ops, node.comparators, strict=True):
                if isinstance(op, ast.NotIn):
                    word = (
                        left.value
                        if isinstance(left, ast.Constant)
                        else consts.get(left.id)
                        if isinstance(left, ast.Name)
                        else None
                    )
                    names = {n.id for n in ast.walk(right) if isinstance(n, ast.Name)}
                    if isinstance(word, str) and SLUG_WORD.fullmatch(word) and names & prompts:
                        found.append((node.lineno, word, ast.unparse(right)))
                left = right
    return found


def test_no_prompt_assertion_guards_a_word_a_slug_can_hold() -> None:
    """Outcome 1, for the tests still to come: a word a slug could hold is asserted absent only
    from a prompt read through `unpathed()`, so the slug of the change that runs it can't hold
    it."""
    exposed = [
        f"{path.name}:{line}: {word!r} not in {right}"
        for path in sorted(TESTS.glob("test_*.py"))
        for line, word, right in _guards(path)
        if "unpathed(" not in right
    ]
    assert exposed == []


def test_the_guard_finds_an_exposed_assertion(tmp_path) -> None:
    """The scan above can fail: it finds a bare word, and a module constant, guarded on a prompt
    read whole, and passes one read through `unpathed()` or holding a space. Nit 2026-12-18-13:
    it reads `seen` and `sent` as prompts in a function that fills them with the prompt after
    `-p`, or takes them from a helper that does, and never where they hold anything else."""
    sample = tmp_path / "test_sample.py"
    sample.write_text(
        'NIT = "2026-12-10-1"\n'
        "def test_x(prompt):\n"
        '    assert "later" not in prompt and NIT not in prompt.split("x", 1)[1]\n'
        '    assert "later" not in unpathed(prompt) and "two things" not in prompt\n'
        "def _prompts(monkeypatch):\n"
        "    seen = []\n"
        "    def session(argv, cwd):\n"
        '        seen.append(argv[argv.index("-p") + 1])\n'
        "    return seen\n"
        "def test_y(monkeypatch):\n"
        "    seen = _prompts(monkeypatch)\n"
        '    assert "sooner" not in seen[-1]\n'
        "def test_z():\n"
        "    sent = []\n"
        '    claude = lambda argv, cwd: sent.append(argv[argv.index("-p") + 1])\n'
        '    assert "soon" not in sent[-1] and "soon" not in unpathed(sent[-1])\n'
        "def test_w(tmp_path):\n"
        '    seen, sent = tmp_path / "seen", {"args": []}\n'
        '    assert "hold" not in seen.read_text() and "--force" not in sent["args"]\n'
        "def test_v():\n"
        "    sent = []\n"
        "    run = lambda argv: sent.append(argv)\n"
        '    assert "--force" not in sent[-1]\n',
        encoding="utf-8",
    )
    found = [(word, "unpathed(" in right) for _, word, right in _guards(sample)]
    assert found == [
        ("later", False),
        ("2026-12-10-1", False),
        ("later", True),
        ("sooner", False),
        ("soon", False),
        ("soon", True),
    ]
