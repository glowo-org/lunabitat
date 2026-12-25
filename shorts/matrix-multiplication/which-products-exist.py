"""Which products of three matrices of different shapes exist."""
KIND = "multi"
SECONDS = 25
SEED = "matrix-product/which-products-exist"
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"


def make(rng):
    m, n = [int(v) for v in rng.choice([2, 3, 4, 5, 6], 2, replace=False)]
    shape = {"A": [m, n], "B": [n, m], "C": [n, n]}
    names = [str(s) for s in rng.permutation(list("ABC"))]  # the letters shown for A, B, C
    named = dict(zip("ABC", names))
    show = lambda pair: "".join(named[s] for s in pair)  # noqa: E731
    right = [show(s) for s in (("AC", "BA") if rng.random() < 0.5 else ("CB", "AB"))]
    wrong = [show(s) for s in ("CA", "BC", "AA")]
    return {"shapes": {named[s]: v for s, v in shape.items()}, "right": right, "wrong": wrong}


def check(p):
    import numpy as np

    def exists(pair):
        try:
            return (np.ones(p["shapes"][pair[0]]) @ np.ones(p["shapes"][pair[1]])).size > 0
        except ValueError:
            return False

    assert all(exists(s) for s in p["right"]) and not any(exists(s) for s in p["wrong"])


SIZE = "$%s$: ${{ shapes['%s'][0] }} \\times {{ shapes['%s'][1] }}$"
ASK = {
    "en": "Shapes, as rows $\\times$ columns: " + ", ".join(SIZE % (s, s, s) for s in "ABC") + ". Which of these products exist? Tick all.",
    "vi": "Kích thước của các ma trận, hàng $\\times$ cột: " + ", ".join(SIZE % (s, s, s) for s in "ABC") + ". Những tích nào tồn tại? Chọn tất cả.",
}
RIGHT = ["${{ right[0] }}$", "${{ right[1] }}$"]
CLASH = {
    "en": "${{ wrong[%d] }}$: a row of ${{ wrong[%d][0] }}$ has {{ shapes[wrong[%d][0]][1] }} entries, but a column of ${{ wrong[%d][1] }}$ has {{ shapes[wrong[%d][1]][0] }}.",
    "vi": "${{ wrong[%d] }}$: một hàng của ${{ wrong[%d][0] }}$ có {{ shapes[wrong[%d][0]][1] }} phần tử, còn một cột của ${{ wrong[%d][1] }}$ có {{ shapes[wrong[%d][1]][0] }}.",
}
WRONG = [("${{ wrong[%d] }}$" % k, {lang: text % ((k,) * 5) for lang, text in CLASH.items()}) for k in range(3)]
WHY = {
    "en": "Each row of the left matrix meets each column of the right one, so the two need the same number of entries. The inner numbers must agree: $(m \\times n)(n \\times k)$.",
    "vi": "Mỗi hàng của ma trận bên trái gặp mỗi cột của ma trận bên phải, nên hai bên phải có cùng số phần tử. Hai số ở giữa phải bằng nhau: $(m \\times n)(n \\times k)$.",
}
HINTS = [
    {"en": "A row on the left meets a column on the right.", "vi": "Hàng bên trái gặp cột bên phải."},
    {"en": "Both sizes side by side: look at the middle.", "vi": "Viết hai kích thước cạnh nhau: nhìn vào giữa."},
]
