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


def _guards(path: Path) -> list[tuple[int, str, str]]:
    """Each `<word> not in <prompt>` in `path` whose word a slug could hold: its line, its word
    and the prompt's expression. A word is a string literal or a module constant naming one."""
    tree = ast.parse(path.read_text(encoding="utf-8"))
    consts = {
        t.id: n.value.value
        for n in tree.body
        if isinstance(n, ast.Assign) and isinstance(n.value, ast.Constant)
        for t in n.targets
        if isinstance(t, ast.Name) and isinstance(n.value.value, str)
    }
    found = []
    for node in ast.walk(tree):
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
                if isinstance(word, str) and SLUG_WORD.fullmatch(word) and names & PROMPT_NAMES:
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
    read whole, and passes one read through `unpathed()` or holding a space."""
    sample = tmp_path / "test_sample.py"
    sample.write_text(
        'NIT = "2026-12-10-1"\n'
        "def test_x(prompt):\n"
        '    assert "later" not in prompt and NIT not in prompt.split("x", 1)[1]\n'
        '    assert "later" not in unpathed(prompt) and "two things" not in prompt\n',
        encoding="utf-8",
    )
    found = [(word, "unpathed(" in right) for _, word, right in _guards(sample)]
    assert found == [("later", False), ("2026-12-10-1", False), ("later", True)]
