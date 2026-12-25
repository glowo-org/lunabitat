"""The bars whose angle comes out wrong with arctan in place of arctan2."""
KIND = "multi"
SECONDS = 30
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"


def make(rng):
    steep = [t for t in range(-80, 91, 10) if abs(t) > 45]
    level = [t for t in range(-40, 41, 10)]
    return {"steep": [int(t) for t in rng.choice(steep, 2, replace=False)], "level": [int(t) for t in rng.choice(level, 3, replace=False)]}


def check(p):
    import numpy as np

    def fails(deg):
        t = np.deg2rad(deg)
        along = np.linspace(-1, 1, 101)  # points of a thin bar at this angle
        x, y = along * np.cos(t), along * np.sin(t)
        a, b = 2 * (x * y).sum(), (x * x).sum() - (y * y).sum()
        assert np.isclose(np.rad2deg(0.5 * np.arctan2(a, b)), deg)
        return not np.isclose(np.rad2deg(0.5 * np.arctan(a / b)), deg)

    assert all(map(fails, p["steep"])) and not any(map(fails, p["level"]))


ASK = {
    "en": "A bar's angle from the $x$ axis, between $-90^\\circ$ and $90^\\circ$, is `0.5 * arctan2(a, b)`. Here $a = 2\\mu_{11}$, and $b = \\mu_{20} - \\mu_{02}$: spread along $x$ minus spread along $y$. You write `0.5 * arctan(a / b)`. Which angles come out wrong? Tick all.",
    "vi": "Góc của một thanh, từ $-90^\\circ$ đến $90^\\circ$ so với trục $x$, là `0.5 * arctan2(a, b)`. Ở đây $a = 2\\mu_{11}$, còn $b = \\mu_{20} - \\mu_{02}$: độ trải của thanh theo $x$ trừ độ trải theo $y$. Bạn lại viết `0.5 * arctan(a / b)`. Những góc nào sẽ bị tính sai? Chọn tất cả.",
}
RIGHT = ["${{ steep[0] }}^\\circ$", "${{ steep[1] }}^\\circ$"]
WRONG = [("${{ level[%d] }}^\\circ$" % k, {"en": "${{ level[%d] }}^\\circ$ is between $-45^\\circ$ and $45^\\circ$. There $b > 0$, and both formulas agree." % k,
                                         "vi": "${{ level[%d] }}^\\circ$ nằm giữa $-45^\\circ$ và $45^\\circ$. Ở đó $b > 0$, và hai công thức cho cùng kết quả." % k}) for k in range(3)]
WHY = {
    "en": "`arctan` stays between $-90^\\circ$ and $90^\\circ$, so half of it never passes $45^\\circ$ either way. Steeper bars need the sign of $b$, which $a / b$ loses.",
    "vi": "`arctan` chỉ cho góc từ $-90^\\circ$ đến $90^\\circ$, nên một nửa của nó không bao giờ vượt $45^\\circ$ về phía nào. Thanh dốc hơn cần đến dấu của $b$, mà $a / b$ làm mất dấu này.",
}
HINTS = [
    {"en": "Different pairs of signs, same quotient.", "vi": "Dấu của hai số khác nhau mà thương vẫn như nhau."},
    {"en": "When is $b$ negative, and what bar is that?", "vi": "$b$ âm khi nào, và đó là thanh trông ra sao?"},
]
