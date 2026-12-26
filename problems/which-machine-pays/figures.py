"""Figures of which-machine-pays (D-020).

One colour for one role on every page: orange is the possibility that is asked about (the machine in question is the
better one; the first machine has the prize), blue the other one, and what does not fit what was seen stays empty. A full
coin is a pull that paid, an empty coin a pull that paid nothing. Briefs draw the machines and what the player has
seen; probabilities as areas and bars stand on the after pages.

`show(p, lang)` gives the pages the products, fractions and decimals that they write out.
"""
from fractions import Fraction

from draw import canvas, cases, row

WORDS = {
    "en": {
        "A": "machine A", "B": "machine B", "first": "first", "second": "second", "third": "third", "yours": "first: yours",
        "none": "no pull yet", "empty": "empty", "evenings": "prize: {}%",
        "better": "it is the better one", "worse": "the worse one", "pays": "pays",
        "first pull": "before the first pull: 0.5 and 0.5", "next pull": "after it: {} and {}",
        "start": "start", "knows": "the attendant who knows", "blind": "the attendant who does not know",
        "paid": "paid", "nothing": "nothing",
    },
    "vi": {
        "A": "máy A", "B": "máy B", "first": "máy 1", "second": "máy 2", "third": "máy 3", "yours": "máy 1: của bạn",
        "none": "chưa kéo", "empty": "trống", "evenings": "giải thưởng: {}%",
        "better": "là máy tốt hơn", "worse": "là máy kém hơn", "pays": "trúng",
        "first pull": "trước lần kéo đầu: 0.5 và 0.5", "next pull": "sau lần kéo đó: {} và {}",
        "start": "lúc đầu",
        "knows": "người trông máy biết", "blind": "người trông máy không biết",
        "paid": "trúng", "nothing": "không trúng",
    },
}
WIDE, HIGH = 86, 92  # the body of a machine


# ---- machines and coins

def _box(f, x, y, wide, high, color="gray", **kw):
    f.polygon([(x, y), (x + wide, y), (x + wide, y + high), (x, y + high)], color, **kw)


def _machine(f, x, y, name, window="?", is_open=False):
    """A machine with its lever, its top left corner at (x, y), its name above it."""
    _box(f, x, y, WIDE, HIGH, opacity=0.1, width=1.4)
    _box(f, x + 11, y + 14, WIDE - 22, 36, opacity=0, width=1.2, dashed=is_open)
    f.segment((x + 30, y + 70), (x + WIDE - 30, y + 70), "gray", width=3)
    f.segment((x + WIDE, y + 52), (x + WIDE + 12, y + 52), "gray", width=2.4)
    f.segment((x + WIDE + 12, y + 52), (x + WIDE + 12, y + 24), "gray", width=2.4)
    f.point((x + WIDE + 12, y + 21), color="gray", r=5)
    f.note((x + WIDE / 2, y - 12), name, "ink")
    f.note((x + WIDE / 2, y + 32), window, "gray")


def _coins(f, x, y, run, lang, step=19):
    """The pulls in their order, centred on x; without a pull, a note that says so."""
    for k, paid in enumerate(run):
        f.point((x + (k - (len(run) - 1) / 2) * step, y), color="ink", r=6.5, hollow=not paid)
    if not run:
        f.note((x, y), WORDS[lang]["none"], "gray")


def _hall(runs, names, lang, gap=96):
    """Machines side by side, the pulls of each under it."""
    f = canvas(len(runs) * WIDE + (len(runs) - 1) * gap + 48, 24 + HIGH + 34)
    for k, (run, name) in enumerate(zip(runs, names)):
        x = 14 + k * (WIDE + gap)
        _machine(f, x, 24, WORDS[lang][name])
        _coins(f, x + WIDE / 2, 24 + HIGH + 20, run, lang)
    return f


def which_next(p, lang="en"):
    """The overview: three machines, five pulls of the first, two of the second, none of the third."""
    return _hall([[1, 0, 1, 1, 0], [0, 1], []], ["first", "second", "third"], lang)


