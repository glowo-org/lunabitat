"""Merge two labels' tight bounding boxes."""
KIND = "choice"
SECONDS = 20
SEED = "region-stats/one-extra-pixel"
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    x, y = rng.integers(0, 5, size=2).tolist()
    a, b = [x, y + 1, x + 2, y + 3], [x + 1, y, x + 3, y + 2]
    if rng.integers(2):
        a, b = b, a
    box = [min(a[0], b[0]), min(a[1], b[1]), max(a[2], b[2]), max(a[3], b[3])]
    return {"a": a, "b": b, "box": box, "overlap": [x + 1, y + 1, x + 2, y + 2],
            "wrong_low": [*a[:2], *box[2:]], "wrong_high": [*box[:2], *b[2:]]}


def check(p):
    from itertools import product

    def pixels(box):
        x0, y0, x1, y1 = box
        return set(product(range(x0, x1 + 1), range(y0, y1 + 1)))

    both = pixels(p["a"]) | pixels(p["b"])
    options = [p["box"], p["overlap"], p["wrong_low"], p["wrong_high"]]
    assert [box for box in options if pixels(box) >= both] == [p["box"]]
    assert pixels(p["overlap"]) == pixels(p["a"]) & pixels(p["b"])


ASK = {
    "en": "Two regions have tight boxes $[{{ a | join(', ') }}]$ and $[{{ b | join(', ') }}]$. Merge the regions. What is the new tight box? Use $[x_0,y_0,x_1,y_1]$ with both ends included.",
    "vi": "Hai vùng có hộp bao sát lần lượt là $[{{ a | join(', ') }}]$ và $[{{ b | join(', ') }}]$. Gộp hai vùng lại thì hộp bao sát mới là gì? Dùng $[x_0,y_0,x_1,y_1]$, tính cả hai đầu.",
}
RIGHT = "$[{{ box | join(', ') }}]$"
WRONG = [
    ("$[{{ overlap | join(', ') }}]$", {"en": "This gives only the overlap of the two boxes.", "vi": "Đây chỉ là phần giao của hai hộp."}),
    ("$[{{ wrong_low | join(', ') }}]$", {"en": "Keeping the first top-left corner clips part of the second region.", "vi": "Giữ góc trên bên trái của hộp thứ nhất sẽ cắt mất một phần vùng thứ hai."}),
    ("$[{{ wrong_high | join(', ') }}]$", {"en": "Keeping the second bottom-right corner clips part of the first region.", "vi": "Giữ góc dưới bên phải của hộp thứ hai sẽ cắt mất một phần vùng thứ nhất."}),
]
WHY = {
    "en": "Take the smaller left and top bounds and the larger right and bottom bounds. That gives $[{{ box | join(', ') }}]$.",
    "vi": "Lấy biên trái và biên trên nhỏ hơn, rồi lấy biên phải và biên dưới lớn hơn. Ta được $[{{ box | join(', ') }}]$.",
}


HINTS = [
    {"en": "The outer edges of the two boxes.", "vi": "Các biên ngoài cùng của hai hộp."},
]
