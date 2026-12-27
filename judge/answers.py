"""Answer checkpoints (`kind: answer`, D-018): the learner types numbers, vectors and matrices.

A checkpoint folder holds ref.py and wrong/wa_*.py, each defining `answer(p) -> dict`: one value
per field (a number, a list for a vector, a list of rows for a matrix), computed from the variant's
parameters `p` (F-011; `{}` for a problem without variants). ref.py's may be `answer(p, got=None)`: it is
then called again with what the learner sent, for answers that go on from the learner's own, such as a
walk judged step by step, or for any table that keeps some rules. It may then `raise answers.Refused("...")` for
an answer that is none, such as a test on five pages where twenty are asked, or `answers.Missed("...")` for one that is
well formed and does not do what is asked: the learner reads the reason. `answers.whole(v)` reads a count, also one typed
as `0.55*180`. The checkpoint's frontmatter may set:

    fields: [x, P]          the fields in the order the form shows them (default: ref's order)
    label_x: "..."          markdown shown before the field (default `$x$`); may use the variant's parameters
    label_P_rows: [...]     names in front of the rows of boxes, and label_P_columns: [...] above the columns, plain
                            words, as many as there are; a translation lays its own over them, like label_P
    label_P_accepted: "..." what is said to be accepted on the submit page, where many answers are, in place of "within
                            0.0001 of the exact value"
    up_to_P: scale          compare up to sign, scale, order (a set of numbers) or span (one vector per
                            row; any basis of the same subspace passes)
    shape_P: free           do not show the expected shape: the learner types rows (needed when the
                            shape itself is part of the answer, e.g. the dimension of a null space)
    tolerance: 1e-4         absolute and relative tolerance (default DEFAULT_TOLERANCE)
    on_P: land              the learner answers on a figure (D-031): `land(p)` of figures.py returns draw.Handles,
                            things to place, one per entry of the field, in the place of the boxes
    within_P: 0.3           how far from its place each may be: a distance in the units of the figure, or degrees for
                            arrows; may use the variant's parameters. Each is judged by itself
                            Where a whole stretch is right (any cut between two scores), ref.py returns the learner's
                            own place inside it, and else a place further from it than within_P
    figure_P: photo         a figure of the pages shown again above the field, on the submit page, where the brief is not in
                            sight: `photo(p)` of figures.py
    marks_P: program        the learner marks lines of a listing (D-031): `program(p)` of figures.py returns its text,
                            or (heading, text) for a table, whose heading cannot be marked (what stands in it before a
                            tab names the column of the line numbers),
                            and the field is the list of the right line numbers, from 1. All marks are judged
                            together, and the result says neither which one is right nor how many are

An entry may be a decimal or an exact expression: `2/3`, `-sqrt(3)/2`, `pi/4`, `2^-3`, `cos(pi/6)`.
The submission is JSON: {"fields": {"x": "2/3", "v": ["1", "0"], "P": [["1", "0"], ["0", "1"]],
"B": "1 0 -1\\n0 1 2"}} (a free field is text: one row per line, entries split by spaces or commas).
"""

from __future__ import annotations

import ast
import math
import operator
import re

import numpy as np

UP_TO = ("sign", "scale", "order", "span")
DEFAULT_TOLERANCE = 1e-4
MAX_ENTRY_CHARS = 120
MAX_ENTRIES = 400

_FUNCS = {"sqrt": math.sqrt, "sin": math.sin, "cos": math.cos, "tan": math.tan, "asin": math.asin,
          "acos": math.acos, "atan": math.atan, "atan2": math.atan2, "exp": math.exp, "log": math.log,
          "ln": math.log, "abs": abs}
_CONSTS = {"pi": math.pi, "e": math.e}
_BINARY = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv,
           ast.Pow: operator.pow}
_UNARY = {ast.UAdd: operator.pos, ast.USub: operator.neg}


class AnswerError(ValueError):
    """An entry or a submission that cannot be read; the message is for the learner."""


class Refused(AnswerError):
    """An answer that breaks a rule the page states; raised by ref.py, the message is for the learner."""


class Missed(AnswerError):
    """A well-formed answer that does not do what is asked, with what it misses; raised by ref.py."""


def whole(v: float) -> int | None:
    """The whole number a typed value stands for, or None: 0.55 * 180 comes out a little above 99."""
    n = round(v)
    return n if abs(v - n) < 1e-6 else None