def one_pull(p, lang="en"):
    return _hall([p["run"][:1], []], ["A", "B"], lang)


def your_run(p, lang="en"):
    return _hall([p["run"], []], ["A", "B"], lang)


# ---- after 1: what the first pull leaves is where the next one starts

def _next_pull(p, good, lang):
    """A machine that is the better one with probability `good`: the widths are the two possibilities, the coloured
    heights how often the machine pays."""
    W, a, b = WORDS[lang], p["better"], p["worse"]
    return cases([(good, W["better"], [(a, W["pays"], "orange"), (1 - a, "", None)]),
                  (1 - good, W["worse"], [(b, W["pays"], "blue"), (1 - b, "", None)])], size=(290, 170))


def two_pulls(p, lang="en"):
    W, n = WORDS[lang], show(p, lang)["one"]
    return row(_next_pull(p, 0.5, lang), _next_pull(p, p["better"] / (p["better"] + p["worse"]), lang), gap=34, captions=[W["first pull"], W["next pull"].format(n["good_text"], n["rest_text"])])


# ---- after 2: the two possibilities, pull by pull

def pull_by_pull(p, lang="en"):
    """A bar for the start and one after each pull, cut into the two possibilities; under it the coin and how likely
    this result was with each of them."""
    a, b, run = p["better"], p["worse"], p["run"]
    wide, step, left, top, high = 58, 96, 8, 24, 120
    f = canvas(left * 2 + wide + step * len(run), top + high + 72)
    x = y = 0.5
    for k in range(len(run) + 1):
        at, mid = left + k * step, left + k * step + wide / 2
        if k:
            paid = run[k - 1]
            u, v = (a, b) if paid else (1 - a, 1 - b)
            x, y = x * u, y * v
            f.point((mid, top + high + 18), color="ink", r=6.5, hollow=not paid)
            f.note((mid, top + high + 40), f"· {u:.1f}", "orange")
            f.note((mid, top + high + 58), f"· {v:.1f}", "blue")
        else:
            f.note((mid, top + high + 18), WORDS[lang]["start"], "gray")
        good = x / (x + y)
        _box(f, at, top, wide, high * (1 - good), "blue", opacity=0.3, stroke=False)
        _box(f, at, top + high * (1 - good), wide, high * good, "orange", opacity=0.3, stroke=False)
        _box(f, at, top, wide, high, opacity=0, width=1)
        f.segment((at, top + high * (1 - good)), (at + wide, top + high * (1 - good)), "gray", width=1)
        f.note((mid, 12), f"{good:.2f}", "orange")
        if k:  # the share before the pull, carried over to where this pull starts
            f.segment((at - step + wide + 3, before), (at - 3, top + high * (1 - good)), "gray", width=1, dashed=True)
        before = top + high * (1 - good)
    return f


# ---- after 3: the next pull of each machine

def last_coin(p, lang="en"):
    """The two squares of the last coin: what is the width of "better" for A is the width of "worse" for B."""
    W, good = WORDS[lang], float(_sure(p))
    return row(_next_pull(p, good, lang), _next_pull(p, 1 - good, lang), gap=34, captions=[W["A"], W["B"]])


# ---- checkpoint 4: the attendant

def third_is_open(p, lang="en"):
    """The three machines as the player sees them: the third one is open and empty."""
    W, gap = WORDS[lang], 96
    f = canvas(3 * WIDE + 2 * gap + 48, 24 + HIGH + 30)
    for k, (name, share) in enumerate(zip(("yours", "second", "third"), p["prize"])):
        x = 14 + k * (WIDE + gap)
        _machine(f, x, 24, W[name], W["empty"] if k == 2 else "?", is_open=k == 2)
        f.note((x + WIDE / 2, 24 + HIGH + 18), W["evenings"].format(share), "ink")
    return f


