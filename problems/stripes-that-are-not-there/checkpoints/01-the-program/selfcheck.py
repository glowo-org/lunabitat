"""What the pages state and no test sees: their numbers, the figures, the repair of the page after, and room at both marks.

A number of a repair is that of its worst picture, as the score is.
"""
import importlib.util
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
ROOM = 1.1  # a sound repair stays this far below both marks, a mistake this far above one of them
AT_THE_MARK = ("wa_a_little_of_the_old", "wa_a_little_too_light")


def _load(path):
    spec = importlib.util.spec_from_file_location(f"stripes_{path.stem}", path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _smoothed(weights, start):
    """A repair: these weights along both directions, the first at `start` from the pixel that is kept."""
    def solve(gray):
        out = 0
        for i, a in enumerate(weights, start):
            for j, b in enumerate(weights, start):
                out = out + a * b * np.roll(gray, (-i, -j), (0, 1))[::4, ::4]
        return out / sum(weights) ** 2 / 255
    return solve


def _bell(width):
    return np.exp(-np.arange(-8, 9) ** 2 / (2 * width**2))


SOUND = {"a mean of 4 x 4 around the pixel": _smoothed([1] * 4, -2), "a mean of 5 x 5": _smoothed([1] * 5, -2), "a mean of 7 x 7": _smoothed([1] * 7, -3),
         "1 4 6 4 1": _smoothed([1, 4, 6, 4, 1], -2), "a Gaussian of width 1": _smoothed(_bell(1), -8), "of width 1.5": _smoothed(_bell(1.5), -8),
         "of width 2": _smoothed(_bell(2), -8)}


def _changes(row):
    """How often a row of gray levels goes from dark to light or back."""
    light = row > (row.min() + row.max()) / 2
    return int((light[1:] != light[:-1]).sum())


def errors():
    out = []
    say = lambda ok, what: ok or out.append(what)  # noqa: E731
    brief, after = ((HERE / f"{name}.md").read_text(encoding="utf8") for name in ("checkpoint", "after"))
    gen, check, base, ref = (_load(HERE / f"{name}.py") for name in ("gen", "check", "base", "ref"))
    figures, tests = _load(HERE.parents[1] / "figures.py"), gen.tests()

    def measured(solve):
        return np.array([check.errors(solve(t["photo"]), t) for t in tests])

    # the judge's pictures are what the brief says
    say(len(tests) == 6, "the brief says six pictures")
    say(all(256 <= n <= 700 for t in tests for n in t["photo"].shape[:2]), "a photo breaks the bounds of the brief")
    pairs = [np.hypot(up, across) / 4 - gen.SHIFT[1] for up, across, _ in (*gen.SLANTED, *gen.SLANTED_THIN, gen.LEVEL, gen.UPRIGHT)]
    say(min(pairs) > 1 / 4, "a dark and a light stripe together are not narrower than a small pixel")
    for k, t in enumerate(tests):
        small = ref.solve(t["photo"]) * 255
        for gray in np.unique(t["_truth"][t["_cloth"]]):
            here = t["_cloth"] & (t["_truth"] == gray)
            say(abs(small[here].mean() - gray) < 4, f"picture {k}: a striped cloth is {small[here].mean():.1f} as a whole, not {gray:.1f}")

    # the numbers of the pages
    given, repaired, late = measured(base.solve), measured(ref.solve), measured(_load(HERE / "wrong" / "wa_blur_after.py").solve)
    say(np.round(given[:, 0].max()) == 80 and "has about 80." in brief and "from about 80 gray" in after, f"as given: {given[:, 0].max():.1f}")
    say(np.allclose(given[:, 1], 0), "as given, everything else has an error")
    say(np.round(repaired[:, 0].max()) == 3 and "to about 3." in after, f"repaired: {repaired[:, 0].max():.1f}")
    say(np.round(late[:, 0].max()) == 60 and "about 60 of the 80" in after, f"smoothed afterwards: {late[:, 0].max():.1f}")
    say(f"At most **{check.STRIPES}** passes" in brief and f"At most **{check.REST}** passes" in brief, "the marks of the brief are not those of check.py")

    # room on both sides
    marks = np.array([check.STRIPES, check.REST])
    for name, repair in SOUND.items():
        def solve(photo, repair=repair):
            h, w, _ = photo.shape
            side = min(h, w) // 4 * 4
            top, left = (h - side) // 2, (w - side) // 2
            return repair(photo[top : top + side, left : left + side] @ gen.LUMA)
        worst = measured(solve).max(axis=0)
        say((worst * ROOM <= marks).all(), f"{name} has {worst.round(2)}, too near the marks")
    for file in sorted((HERE / "wrong").glob("wa_*.py")):
        got = _load(file).solve(tests[0]["photo"])
        if file.stem in AT_THE_MARK or got.shape != tests[0]["_truth"].shape or not np.isfinite(got).all():
            continue
        worst = measured(_load(file).solve).max(axis=0)
        say((worst >= marks * ROOM).any(), f"{file.name} has {worst.round(2)}, too near the marks")

    # the figures: the cloth of the brief first, which the reference must pass like the judge's own
    gray, striped = figures.cloths()
    whole = striped.reshape(striped.shape[0] // 4, 4, -1, 4).all(axis=(1, 3))
    inside = whole & np.logical_and.reduce([np.roll(whole, s, a) for s in (-1, 1) for a in (0, 1)])  # not the outermost ones
    broad, left = (np.abs(f(gray) - (figures.DARK + figures.LIGHT) / 2)[inside].mean() for f in (figures.small_given, figures.small_repaired))
    say(left * ROOM <= check.STRIPES and broad > 60, f"the cloth of the brief: {broad:.1f} as given, {left:.1f} repaired")
    photo = figures.shirt_photo()
    say(np.allclose(255 * base.solve(photo), figures.small_given(figures.shirt_gray())), "the shirt is not what the program makes")
    say(np.allclose(255 * ref.solve(photo), figures.small_repaired(figures.shirt_gray())), "the shirt is not what the repaired program makes")
    across = figures.shirt_gray()[100, 40:120]
    say(_changes(across) >= 36 and 2 <= _changes(across[::4]) <= 6, f"thin and broad stripes: {_changes(across)} and {_changes(across[::4])} changes")
    row = figures.one_row()
    say(_changes(row[::4]) == 1 and 3.5 < figures.ROW / figures.PAIRS < 4, "the kept pixels are not one dark stripe and one light one")
    say((row.reshape(-1, 4) == figures.DARK).sum(axis=1).tolist() == [2] * 8, "not two dark pixels in every four")
    line = next(r for r in (HERE / "ref.py").read_text(encoding="utf8").splitlines() if ".mean(" in r)
    say(line in after, "the repair of the page after is not the reference's")
    return out
