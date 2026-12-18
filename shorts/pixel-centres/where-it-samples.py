"""Where the output centres fall on the input row, as pictures."""
from draw import canvas

KIND = "choice"
SECONDS = 20
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

COUNT = 6
SIZES = [(4, 2), (6, 2), (6, 3), (8, 2), (8, 4), (9, 3), (10, 5)]


def make(rng):
    a, b = SIZES[int(rng.integers(len(SIZES)))]
    s = a // b
    centres = [(i + 0.5) * s - 0.5 for i in range(b)]
    return {"n_in": a, "n_out": b, "s": s,
            "rows": [centres, [i * s for i in range(b)], [i * (a - 1) / (b - 1) for i in range(b)], [i * s + s - 1 for i in range(b)]]}


def check(p):
    # the right one is the only one that is the same read from either end and keeps equal shares
    a, b = p["n_in"], p["n_out"]
    good = [all(abs((x + 0.5) - a * (2 * i + 1) / (2 * b)) < 1e-9 for i, x in enumerate(r)) for r in p["rows"]]
    assert good == [True, False, False, False]


def figures(p, lang):
    size = 26

    def strip(points):
        f = canvas(p["n_in"] * size + 16, size + 16)
        f.matrix([[""] * p["n_in"]], at=(8, 8), cell=size, brackets=False, fills={(0, j): "light" for j in range(p["n_in"])}, shade=0.45)
        for x in points:
            f.point((8 + (x + 0.5) * size, 8 + size / 2), color="orange", r=5)
        return f

    return {f"r{k}": strip(r) for k, r in enumerate(p["rows"])}


ASK = {
    "en": "A row of {{ n_in }} pixels is shrunk to {{ n_out }}, with half-pixel centres. Where do the {{ n_out }} output centres fall on the input?",
    "vi": "Một hàng {{ n_in }} điểm ảnh được thu nhỏ thành {{ n_out }}, với tâm lệch nửa điểm ảnh. {{ n_out }} tâm của ảnh ra rơi vào đâu trên ảnh vào?",
}
RIGHT = "![](figure:r0)"
WRONG = [
    ("![](figure:r1)", {"en": "That is $i \\cdot {{ s }}$: it lines up the left corners and leaves the right end uncovered.", "vi": "Đó là $i \\cdot {{ s }}$: nó căn theo góc trái và bỏ trống đầu bên phải."}),
    ("![](figure:r2)", {"en": "That is align corners: the first and last dots sit on the first and last input centres.", "vi": "Đó là align corners: hai chấm ngoài cùng trùng với tâm đầu và tâm cuối của ảnh vào."}),
    ("![](figure:r3)", {"en": "That leans to the right end, and leaves the left uncovered.", "vi": "Cách đó lệch về đầu bên phải và bỏ trống bên trái."}),
]
WHY = {
    "en": "Each output pixel stands for {{ s }} input pixels, and its centre is the middle of them.",
    "vi": "Mỗi điểm ảnh ra thay cho {{ s }} điểm ảnh vào, và tâm của nó nằm ở giữa nhóm đó.",
}
HINTS = [
    {"en": "Each output pixel stands for {{ s }} input pixels.", "vi": "Mỗi điểm ảnh ra thay cho {{ s }} điểm ảnh vào."},
    {"en": "Its centre is the middle of that group. So the dots look the same from both ends.", "vi": "Tâm của nó là chính giữa nhóm đó. Nên nhìn từ hai đầu, các chấm đều như nhau."},
]
