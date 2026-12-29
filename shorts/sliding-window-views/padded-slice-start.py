"""Find the offset that forgot to account for the padding at the start."""
KIND = "line"
SECONDS = 25
SEED = "shifted-slices/padded-slice-start"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    dy, dx = rng.integers(-1, 2, 2).tolist()
    bad = int(rng.integers(2))
    correct = ["row = 1 + dy", "col = 1 + dx"]
    lines = correct.copy()
    lines[bad] = ["row = dy", "col = dx"][bad]
    lines.append("part = pad[row:row+h, col:col+w]")
    return {"dy": dy, "dx": dx, "lines": lines, "bad": bad, "fixed": correct[bad],
            "row": 1 + dy, "col": 1 + dx}


def check(p):
    import numpy as np

    h, w = 4, 5
    image = np.arange(1, h * w + 1).reshape(h, w)
    pad = np.pad(image, 1)

    def run(lines):
        scope = {**p, "pad": pad, "h": h, "w": w}
        exec("\n".join(lines), scope)
        return scope["part"]

    expected = np.zeros_like(image)
    for y, x in np.ndindex(image.shape):
        yy, xx = y + p["dy"], x + p["dx"]
        if 0 <= yy < h and 0 <= xx < w:
            expected[y, x] = image[yy, xx]
    assert not np.array_equal(run(p["lines"]), expected)
    fixed = p["lines"].copy()
    fixed[p["bad"]] = p["fixed"]
    assert np.array_equal(run(fixed), expected)


ASK = {
    "en": "To filter an `h` × `w` image, code takes one shifted slice per kernel weight: `part[y, x]` is `image[y+dy, x+dx]`, here with `(dy, dx)=({{ dy }}, {{ dx }})`. `pad` is the image with a border of zeros, 1 pixel wide. Which line is wrong?",
    "vi": "Để lọc một ảnh `h` × `w`, đoạn mã lấy một lát cắt lệch cho mỗi trọng số của kernel: `part[y, x]` là `image[y+dy, x+dx]`, ở đây `(dy, dx)=({{ dy }}, {{ dx }})`. `pad` là ảnh đó, thêm một viền số 0 rộng 1 điểm ảnh. Dòng nào sai?",
}
LINES = ["`{{ lines[0] }}`", "`{{ lines[1] }}`", "`{{ lines[2] }}`"]
BAD = "bad"
WHY = {
    "en": "Use `{{ fixed }}`. The original `image[0, 0]` is at `pad[1, 1]`, so the offsets start the slice at `pad[{{ row }}, {{ col }}]`.",
    "vi": "Dùng `{{ fixed }}`. Điểm ảnh gốc `image[0, 0]` nằm ở `pad[1, 1]`, nên sau khi cộng độ lệch, lát cắt bắt đầu ở `pad[{{ row }}, {{ col }}]`.",
}
HINTS = [
    {"en": "Where does `image[0, 0]` sit inside `pad`?", "vi": "`image[0, 0]` nằm ở đâu trong `pad`?"},
]
