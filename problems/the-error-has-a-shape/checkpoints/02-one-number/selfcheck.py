"""What the pages of this step say about the six days, and that the number can be read off the data within the 2% that the form takes."""
import importlib.util
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent


def errors():
    out = []
    say = lambda ok, what: bool(ok) or out.append(what)  # noqa: E731
    brief, after = ((HERE / f"{name}.md").read_text(encoding="utf8") for name in ("checkpoint", "after"))
    spec = importlib.util.spec_from_file_location("the_error_has_a_shape_data", HERE.parent / "01-new-boxes" / "gen.py")
    gen = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gen)
    test = gen.tests()[0]
    boxes, y, new, true = (test[k] for k in ("boxes", "distance", "new_boxes", "_true"))
    x, h, day = 1 / boxes[:, 0], new[:, 0], boxes[:, 3]
    line = lambda keep, labels=y: float((x[keep] @ labels[keep]) / (x[keep] @ x[keep]))  # noqa: E731
    off = lambda prediction: float(np.abs(prediction - true).mean())  # noqa: E731
    odd, factor = day == 4, 1 / 0.3048
    first, right, other = line(day > 0), line(~odd), line(odd)
    error = y - right * x

    say(f"$c = {right:.0f}$" in brief and f"$c = {right:.0f}$;" in after and f"$c = {other:.0f}$." in after, f"c is {right:.0f}, on day 4 {other:.0f}")
    say(np.abs(error[~odd]).max() < 5 < 6 < error[odd].min(), "the labels around 0 are not all the good ones")
    say(np.abs(y[odd] / factor - right * x[odd]).mean() < 1.2 * np.abs(error[~odd]).mean(), "divided, the odd labels fit less well than the others")
    say(f"{other / right:.2f}" == "3.28" and f"{factor:.3f}" == "3.281", f"the ratio is {other / right:.3f}")
    read_off = {"the two fits": other / right, "medians of label times height": np.median((y / x)[odd]) / np.median((y / x)[~odd]),
                "means of label times height": (y / x)[odd].mean() / (y / x)[~odd].mean(), "median of label over model": np.median(y[odd] / (right * x[odd]))}
    for way, v in read_off.items():
        say(abs(v / factor - 1) < 0.015, f"{way}: {v:.3f}, too far from {factor:.3f}")

    left_out, repaired = off(right / h), off(line(day > 0, np.where(odd, y / factor, y)) / h)
    say(f"{left_out:.2f}" == f"{repaired:.2f}" == "0.50" and "both give predictions that are 0.50 m off" in after, f"{left_out:.3f} left out, {repaired:.3f} repaired")
    per_day = {q: line(day == q) for q in range(1, 7)}
    on_labels = np.abs(y - np.array([per_day[q] for q in day]) * x).mean()
    wrong = np.array([per_day[q] for q in new[:, 3]]) / h
    say(f"falls from {np.abs(y - first * x).mean():.1f} m to {on_labels:.1f} m" in after, f"on the labels {np.abs(y - first * x).mean():.2f} m, then {on_labels:.2f} m")
    say(f"the error is {off(wrong):.1f} m, as at the start" in after and f"{off(first / h):.1f}" == f"{off(wrong):.1f}", f"a c for every day: {off(wrong):.2f} m off")
    say((wrong / true)[new[:, 3] == 4].mean() > 3.1, "day 4 does not come out at three times the distance")
    # what is left after the repair is mostly the height of the people
    say(0.8 * left_out < true.mean() * gen.SPREAD / gen.TALL * (2 / np.pi) ** 0.5 < left_out, "the last half metre is not mostly the height of the people")
    # height, width and foot do not part the two kinds of labels: both stand in every sixth of each column
    for k, name in enumerate(("height", "width", "foot")):
        shares = [odd[part].mean() for part in np.array_split(np.argsort(boxes[:, k]), 6)]
        say(0.05 < min(shares) and max(shares) < 0.3, f"the {name} of the box tells the odd labels apart: {np.round(shares, 2)}")
    return out