def evaluate(text: str) -> float:
    """The value of one typed entry: a number or a small arithmetic expression, never code."""
    t = str(text).strip()
    if not t:
        raise AnswerError("an entry is empty")
    if len(t) > MAX_ENTRY_CHARS:
        raise AnswerError(f"an entry is longer than {MAX_ENTRY_CHARS} characters")
    t = t.replace("^", "**").replace("−", "-").replace("×", "*").replace("·", "*").replace("π", "pi")
    try:
        tree = ast.parse(t, mode="eval")
    except SyntaxError:
        raise AnswerError(f"`{text.strip()}` is not a number or an expression (write 2*pi, not 2pi)") from None
    try:
        value = float(_eval(tree.body))
    except AnswerError:
        raise
    except (ArithmeticError, ValueError, TypeError) as e:
        raise AnswerError(f"`{text.strip()}` cannot be computed ({e})") from None
    if not math.isfinite(value):
        raise AnswerError(f"`{text.strip()}` is not a finite number")
    return value


def _eval(node: ast.AST) -> float:
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
        return node.value
    if isinstance(node, ast.Name) and node.id in _CONSTS:
        return _CONSTS[node.id]
    if isinstance(node, ast.UnaryOp) and type(node.op) in _UNARY:
        return _UNARY[type(node.op)](_eval(node.operand))
    if isinstance(node, ast.BinOp) and type(node.op) in _BINARY:
        left, right = _eval(node.left), _eval(node.right)
        # a square of a long number is fine; a result of more than 300 digits is not (whole numbers never overflow)
        if isinstance(node.op, ast.Pow) and (abs(right) > 64 or abs(left) > 1 and abs(right) * math.log10(abs(left)) > 300):
            raise AnswerError("a power is too large")
        return _BINARY[type(node.op)](left, right)
    if (isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id in _FUNCS
            and not node.keywords and 1 <= len(node.args) <= 2):
        return _FUNCS[node.func.id](*(_eval(a) for a in node.args))
    raise AnswerError(f"`{ast.unparse(node)}` is not allowed: use numbers, + - * / ^, pi, e, sqrt, sin, cos, tan, exp, log")


def as_array(value) -> np.ndarray:
    """A reference value (number, list, list of rows) as a float array."""
    a = np.asarray(value, dtype=float)
    if a.ndim > 2:
        raise ValueError("an answer field is a number, a vector or a matrix")
    return a


def field_specs(meta: dict, expected: dict, render=lambda s: s, handles=None, listing=None, figure=None) -> list[dict]:
    """What the form shows for each field: name, label, shape (None when free), how it is compared. `handles` draws
    the figure of a field that is answered on one, `listing` writes the text whose lines are marked, `figure` draws one of the pages."""
    names = meta.get("fields") or list(expected)
    names = [names] if isinstance(names, str) else list(names)
    missing = [n for n in names if n not in expected]
    if missing:
        raise ValueError(f"ref.py answer() has no value for {', '.join(missing)}")
    out = []
    for name in names:
        up_to = meta.get(f"up_to_{name}")
        if up_to is not None and up_to not in UP_TO:
            raise ValueError(f"up_to_{name}: {up_to!r} is not one of {', '.join(UP_TO)}")
        free = str(meta.get(f"shape_{name}", "")).lower() == "free" or up_to == "span"
        a = as_array(expected[name])
        spec = {"name": name, "label": render(str(meta.get(f"label_{name}", f"${name}$"))),
                "shape": None if free else list(a.shape), "up_to": up_to,
                "tolerance": float(meta.get("tolerance", DEFAULT_TOLERANCE))}
        for side, k in (("rows", 0), ("columns", 1)):
            if (given := meta.get(f"label_{name}_{side}")) is not None:
                if spec["shape"] is None or len(spec["shape"]) <= k or not isinstance(given, list) or len(given) != spec["shape"][k]:
                    raise ValueError(f"label_{name}_{side} is a list with one name for each of the {side} of boxes")
                spec[side] = [render(str(w)) for w in given]
        if meta.get(f"label_{name}_accepted"):
            spec["accepted"] = render(str(meta[f"label_{name}_accepted"]))
        if meta.get(f"figure_{name}") and figure:
            spec["figure"] = figure(str(meta[f"figure_{name}"]))
        if meta.get(f"on_{name}"):
            spec.update(_on_figure(meta, name, a, up_to or free, render, handles))
        elif meta.get(f"marks_{name}"):
            spec.update(_on_listing(meta, name, a, up_to or free, listing))
        out.append(spec)
    return out


