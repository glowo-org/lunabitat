"""The area of two dilated pixels that may overlap."""
from draw import bitmap

KIND = "number"
SECONDS = 30
COMPOSER = "Opus 5.5"


def make(rng):
    r = int(rng.choice([1, 2]))
    k = 2 * r + 1
    d = int(rng.integers(1, k + 2))
    shared = max(0, k - d) * k
    return {"k": k, "r": r, "d": d, "shared": shared, "answer": 2 * k * k - shared, "double": 2 * k * k if shared else k * k, "width": k + d if shared else 0}


def picture(p):
    rows, cols = p["k"] + 2, p["k"] + p["d"] + 2
    row, left = p["r"] + 1, p["r"] + 1
    return [[int(i == row and j in (left, left + p["d"])) for j in range(cols)] for i in range(rows)]


def check(p):
    import numpy as np

    m = np.pad(np.array(picture(p), bool), p["r"])
    assert np.lib.stride_tricks.sliding_window_view(m, (p["k"], p["k"])).any(axis=(2, 3)).sum() == p["answer"]


def figures(p, lang):
    m, r = picture(p), p["r"]
    dots = [(i, j) for i, row in enumerate(m) for j, v in enumerate(row) if v]
    new = {(i, j) for i in range(len(m)) for j in range(len(m[0])) if any(abs(i - a) <= r and abs(j - b) <= r for a, b in dots)} - set(dots)
    (a, b), _ = dots
    return {"before": bitmap(m, cell=22), "after": bitmap(m, cell=22, new=new, outline=((a - r, b - r), (a + r, b + r)))}


ASK = {
    "en": "![](figure:before)\n\nTwo single white pixels. You apply a **dilation** with a ${{ k }} \\times {{ k }}$ square. How many pixels are white afterwards?",
    "vi": "![](figure:before)\n\nCó hai điểm ảnh trắng đơn lẻ. Bạn dùng **phép giãn (dilation)** với hình vuông ${{ k }} \\times {{ k }}$. Sau đó có bao nhiêu điểm ảnh trắng?",
}
ANSWER = "answer"
SLIPS = [("double", {"en": "{% if shared %}The two squares overlap: count the shared part once.{% else %}That is one square. There are two, and they do not overlap.{% endif %}", "vi": "{% if shared %}Hai hình vuông chồng lên nhau: phần chung chỉ đếm một lần.{% else %}Đó là một hình vuông. Có hai hình, và chúng không chồng lên nhau.{% endif %}"})]
WHY = {
    "en": "![](figure:after)\n\nEach pixel grows into a ${{ k }} \\times {{ k }}$ square. {% if shared %}Together they are {{ width }} wide and {{ k }} high: {{ answer }}.{% else %}They do not overlap: $2 \\cdot {{ k * k }} = {{ answer }}$.{% endif %}",
    "vi": "![](figure:after)\n\nMỗi điểm ảnh nở thành một hình vuông ${{ k }} \\times {{ k }}$. {% if shared %}Gộp lại chúng rộng {{ width }} và cao {{ k }}: {{ answer }}.{% else %}Chúng không chồng lên nhau: $2 \\cdot {{ k * k }} = {{ answer }}$.{% endif %}",
}
