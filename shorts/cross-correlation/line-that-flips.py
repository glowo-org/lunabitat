"""The line that breaks a cross-correlation written with shifted slices."""
KIND = "line"
SECONDS = 30
ALSO = ["shifted-slices"]
COMPOSER = "Opus 5.6"

RIGHT_CODE = ["p = np.pad(image, r)", "for dy, dx in np.ndindex(k, k):", "    part = p[dy : dy + h, dx : dx + w]", "    out += K[dy, dx] * part"]
BUGS = {
    "flip_k": (3, "    out += K[k - 1 - dy, k - 1 - dx] * part"),
    "flip_back": (3, "    out += K[-1 - dy, -1 - dx] * part"),
    "swap": (3, "    out += K[dx, dy] * part"),
    "keep": (3, "    out = K[dy, dx] * part"),
    "flip_part": (2, "    part = p[2*r-dy : 2*r-dy+h, 2*r-dx : 2*r-dx+w]"),
    "still": (2, "    part = p[r : r + h, r : r + w]"),
    "half": (1, "for dy, dx in np.ndindex(r, r):"),
    "pad": (0, "p = np.pad(image, k)"),
}
COUNT = 8


def make(rng):
    slip = str(rng.choice(list(BUGS)))
    bad, line = BUGS[slip]
    return {"lines": [line if i == bad else c for i, c in enumerate(RIGHT_CODE)], "bad": bad, "slip": slip, "fixed": RIGHT_CODE[bad].strip()}


def check(p):
    import numpy as np

    rng = np.random.default_rng(2)
    image, K = rng.random((6, 7)), rng.random((3, 3))

    def out(lines):
        scope = {"np": np, "image": image, "K": K, "k": 3, "r": 1, "h": 6, "w": 7, "out": np.zeros((6, 7))}
        exec("\n".join(lines), scope)
        return scope["out"]

    inside = lambda y, x: 0 <= y < 6 and 0 <= x < 7  # noqa: E731
    want = np.array([[sum(K[a, b] * image[y + a - 1, x + b - 1] for a in range(3) for b in range(3) if inside(y + a - 1, x + b - 1)) for x in range(7)] for y in range(6)])
    works = lambda lines: np.allclose(out(lines), want)  # noqa: E731
    assert not works(p["lines"])
    repairs = [i for i, c in enumerate(RIGHT_CODE) if works(p["lines"][:i] + [c] + p["lines"][i + 1:])]
    assert repairs == [p["bad"]]


ASK = {
    "en": "This should cross-correlate an `h` × `w` image with a `k` × `k` kernel `K`, with zero padding. `k` is odd, `r = k // 2`, and `out` starts as `h` × `w` zeros. Which line is wrong?",
    "vi": "Đoạn này phải tính tương quan chéo (cross-correlation) của ảnh `h` × `w` với kernel `K` cỡ `k` × `k`, đệm 0. `k` lẻ, `r = k // 2`, và `out` ban đầu là mảng `h` × `w` toàn số 0. Dòng nào sai?",
}
LINES = ["`{{ lines[0] }}`", "`{{ lines[1] }}`", "`{{ lines[2] }}`", "`{{ lines[3] }}`"]
BAD = "bad"
WHY = {
    "en": "It should be `{{ fixed }}`. {% if slip in ('flip_k', 'flip_back', 'flip_part') %}As it stands, each weight meets the pixel on the opposite side: the kernel is flipped, which is convolution.{% elif slip == 'swap' %}`dy` counts rows and `dx` columns, so `K[dx, dy]` uses the transposed kernel.{% elif slip == 'keep' %}The output is the sum over all weights, and `=` keeps only the last one.{% elif slip == 'still' %}This slice never moves, so every weight meets the same pixel.{% elif slip == 'half' %}Every weight needs its turn, and there are `k` × `k` of them.{% else %}At `dy = dx = r`, the centre weight, the slice must be the image itself, so the padding is `r` wide.{% endif %}",
    "vi": "Dòng đúng là `{{ fixed }}`. {% if slip in ('flip_k', 'flip_back', 'flip_part') %}Viết như trên thì mỗi trọng số gặp điểm ảnh ở phía đối diện: kernel bị lật, tức là tích chập.{% elif slip == 'swap' %}`dy` đếm hàng, `dx` đếm cột, nên `K[dx, dy]` dùng nhầm kernel chuyển vị.{% elif slip == 'keep' %}Kết quả là tổng trên mọi trọng số, còn `=` chỉ giữ lại trọng số cuối.{% elif slip == 'still' %}Lát cắt này đứng yên, nên trọng số nào cũng gặp cùng một điểm ảnh.{% elif slip == 'half' %}Trọng số nào cũng phải đến lượt, mà có `k` × `k` trọng số.{% else %}Tại `dy = dx = r`, tức trọng số ở tâm, lát cắt phải là chính ảnh gốc, nên phần đệm rộng `r`.{% endif %}",
}
HINTS = [
    {"en": "Each weight meets which pixel of the image?", "vi": "Mỗi trọng số gặp điểm ảnh nào của ảnh?"},
    {"en": "Follow the top left output pixel through the whole loop.", "vi": "Lần theo điểm ảnh ra ở góc trên bên trái qua cả vòng lặp."},
]