def _on_listing(meta: dict, name: str, expected: np.ndarray, compared: bool, listing) -> dict:
    """The text whose lines a field marks."""
    if compared or listing is None:
        raise ValueError(f"{name} marks lines: it takes no up_to_{name} or shape_{name}")
    made = listing(str(meta[f"marks_{name}"]))
    heading, text = made if isinstance(made, tuple) else (None, made)
    text = text.strip("\n")
    rows, right = text.split("\n"), expected.ravel()
    if expected.ndim != 1 or not len(right) or len(set(right)) < len(right) or any(n != int(n) or not 1 <= n <= len(rows) for n in right):
        raise ValueError(f"{name} marks lines: a list of different line numbers from 1 to {len(rows)}, not {expected.tolist()}")
    if blank := [int(n) for n in right if not rows[int(n) - 1].strip()]:
        raise ValueError(f"{name}: line {blank[0]} is blank")
    return {"shape": None, "listing": text} | ({"heading": heading} if heading else {})


def _on_figure(meta: dict, name: str, expected: np.ndarray, compared: bool, render, handles) -> dict:
    """The figure a field is answered on, and how near each entry has to be."""
    if compared or handles is None:
        raise ValueError(f"{name} is answered on a figure: it takes no up_to_{name} or shape_{name}")
    if meta.get(f"within_{name}") is None:
        raise ValueError(f"{name} is answered on a figure: within_{name} says how near is near enough")
    figure = handles(str(meta[f"on_{name}"]))
    want = [len(figure.items), 2] if figure.kind == "point" else [len(figure.items)]
    if list(expected.shape) != want:
        raise ValueError(f"{name} has shape {tuple(expected.shape)}, and its figure asks for {tuple(want)}")
    within = float(render(str(meta[f"within_{name}"])))
    if not within > 0:
        raise ValueError(f"within_{name} is {within}")
    return {"within": within, "handles": figure.config()}


# What a hand can do on a figure: a mark closer than this is a matter of luck and of the screen.
FINEST_PIXELS, FINEST_DEGREES = 5.0, 5.0


def figure_errors(meta: dict, expected: dict, specs: list[dict], handles) -> list[str]:
    """What makes a figure unfit to answer on (verify, on every variant)."""
    out = []
    for f in (f for f in specs if "handles" in f):
        figure, c = handles(str(meta[f"on_{f['name']}"])), f["handles"]
        finest = FINEST_DEGREES if figure.kind == "arrow" else FINEST_PIXELS
        if figure.pixels(f["within"]) < finest:
            unit = "degrees" if figure.kind == "arrow" else "pixels"
            out.append(f"{f['name']}: within {f['within']:g} is {figure.pixels(f['within']):.1f} {unit} on the figure, finer than a hand can place ({finest:g})")
        waiting = np.array([{"point": i["at"], "x": i["at"][0], "y": i["at"][1], "arrow": i.get("to", 0)}[figure.kind] for i in c["items"]], dtype=float)
        near = near_enough(expected[f["name"]], waiting, f)
        if any(near):
            out.append(f"{f['name']}: handle {near.index(True)} waits where it belongs")
        left, top, right, bottom = c["frame"]
        ox, sx, oy, sy = c["map"]
        for k, v in enumerate(as_array(expected[f["name"]])):
            x, y = {"point": lambda: v, "x": lambda: (v, c["items"][k]["at"][1]), "y": lambda: (c["items"][k]["at"][0], v),
                    "arrow": lambda: c["items"][k]["at"]}[figure.kind]()
            if not (left - 0.5 <= ox + sx * x <= right + 0.5 and top - 0.5 <= oy + sy * y <= bottom + 0.5):
                out.append(f"{f['name']}: the answer for handle {k} lies outside the figure")
    return out


def near_enough(expected, got: np.ndarray, spec: dict) -> list[bool]:
    """For a field answered on a figure, whether each thing stands where it belongs."""
    d = as_array(got) - as_array(expected)
    if spec["handles"]["kind"] == "arrow":
        d = np.abs((d + 180) % 360 - 180)
    else:
        d = np.hypot(d[:, 0], d[:, 1]) if d.ndim == 2 else np.abs(d)
    return [bool(x <= spec["within"]) for x in d]


