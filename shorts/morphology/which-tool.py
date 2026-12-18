"""Opening or closing for a given flaw in a mask, shown as a picture."""
from draw import bitmap

KIND = "choice"
SECONDS = 20
COMPOSER = "Opus 5.5"
COUNT = 6
# two black pixels along the border, where a closing sees less; the mask as it should be ("#" white), and the flaw: white pixels too many, or black ones where white belongs
BLOCK = ["..................", "..................", "...########.......", "...########.......", "...########.......", "...########.......", "...########.......", "...########.......", "..................", ".................."]
PAIR = ["..................", "..................", "..#####....#####..", "..#####....#####..", "..#####....#####..", "..#####....#####..", "..#####....#####..", "..#####....#####..", "..................", ".................."]
LINE = ["..................", "..................", "..................", "..##############..", "..##############..", "..##############..", "..................", "..................", "..................", ".................."]
FLAWS = [
    ("small white specks in the background", "các đốm trắng nhỏ trên nền", "white", BLOCK, [(1, 14), (4, 15), (7, 13), (8, 16)]),
    ("small black holes in the object", "các lỗ đen nhỏ bên trong vật", "black", BLOCK, [(3, 5), (4, 8), (6, 6)]),
    ("thin white hairs on the object", "các sợi trắng mảnh mọc ra từ vật", "white", BLOCK, [(3, 11), (3, 12), (3, 13), (3, 14), (6, 11), (6, 12), (6, 13)]),
    ("a thin black crack through the object", "một vết nứt đen mảnh chạy qua vật", "black", BLOCK, [(i, 6) for i in range(2, 8)]),
    ("a thin white bridge between two objects", "một cầu trắng mảnh nối hai vật", "white", PAIR, [(4, j) for j in range(7, 11)]),
    ("thin black gaps that break a line", "các khe đen mảnh làm đứt một đường", "black", LINE, [(i, j) for i in range(3, 6) for j in (5, 11)]),
]


def window(m, how):
    n, w = len(m), len(m[0])
    return [[int(how(m[a][b] for a in range(max(0, i - 1), min(n, i + 2)) for b in range(max(0, j - 1), min(w, j + 2)))) for j in range(w)] for i in range(n)]


def make(rng):
    en, vi, colour, clean, flaw = FLAWS[int(rng.integers(len(FLAWS)))]
    good = [[int(c == "#") for c in row] for row in clean]
    bad = [list(row) for row in good]
    for i, j in flaw:
        bad[i][j] = int(colour == "white")
    return {"en": en, "vi": vi, "opening": colour == "white", "good": good, "bad": bad, "flaw": flaw}


def check(p):
    m, good = p["bad"], p["good"]
    out = {"opening": window(window(m, all), any), "closing": window(window(m, any), all), "erosion": window(m, all), "dilation": window(m, any)}
    assert [k for k, v in out.items() if v == good] == ["opening" if p["opening"] else "closing"]


def figures(p, lang):
    flaw = {tuple(x) for x in p["flaw"]}
    return {"bad": bitmap(p["bad"], cell=15), "mended": bitmap(p["good"], cell=15, **{"gone" if p["opening"] else "new": flaw})}


OPEN, CLOSE = {"en": "opening", "vi": "phép mở (opening)"}, {"en": "closing", "vi": "phép đóng (closing)"}
ASK = {
    "en": "![](figure:bad)\n\nThis mask has {{ en }}. Which one operation with a $3 \\times 3$ square removes the flaw and leaves everything else as it is?",
    "vi": "![](figure:bad)\n\nMask này có {{ vi }}. Phép nào, với hình vuông $3 \\times 3$, xoá được lỗi đó mà giữ nguyên mọi thứ khác?",
}
RIGHT = {lang: "{% if opening %}" + OPEN[lang] + "{% else %}" + CLOSE[lang] + "{% endif %}" for lang in OPEN}
WRONG = [
    ({lang: "{% if opening %}" + CLOSE[lang] + "{% else %}" + OPEN[lang] + "{% endif %}" for lang in OPEN},
     {"en": "{% if opening %}A closing only adds white. This flaw is white.{% else %}An opening only takes white away. This flaw is black.{% endif %}", "vi": "{% if opening %}Phép đóng chỉ thêm trắng. Lỗi này màu trắng.{% else %}Phép mở chỉ bớt trắng. Lỗi này màu đen.{% endif %}"}),
    ({"en": "erosion", "vi": "phép co (erosion)"}, {"en": "{% if opening %}It removes the flaw, but the objects shrink too.{% else %}It takes white away, and makes this flaw larger.{% endif %}", "vi": "{% if opening %}Nó xoá được lỗi, nhưng các vật cũng nhỏ đi.{% else %}Nó bớt trắng, nên làm lỗi này to thêm.{% endif %}"}),
    ({"en": "dilation", "vi": "phép giãn (dilation)"}, {"en": "{% if opening %}It adds white, and makes this flaw larger.{% else %}It removes the flaw, but the objects grow too.{% endif %}", "vi": "{% if opening %}Nó thêm trắng, nên làm lỗi này to thêm.{% else %}Nó xoá được lỗi, nhưng các vật cũng to ra.{% endif %}"}),
]
WHY = {
    "en": "![](figure:mended)\n\n{% if opening %}Opening is erosion, then dilation. The thin white parts (red) vanish in the first step. The second gives the rest its size back.{% else %}Closing is dilation, then erosion. The thin black parts (green) fill up in the first step. The second gives the objects their size back.{% endif %}",
    "vi": "![](figure:mended)\n\n{% if opening %}Phép mở là co rồi giãn. Phần trắng mảnh (tô đỏ) biến mất ở bước đầu. Bước sau trả lại kích thước cho phần còn lại.{% else %}Phép đóng là giãn rồi co. Phần đen mảnh (tô xanh) được lấp ở bước đầu. Bước sau trả lại kích thước cho các vật.{% endif %}",
}
