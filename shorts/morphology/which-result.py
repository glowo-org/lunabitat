"""The result of an erosion, dilation, opening or closing, as pictures."""
from draw import bitmap

KIND = "choice"
SECONDS = 30
COMPOSER = "Opus 5.5"

COUNT = 8
H, W = 8, 13
NAMES = {"erosion": "phép co (erosion)", "dilation": "phép giãn (dilation)", "opening": "phép mở (opening)", "closing": "phép đóng (closing)"}


def window(m, how):
    """3x3 windows, positions outside the image ignored."""
    n, w = len(m), len(m[0])
    return [[int(how(m[a][b] for a in range(max(0, i - 1), min(n, i + 2)) for b in range(max(0, j - 1), min(w, j + 2)))) for j in range(w)] for i in range(n)]


def results(m):
    e, d = window(m, all), window(m, any)
    return {"erosion": e, "dilation": d, "opening": window(e, any), "closing": window(d, all)}


def make(rng):
    while True:
        # two empty pixels along every border, so that no window is cut where it matters
        m = [[0] * W for _ in range(H)]
        high, wide, left = int(rng.integers(3, 5)), int(rng.integers(4, 6)), 2
        top = int(rng.integers(2, H - 1 - high))
        name = str(rng.choice(list(NAMES)))
        for i in range(top, top + high):
            for j in range(left, left + wide):
                m[i][j] = 1
        # a speck off the border and three pixels or more from the block, so a closing does not join them
        m[int(rng.integers(2, H - 2))][W - 3] = 1
        if name == "closing":  # a hole, or there would be nothing to close
            m[top + 1][left + int(rng.integers(1, wide - 1))] = 0
        out = results(m)
        pictures = [out[name], *(g for k, g in out.items() if k != name)]
        if len({str(g) for g in pictures}) == 4 and any(map(any, out["erosion"])):
            return {"mask": m, "name": name, "pictures": pictures, "others": [k for k in out if k != name]}


def check(p):
    import numpy as np

    m = np.array(p["mask"], bool)
    grow = lambda a: np.lib.stride_tricks.sliding_window_view(np.pad(a, 1), (3, 3)).any((2, 3))  # noqa: E731
    shrink = lambda a: ~grow(~a)  # noqa: E731  (outside counts as no objection)
    want = {"erosion": shrink(m), "dilation": grow(m), "opening": grow(shrink(m)), "closing": shrink(grow(m))}[p["name"]]
    assert [bool((np.array(g, bool) == want).all()) for g in p["pictures"]] == [True, False, False, False]


def figures(p, lang):
    return {"mask": bitmap(p["mask"], cell=18), **{f"r{k}": bitmap(m, cell=14) for k, m in enumerate(p["pictures"])}}


ASK = {
    "en": "![](figure:mask)\n\nWhich picture is the **{{ name }}** of this mask with a $3 \\times 3$ square?",
    "vi": "![](figure:mask)\n\nHình nào là kết quả của **{{ names_vi[name] }}** trên mask này, với hình vuông $3 \\times 3$?",
}
ASK["vi"] = ASK["vi"].replace("{{ names_vi[name] }}", "".join("{%% if name == '%s' %%}%s{%% endif %%}" % kv for kv in NAMES.items()))
RIGHT = "![](figure:r0)"
WRONG = [("![](figure:r%d)" % k, {"en": "That is the {{ others[%d] }}." % (k - 1), "vi": "Đó là " + "".join("{%% if others[%d] == '%s' %%}%s{%% endif %%}" % (k - 1, a, b) for a, b in NAMES.items()) + "."}) for k in (1, 2, 3)]
WHY = {
    "en": "{% if name == 'erosion' %}A pixel stays white only if the whole square around it is white, so everything loses its outer layer.{% elif name == 'dilation' %}A pixel turns white if anything in the square around it is white, so everything gains a layer.{% elif name == 'opening' %}Erosion kills the speck, then dilation gives the block its size back.{% else %}Dilation fills the hole, then erosion takes the extra layer off again. The speck stays.{% endif %}",
    "vi": "{% if name == 'erosion' %}Một điểm ảnh chỉ còn trắng khi cả hình vuông quanh nó đều trắng, nên mọi thứ mất lớp ngoài cùng.{% elif name == 'dilation' %}Một điểm ảnh thành trắng khi hình vuông quanh nó có chỗ nào trắng, nên mọi thứ dày thêm một lớp.{% elif name == 'opening' %}Phép co xoá cái đốm, rồi phép giãn trả lại kích thước cho khối.{% else %}Phép giãn lấp cái lỗ, rồi phép co bỏ lớp thừa đi. Cái đốm vẫn còn.{% endif %}",
}
HINTS = [
    {"en": "Erosion takes a layer off, dilation puts one on. Opening and closing do both, in one order or the other.", "vi": "Phép co bớt đi một lớp, phép giãn thêm một lớp. Phép mở và phép đóng làm cả hai, theo hai thứ tự ngược nhau."},
    {"en": "{% if name == 'erosion' %}Everything gets smaller here, and the single pixel has no layer to spare.{% elif name == 'dilation' %}Everything gets larger here, the single pixel too.{% elif name == 'opening' %}Off first, then on: the single pixel does not survive the first step.{% else %}On first, then off: the single pixel comes back, and the hole?{% endif %}", "vi": "{% if name == 'erosion' %}Ở đây mọi thứ nhỏ lại, và điểm đơn lẻ không có lớp nào để mất.{% elif name == 'dilation' %}Ở đây mọi thứ to ra, kể cả điểm đơn lẻ.{% elif name == 'opening' %}Bớt trước, thêm sau: điểm đơn lẻ không qua nổi bước đầu.{% else %}Thêm trước, bớt sau: điểm đơn lẻ trở lại như cũ, còn cái lỗ?{% endif %}"},
]
