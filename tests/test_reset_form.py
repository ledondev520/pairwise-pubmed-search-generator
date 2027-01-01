import ast
from pathlib import Path


def load_reset_proximity_state():
    source = Path(__file__).parents[1] / "pairwise-pubmed.py"
    tree = ast.parse(source.read_text())
    function = next(
        node for node in tree.body
        if isinstance(node, ast.FunctionDef) and node.name == "reset_proximity_state"
    )
    namespace = {}
    exec(compile(ast.Module([function], type_ignores=[]), str(source), "exec"), namespace)
    return namespace["reset_proximity_state"]


def test_reset_restores_unchecked_proximity_checkbox():
    reset = load_reset_proximity_state()
    state = {"proximity_kw": False, "pd": 9, "pf": "ad"}

    reset(state)

    assert state == {"proximity_kw": True, "pd": 2, "pf": "tiab"}
