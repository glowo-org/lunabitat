"""The page says which tables pass, and that the result names the first sentence that is not true. The wrong answers hold
the judge to tables that must not pass; these are at the edge of every rule, on the side that passes, and those that miss
one sentence. Also, no table passes where both programs have seen pages of the same mix."""
import importlib.util
import random
from pathlib import Path

from answers import AnswerError, Missed

PASS = {
    "20 and 200 pages": [[18, 20], [100, 200], [160, 200], [8, 20]],
    "all right, and none right": [[20, 20], [2, 180], [170, 180], [0, 20]],
    "one page more": [[15, 20], [98, 180], [108, 180], [6, 20]],
    "tests of different sizes": [[30, 40], [80, 160], [70, 100], [9, 20]],
    "typed as products": [[0.95 * 20, 20], [0.55 * 180, 180], [0.9 * 180, 180], [0.35 * 20, 20]],     # 0.55 * 180 is a little above 99
}
MISS = {
    "On printed pages": [[16, 20], [90, 180], [144, 180], [8, 20]],
    "On handwritten pages": [[18, 20], [80, 180], [144, 180], [9, 20]],
    "The overall share of B": [[18, 20], [100, 180], [103, 180], [8, 20]],
}


def errors() -> list[str]:
    spec = importlib.util.spec_from_file_location("ref_fool_the_report", Path(__file__).with_name("ref.py"))
    ref = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(ref)

    def why(T) -> AnswerError | None:
        try:
            ref.answer({}, {"T": T})
        except AnswerError as e:
            return e

    out = [f"a table at the edge does not pass: {name} ({e})" for name, T in PASS.items() if (e := why(T))]
    out += [f"not told what it misses: {start} ({e})" for start, T in MISS.items() if not (isinstance(e := why(T), Missed) and str(e).startswith(start))]
    rng = random.Random(900)
    for _ in range(20000):
        n1, n2, times = rng.randint(20, 100), rng.randint(20, 100), rng.randint(1, 2)
        seen = [n1, n2, times * n1, times * n2]
        if why(T := [[rng.randint(0, s), s] for s in seen]) is None:
            out.append(f"passes with the same mix for both: {T}")
            break
    return out