def both_attendants(p, lang="en"):
    """After checkpoint 4: all evenings, a column for each machine that may have the prize; coloured, the evenings on
    which the attendant opens the third machine and it is empty. A part names the machine he opens, in one word: a
    longer text does not fit into the narrow columns. The boxes are wide enough for "third" in a column of 10%."""
    W = WORDS[lang]
    first, second, third = (v / 100 for v in p["prize"])
    wide = max(300, 37.5 / min(first, second, third))

    def evenings(second_opens_third, third_opens_third):
        opens = lambda share, color: [part for part in ((share, W["third"], color), (1 - share, W["second"], None)) if part[0]]
        return cases([(first, W["first"], opens(0.5, "orange")), (second, W["second"], opens(second_opens_third, "blue")),
                      (third, W["third"], opens(third_opens_third, None))], size=(wide, 180))

    return row(evenings(1, 0), evenings(0.5, 0.5), gap=30, captions=[W["knows"], W["blind"]])


# ---- numbers for the pages

def _dec(v, least=1) -> str:
    """An exact decimal, with at least `least` digits after the point."""
    s = f"{float(v):.8f}".rstrip("0")
    whole, _, digits = s.partition(".")
    return f"{whole}.{digits.ljust(least, '0')}"


def _frac(v: Fraction) -> str:
    return str(v.numerator) if v.denominator == 1 else rf"\frac{{{v.numerator}}}{{{v.denominator}}}"


def _value(v: Fraction, digits=4) -> str:
    """The sign and the decimal behind a fraction: "= 0.25" where it is exact, else "≈ 0.6364"."""
    exact = Fraction(round(v * 10**digits), 10**digits) == v
    return f"= {_dec(v, 2)}" if exact else rf"\approx {float(v):.{digits}f}"


def _sure(p) -> Fraction:
    """The probability that machine A is the better one, after the whole run."""
    a, b, wins = Fraction(str(p["better"])), Fraction(str(p["worse"])), sum(p["run"])
    losses = len(p["run"]) - wins
    x, y = a**wins * (1 - a)**losses, b**wins * (1 - b)**losses
    return x / (x + y)


def show(p, lang="en"):
    F, W = Fraction, WORDS[lang]
    a, b = F(str(p["better"])), F(str(p["worse"]))
    good = a / (a + b)
    again = good * a + (1 - good) * b
    one = {
        "a": _dec(a), "b": _dec(b), "x": _dec(a / 2, 2), "y": _dec(b / 2, 2), "paid": _dec((a + b) / 2, 2),
        "good": _frac(good), "good_value": _value(good), "good_text": f"{good.numerator}/{good.denominator}",
        "rest": _frac(1 - good), "rest_text": f"{(1 - good).numerator}/{(1 - good).denominator}",
        "again": _frac(again), "again_value": _value(again),
    }

    run, wins = p["run"], sum(p["run"])
    losses = len(run) - wins
    path = lambda c: r" \cdot ".join(_dec(c if paid else 1 - c) for paid in run)
    x, y = a**wins * (1 - a)**losses, b**wins * (1 - b)**losses
    sure = _sure(p)
    tried, other = sure * a + (1 - sure) * b, (1 - sure) * a + sure * b
    two = {
        "n": len(run), "words": ", ".join(W["paid"] if paid else W["nothing"] for paid in run),
        "path_a": path(a), "path_b": path(b), "x": _dec(x), "y": _dec(y),
        "good": _frac(sure), "good_value": _value(sure), "rest": _frac(1 - sure),
        "tried": _frac(tried), "tried_value": _value(tried), "other": _frac(other), "other_value": _value(other),
        "a_first": tried > other, "not_a": _dec(1 - a), "not_b": _dec(1 - b),
        "wins_a": _dec(a**wins), "wins_b": _dec(b**wins), "only_wins_value": _value(a**wins / (a**wins + b**wins), 2),
    }

    first, second, third = (F(v, 100) for v in p["prize"])
    knows, blind = first / 2 / (first / 2 + second), first / (first + second)
    three = {
        "first": _dec(first), "second": _dec(second), "third": _dec(third),
        "knows": _frac(knows), "knows_value": _value(knows), "blind": _frac(blind), "blind_value": _value(blind),
        "knows_dec": f"{float(knows):.3f}", "blind_dec": f"{float(blind):.3f}",
    }
    return {"one": one, "two": two, "three": three}