def read_submission(text: str, specs: list[dict]) -> dict[str, np.ndarray]:
    """The typed values, one array per field, or AnswerError naming what cannot be read."""
    import json

    try:
        data = json.loads(text)
        fields = data["fields"]
        if not isinstance(fields, dict):
            raise TypeError
    except (ValueError, KeyError, TypeError):
        raise AnswerError("the submission is not an answer form") from None
    out, count = {}, 0
    for f in specs:
        raw = fields.get(f["name"])
        if raw is None:
            raise AnswerError(f"{f['name']} is missing")
        try:
            if f["shape"] is None:
                rows = [r for r in re.split(r"[\n;]+", str(raw)) if r.strip()]
                cells = [[c for c in re.split(r"[\s,]+", r.strip()) if c] for r in rows]
                if len({len(r) for r in cells}) > 1:
                    raise AnswerError("every row needs the same number of entries")
            elif len(f["shape"]) == 0:
                cells = raw
            elif len(f["shape"]) == 1:
                cells = list(raw)
            else:
                cells = [list(r) for r in raw]
        except TypeError:
            raise AnswerError(f"{f['name']} is not filled in as the form asks") from None
        flat = np.asarray(cells, dtype=object).ravel()
        count += flat.size
        if count > MAX_ENTRIES:
            raise AnswerError(f"more than {MAX_ENTRIES} entries")
        values = np.array([evaluate(c) for c in flat], dtype=float).reshape(np.shape(cells))
        if f["shape"] is not None and list(values.shape) != f["shape"]:
            raise AnswerError(f"{f['name']} should have shape {tuple(f['shape'])}")
        out[f["name"]] = values
    return out


def compare(expected, got: np.ndarray, spec: dict) -> tuple[bool, str | None]:
    """Whether a typed value matches the reference, and a hint that gives nothing away."""
    exp = as_array(expected)
    if "handles" in spec:
        if got.shape != exp.shape:
            return False, f"should have shape {exp.shape}"
        near = near_enough(exp, got, spec)
        return all(near), None if all(near) else f"{sum(near)} of {len(near)} in place"
    if "listing" in spec:
        return sorted(set(got.ravel())) == sorted(set(exp.ravel())), None
    tol = spec["tolerance"]
    up_to = spec["up_to"]
    if up_to == "span":
        e, g = np.atleast_2d(exp), np.atleast_2d(got)
        if g.size == 0 or e.shape[1] != g.shape[1]:
            return False, f"each vector should have {e.shape[1]} entries"
        if _rank(g, tol) < g.shape[0]:
            return False, "the vectors are not independent, so they are not a basis"
        same = _rank(e, tol) == _rank(g, tol) == _rank(np.vstack([e, g]), tol)
        return same, None if same else "these vectors span a different subspace"
    if up_to == "order":
        e, g = np.sort(exp.ravel()), np.sort(got.ravel())
        if e.shape != g.shape:
            return False, "not the right number of values"
        return _close(g, e, tol), None
    if spec["shape"] is None:
        # a free field: one typed row stands for a vector or a number, and a wrong shape is only
        # "wrong", since the shape is part of what the learner has to find
        if exp.ndim <= 1 and got.ndim == 2 and 1 in got.shape:
            got = got.ravel() if exp.ndim == 1 else got.reshape(())
        if got.shape != exp.shape:
            return False, "not the right shape"
    elif got.shape != exp.shape:
        return False, f"should have shape {exp.shape}"
    if up_to == "sign":
        return _close(got, exp, tol) or _close(-got, exp, tol), None
    if up_to == "scale":
        gg = float(np.vdot(got, got))
        if gg == 0.0:
            return False, "the zero vector is never the answer here"
        c = float(np.vdot(got, exp)) / gg
        return _close(c * got, exp, tol), None
    return _close(got, exp, tol), None


def _close(a: np.ndarray, b: np.ndarray, tol: float) -> bool:
    return bool(np.allclose(a, b, rtol=tol, atol=tol))


def _rank(a: np.ndarray, tol: float) -> int:
    if a.size == 0:
        return 0
    s = np.linalg.svd(a, compute_uv=False)
    return int((s > tol * max(1.0, float(s.max(initial=0.0)))).sum())


def form_values(expected: dict, specs: list[dict]) -> dict:
    """A submission's "fields" that types exactly the given values: how verify submits ref.py's and
    the wrong answers, and what `judge.py answer-ref` prints for end-to-end tests."""
    out = {}
    for f in specs:
        a = as_array(expected[f["name"]])
        if f["shape"] is None:
            rows = np.atleast_2d(a) if a.ndim else a.reshape(1, 1)
            out[f["name"]] = "\n".join(" ".join(repr(float(x)) for x in r) for r in rows)
        elif a.ndim == 0:
            out[f["name"]] = repr(float(a))
        elif a.ndim == 1:
            out[f["name"]] = [repr(float(x)) for x in a]
        else:
            out[f["name"]] = [[repr(float(x)) for x in r] for r in a]
    return out
