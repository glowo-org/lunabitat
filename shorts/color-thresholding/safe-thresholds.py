"""Thresholds that keep all of the dot and nothing of the dull patch."""
KIND = "multi"
SECONDS = 25
SEED = "color-segmentation/safe-thresholds"
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"


def make(rng):
    while True:
        patch, dot = int(rng.choice([25, 35, 45])), int(rng.choice([55, 65, 75]))  # in hundredths
        between = list(range(patch + 5, dot, 10))
        if len(between) >= 2:
            break
    right = sorted(int(t) for t in rng.choice(between, 2, replace=False))
    return {"patch": [(patch - 20) / 100, patch / 100], "dot": [dot / 100, 0.95], "right": [t / 100 for t in right],
            "low": (patch - 5) / 100, "high": [(dot + 5) / 100, (dot + 15) / 100]}


def check(p):
    import numpy as np

    dot, patch = np.linspace(*p["dot"], 50), np.linspace(*p["patch"], 50)
    fits = lambda t: bool((dot > t).all() and not (patch > t).any())  # noqa: E731
    assert [fits(t) for t in [*p["right"], p["low"], *p["high"]]] == [True, True, False, False, False]


ASK = {
    "en": r"Redness is $R - \max(G, B)$. The pixels of a red dot have redness {{ dot[0] | num }} to {{ dot[1] | num }}, those of a dull red patch {{ patch[0] | num }} to {{ patch[1] | num }}. For which $t$ does `redness > t` keep the whole dot and nothing of the patch? Tick all.",
    "vi": r"Độ đỏ là $R - \max(G, B)$. Các điểm ảnh của một chấm đỏ có độ đỏ từ {{ dot[0] | num }} đến {{ dot[1] | num }}, của một mảng đỏ xỉn từ {{ patch[0] | num }} đến {{ patch[1] | num }}. Với $t$ nào thì `redness > t` giữ trọn chấm đỏ và không giữ chút nào của mảng xỉn? Chọn tất cả.",
}
RIGHT = ["$t = {{ right[0] | num }}$", "$t = {{ right[1] | num }}$"]
WRONG = [
    ("$t = {{ low | num }}$", {"en": "$t = {{ low | num }}$: patch pixels with redness up to {{ patch[1] | num }} still pass.", "vi": "$t = {{ low | num }}$: các điểm của mảng xỉn có độ đỏ tới {{ patch[1] | num }} vẫn lọt qua."}),
    *[("$t = {{ high[%d] | num }}$" % k, {"en": "$t = {{ high[%d] | num }}$: the dot loses its pixels with redness from {{ dot[0] | num }} up to {{ high[%d] | num }}." % (k, k), "vi": "$t = {{ high[%d] | num }}$: chấm đỏ mất các điểm có độ đỏ từ {{ dot[0] | num }} đến {{ high[%d] | num }}." % (k, k)}) for k in range(2)],
]
WHY = {
    "en": "The threshold must lie above the reddest patch pixel, {{ patch[1] | num }}, and below the least red dot pixel, {{ dot[0] | num }}. Lower lets the patch in, higher eats into the dot.",
    "vi": "Ngưỡng phải nằm trên điểm đỏ nhất của mảng xỉn, {{ patch[1] | num }}, và dưới điểm kém đỏ nhất của chấm, {{ dot[0] | num }}. Thấp hơn thì mảng xỉn lọt vào, cao hơn thì chấm bị mất dần.",
}
HINTS = [
    {"en": "Dot and patch: where is the gap?", "vi": "Chấm đỏ và mảng xỉn: khoảng trống nằm ở đâu?"},
]
