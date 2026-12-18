"""The result of an erosion, dilation, opening or closing, as pictures."""
from draw import matrix

KIND = "choice"
SECONDS = 30
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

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
    show = lambda m, size: matrix([[""] * W for _ in range(H)], cell=size, brackets=False, shade=1.0, fills={(i, j): "ink" if m[i][j] else "light" for i in range(H) for j in range(W)})  # noqa: E731
    return {"mask": show(p["mask"], 18), **{f"r{k}": show(m, 14) for k, m in enumerate(p["pictures"])}}


ASK = {
    "en": "![The mask; dark pixels are on.](figure:mask)\n\nWhich picture is its {{ name }} with a $3 \\times 3$ square?",
    "vi": "![Mask; các điểm ảnh đậm đang bật.](figure:mask)\n\nHình nào là kết quả của {{ names_vi[name] }} với hình vuông $3 \\times 3$?",
}
ASK["vi"] = ASK["vi"].replace("{{ names_vi[name] }}", "".join("{%% if name == '%s' %%}%s{%% endif %%}" % kv for kv in NAMES.items()))
RIGHT = "![](figure:r0)"
WRONG = [("![](figure:r%d)" % k, {"en": "That is the {{ others[%d] }}." % (k - 1), "vi": "Đó là " + "".join("{%% if others[%d] == '%s' %%}%s{%% endif %%}" % (k - 1, a, b) for a, b in NAMES.items()) + "."}) for k in (1, 2, 3)]
WHY = {
    "en": "{% if name == 'erosion' %}A pixel stays only if its whole window is on, so everything loses its outer layer.{% elif name == 'dilation' %}A pixel comes on if any pixel of its window is, so everything gains a layer.{% elif name == 'opening' %}Erosion kills the speck, then dilation gives the block its size back.{% else %}Dilation fills the hole, then erosion takes the extra layer off again. The speck stays.{% endif %}",
    "vi": "{% if name == 'erosion' %}Một điểm chỉ ở lại khi cả cửa sổ của nó đều bật, nên mọi thứ mất lớp ngoài cùng.{% elif name == 'dilation' %}Một điểm bật lên khi có điểm nào trong cửa sổ bật, nên mọi thứ dày thêm một lớp.{% elif name == 'opening' %}Phép co xoá cái đốm, rồi phép giãn trả lại kích thước cho khối.{% else %}Phép giãn lấp cái lỗ, rồi phép co bỏ lớp thừa đi. Cái đốm vẫn còn.{% endif %}",
}
