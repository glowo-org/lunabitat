import itertools

import numpy as np

WIDE = 16  # characters in a bar from 0 to 1; the web gives a text panel about 65 characters


def _table(rows):
    """Rows of texts as columns that line up."""
    wide = [max(len(r[k]) for r in rows) for k in range(len(rows[0]))]
    return "\n".join("  ".join(c.ljust(w) for c, w in zip(r, wide)).rstrip() for r in rows)


def _bar(p):
    full = int(round(WIDE * min(max(p, 0.0), 1.0))) if np.isfinite(p) else 0
    return f"{p:.3f} " + "━" * full + "·" * (WIDE - full)


def _states(args):
    """The states (a, value, b, value) of the two causes of a thing that happen in some world of the story."""
    causes, chance = np.asarray(args["causes"]), np.asarray(args["chance"])
    w = np.array(list(itertools.product((0, 1), repeat=len(causes))))
    w = np.hstack([w, np.zeros((len(w), 1), int)])  # one more column of 0, at -1: the cause that is not there
    true = np.stack([chance[i, w[:, a], w[:, b]] for i, (a, b) in enumerate(causes)], axis=1)
    w = w[(np.where(w[:, :-1] == 1, true, 1 - true) > 0).all(axis=1)]
    return {(a, v, b, x) for a, b in causes.tolist() for v, x in np.unique(w[:, [a, b]], axis=0).tolist()}


def _story(args, names):
    """Every thing with its chance, one line for each state of its causes; "(never)" where that state cannot happen."""
    happens = _states(args)
    rows = [["thing", "when", "chance"]]
    word = ("false", "true")
    for name, (a, b), c in zip(names, np.asarray(args["causes"]), np.asarray(args["chance"])):
        for v in (0, 1) if a >= 0 else (0,):
            for w in (0, 1) if b >= 0 else (0,):
                when = [f"{k} is {word[x]}" for k, x in ((a, v), (b, w)) if k >= 0]
                rows.append([name if v == w == 0 else "", ", ".join(when) or "always", f"{c[v, w]:g}" + ("" if (a, v, b, w) in happens else "  (never)")])
    return _table(rows)


def render(args, expected, got, v):
    """The story in words, then each thing with its chance before and after something was seen, as bars; a submission's
    answer stands under the asked one. So you see how a sign moves its causes, and through them the other things."""
    seen, ask = np.asarray(args["seen"]), int(args["ask"])
    names = [f"{i} {n}".rstrip() for i, n in enumerate(args["_names"])]
    look = [["seen", f"{names[i]}: {'true' if s else 'false'}"] for i, s in enumerate(seen) if s >= 0] + [["asked", names[ask]]]
    lines = []
    for i, name in enumerate(names):
        role = "  asked" if i == ask else f"  seen: {'true' if seen[i] else 'false'}" if seen[i] >= 0 else ""
        lines += [[name, "before", _bar(float(args["_before"][i]))], [role, "after", _bar(float(args["_after"][i]))]]
        if i == ask and got is not None and np.size(got) == 1 and np.asarray(got).dtype.kind in "biuf":
            lines.append(["", "yours", _bar(float(np.asarray(got).reshape(())))])
    return [
        {"label": "Input", "panels": [v.text(_story(args, names), "The story", str(args["_about"]) or None),
                                      v.text(_table(look), "What you saw, and what is asked")]},
        {"label": "Output", "panels": [v.text(_table(lines), "The chance of each thing, before and after you saw something")]},
    ]
