"""Spot a missing clip at one edge of a box-filter window."""
KIND = "line"
SECONDS = 25
COMPOSER = "GPT-6.2 Sol"


BOUNDS = [
    ("top", "max(0, y - {r})", "y - {r}"),
    ("bottom", "min(H, y + {r} + 1)", "y + {r} + 1"),
    ("left", "max(0, x - {r})", "x - {r}"),
    ("right", "min(W, x + {r} + 1)", "x + {r} + 1"),
]


def make(rng):
    omit = int(rng.integers(len(BOUNDS)))
    radius = int(rng.integers(1, 4))
    lines = [f"{name} = {raw if i == omit else clipped}".format(r=radius)
             for i, (name, clipped, raw) in enumerate(BOUNDS)]
    bad = next(i for i, (line, (name, clipped, _)) in enumerate(zip(lines, BOUNDS))
               if line != f"{name} = {clipped}".format(r=radius))
    name, clipped, _ = BOUNDS[bad]
    return {"lines": lines, "bad": bad, "r": radius, "fixed": f"{name} = {clipped}".format(r=radius)}


def check(p):
    H, W, r = 4, 5, p["r"]

    def fits(lines):
        for y in range(H):
            for x in range(W):
                scope = dict(H=H, W=W, r=r, y=y, x=x)
                exec("\n".join(lines), scope)
                rows = [j for j in range(H) if abs(j - y) <= r]
                cols = [i for i in range(W) if abs(i - x) <= r]
                if [scope["top"], scope["bottom"], scope["left"], scope["right"]] != [
                    rows[0], rows[-1] + 1, cols[0], cols[-1] + 1
                ]:
                    return False
        return True

    assert not fits(p["lines"])
    repairs = [i for i, (name, clipped, _) in enumerate(BOUNDS)
               if fits(p["lines"][:i] + [f"{name} = {clipped}".format(r=r)] + p["lines"][i + 1:])]
    assert repairs == [p["bad"]]


ASK = {
    "en": "These bounds are for `image[top:bottom, left:right]`, the part of a radius-{{ r }} box-filter window inside an `H` by `W` image. Which line can leave a bound outside the image?",
    "vi": "Các dòng tính biên lát cắt `image[top:bottom, left:right]` cho phần cửa sổ bán kính {{ r }} nằm trong ảnh `H` × `W`. Dòng nào có thể cho giá trị vượt biên ảnh?",
}
LINES = [
    "`{{ lines[0] }}`",
    "`{{ lines[1] }}`",
    "`{{ lines[2] }}`",
    "`{{ lines[3] }}`",
]
BAD = "bad"
WHY = {
    "en": "Use `{{ fixed }}`. Clip the slice bounds to the image before taking the mean of the remaining pixels.",
    "vi": "Dùng `{{ fixed }}`. Giới hạn lát cắt trong ảnh rồi lấy trung bình các điểm ảnh còn lại.",
}
HINTS = [
    {"en": "Put the window on the top-left pixel, `y = 0` and `x = 0`, then on the bottom-right one. Does every bound stay between 0 and the image size?", "vi": "Đặt cửa sổ tại điểm ảnh góc trên bên trái, `y = 0` và `x = 0`, rồi tại góc dưới bên phải. Mọi biên có còn nằm từ 0 đến kích thước ảnh không?"},
    {"en": "A bound that can fall below 0 needs a `max`. A bound that can go past `H` or `W` needs a `min`. Check each line for the one it needs.", "vi": "Biên có thể nhỏ hơn 0 thì cần `max`. Biên có thể vượt `H` hoặc `W` thì cần `min`. Xem từng dòng đã có thứ nó cần chưa."},
]
