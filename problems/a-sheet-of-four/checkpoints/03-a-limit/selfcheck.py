"""The page after says that its program prints a number within 0.02 of the answer. The program is taken from the page
as each variant shows it, and run with a seed of its own for every variant."""
import contextlib
import io
import json
import random
import re
from pathlib import Path

import templates

HERE = Path(__file__).resolve().parent
NEAR = 0.02


def errors() -> list[str]:
    problem, out = HERE.parents[1], []
    code = re.search(r"```python\n(.*?)```", (HERE / "after.md").read_text(encoding="utf8"), re.S).group(1)
    seen = {}
    for index in range(templates.count(problem)):
        p = templates.params(problem, index)
        c, limit = p["good"] / p["of"], p["limit"]
        if (c, limit) in seen:
            continue
        shown = templates.render(code, {**p, "show": {"c": json.dumps(c)}})
        answer = sum(n * (1 - c) ** (n - 1) * c for n in range(1, limit)) + limit * (1 - c) ** (limit - 1)
        printed = io.StringIO()
        random.seed(900 + index)
        with contextlib.redirect_stdout(printed):
            exec(shown, {"__name__": "page"})
        seen[c, limit] = float(printed.getvalue()) - answer
        if abs(seen[c, limit]) >= NEAR:
            out.append(f"variant {index}: the program of the page is {seen[c, limit]:+.4f} away from the answer")
    return out
