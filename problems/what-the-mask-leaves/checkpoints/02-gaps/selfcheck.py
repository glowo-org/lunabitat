"""The page after says that its program prints a number within 0.02 of the answer. The program is taken from the page
as the variants show it, and run once for every chance, on the longest texts that have it: they spread the most."""
import contextlib
import io
import random
import re
from pathlib import Path

import templates

HERE = Path(__file__).resolve().parent
NEAR = 0.02


def errors() -> list[str]:
    problem, out = HERE.parents[1], []
    code = re.search(r"```python\n(.*?)```", (HERE / "after.md").read_text(encoding="utf8"), re.S).group(1)
    variants = [(templates.params(problem, i), i) for i in range(templates.count(problem))]
    longest = {p["chance"]: (p, i) for p, i in sorted(variants, key=lambda t: (t[0]["words"], -t[1]))}
    for p, index in longest.values():
        n, c = p["words"], p["chance"] / 100
        shown = templates.render(code, {**p, "show": {"c": str(c)}})
        printed = io.StringIO()
        random.seed(700 + index)
        with contextlib.redirect_stdout(printed):
            exec(shown, {"__name__": "page"})
        off = float(printed.getvalue()) - (c + (n - 1) * c * (1 - c))
        if abs(off) >= NEAR:
            out.append(f"variant {index}: the program of the page is {off:+.4f} away from the answer")
    return out
