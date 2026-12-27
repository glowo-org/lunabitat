"""Problems that hand out a program and let a few of its lines change (D-031).

A code step with a `base.py` in its folder and `max_changed_lines: N` in its frontmatter starts the
learner's editor from that program, and takes a submission only if at most N lines of it differ. The
count is the smallest number of lines to replace, add or remove; blank lines, lines that hold only a
comment and spaces at the end of a line do not count. A changed line has at most MAX_LINE characters
and one statement, so that a line stays a line.

web/src/lib/edits.ts counts the same way while the learner types; edits_cases.json holds cases for both
(`python judge/edits.py` checks them here, `pnpm test` there).
"""

from __future__ import annotations

import io
import json
import tokenize
from pathlib import Path

MAX_LINE = 100


def _lines(text: str) -> list[tuple[int, str]]:
    """The lines that count, with their numbers from 1."""
    rows = [(n, r.rstrip()) for n, r in enumerate(text.replace("\r\n", "\n").split("\n"), 1)]
    return [(n, r) for n, r in rows if r.strip() and not r.lstrip().startswith("#")]


def changes(base: str, text: str) -> tuple[int, list[int]]:
    """How many lines differ, and which lines of `text` are new or replaced."""
    a, b = [r for _, r in _lines(base)], _lines(text)
    d = [[0] * (len(b) + 1) for _ in range(len(a) + 1)]
    for i in range(len(a) + 1):
        for j in range(len(b) + 1):
            if not i or not j:
                d[i][j] = i + j
            else:
                d[i][j] = min(d[i - 1][j - 1] + (a[i - 1] != b[j - 1][1]), d[i - 1][j] + 1, d[i][j - 1] + 1)
    i, j, new = len(a), len(b), []
    while i or j:
        if i and j and d[i][j] == d[i - 1][j - 1] + (a[i - 1] != b[j - 1][1]):
            i, j = i - 1, j - 1
            if a[i] != b[j][1]:
                new.append(b[j][0])
        elif j and d[i][j] == d[i][j - 1] + 1:
            j -= 1
            new.append(b[j][0])
        else:
            i -= 1
    return d[-1][-1], new[::-1]


def _semicolons(text: str) -> int:
    try:
        return sum(t.type == tokenize.OP and t.string == ";" for t in tokenize.generate_tokens(io.StringIO(text).readline))
    except (tokenize.TokenError, IndentationError, SyntaxError):
        return 0  # it will not run either, and the run says why


def refusal(base: str, text: str, limit: int) -> str | None:
    """Why this submission is not taken; None when it keeps to the rules."""
    n, new = changes(base, text)
    if n > limit:
        where = f" (line{'s' * (len(new) != 1)} {', '.join(map(str, new[:12]))}{', …' if len(new) > 12 else ''})" if new else ""
        return f"{n} lines differ from the given program{where}, and at most {limit} may"
    rows = text.replace("\r\n", "\n").split("\n")
    for k in new:
        if len(rows[k - 1].rstrip()) > MAX_LINE:
            return f"line {k} has {len(rows[k - 1].rstrip())} characters; a line you change may have {MAX_LINE}"
    if _semicolons(text) > _semicolons(base):
        return "a line holds one statement: no `;`"
    return None


if __name__ == "__main__":
    cases = json.loads((Path(__file__).parent / "edits_cases.json").read_text())
    for c in cases:
        got = changes("\n".join(c["base"]), "\n".join(c["text"]))
        assert got == (c["n"], c["lines"]), f"{c['name']}: {got}, not {(c['n'], c['lines'])}"
    print(f"{len(cases)} cases right")
