"""The line that breaks one level of a pyramid."""
KIND = "line"
SECONDS = 30
SEED = "image-pyramid/one-level-in-code"
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

RIGHT_CODE = [
    'p = np.pad(image, 2, mode="reflect")',
    "a = sum(k[i] * p[:, i : i+w] for i in range(5))",
    "b = sum(k[i] * a[i : i+h, :] for i in range(5))",
    "small = b[::2, ::2]",
]
BUGS = {
    "odd": (3, "small = b[1::2, 1::2]"),
    "no_blur": (3, "small = image[::2, ::2]"),
    "crop": (3, "small = b[: h//2, : w//2]"),
    "lost_pass": (2, "b = sum(k[i] * p[i : i+h, :] for i in range(5))"),
    "early": (1, "a = sum(k[i] * p[:, i : i+w : 2] for i in range(5))"),
    "pad": (0, 'p = np.pad(image, 1, mode="reflect")'),
}
COUNT = 6


def make(rng):
    slip = str(rng.choice(list(BUGS)))
    bad, line = BUGS[slip]
    return {"lines": [line if i == bad else c for i, c in enumerate(RIGHT_CODE)], "bad": bad, "slip": slip, "fixed": RIGHT_CODE[bad]}


def check(p):
    import numpy as np

    image, h, w = np.random.default_rng(6).random((9, 12)), 9, 12
    k = np.array([1, 4, 6, 4, 1]) / 16

    def works(lines):
        scope = {"np": np, "image": image, "k": k, "h": h, "w": w}
        try:
            exec("\n".join(lines), scope)
        except ValueError:  # shapes that do not match
            return False
        return scope["small"].shape == want.shape and np.allclose(scope["small"], want)

    padded = np.pad(image, 2, mode="reflect")
    want = np.array([[(padded[y:y + 5, x:x + 5] * np.outer(k, k)).sum() for x in range(0, w, 2)] for y in range(0, h, 2)])
    assert not works(p["lines"])
    repairs = [i for i, c in enumerate(RIGHT_CODE) if works(p["lines"][:i] + [c] + p["lines"][i + 1:])]
    assert repairs == [p["bad"]]


ASK = {
    "en": "This should make the next level of a pyramid from an `h` × `w` image: blur it, then keep rows and columns 0, 2, 4, …. `k` holds the weights $(1, 4, 6, 4, 1) / 16$. Which line is wrong?",
    "vi": "Đoạn này phải tạo tầng tiếp theo của kim tự tháp ảnh (image pyramid) từ một ảnh `h` × `w`: làm mờ, rồi giữ các hàng và cột 0, 2, 4, …. `k` chứa các trọng số $(1, 4, 6, 4, 1) / 16$. Dòng nào sai?",
}
LINES = ["`{{ lines[0] }}`", "`{{ lines[1] }}`", "`{{ lines[2] }}`", "`{{ lines[3] }}`"]
BAD = "bad"
WHY = {
    "en": "It should be `{{ fixed }}`. {% if slip == 'odd' %}`1::2` keeps rows and columns 1, 3, 5, ….{% elif slip == 'no_blur' %}This halves the original, so the blur is never used.{% elif slip == 'crop' %}This cuts out the top left quarter instead of taking every second pixel.{% elif slip == 'lost_pass' %}The second pass must go on from `a`, or the first one is lost.{% elif slip == 'early' %}As it stands, it already drops every second column, and the last line halves the columns once more.{% else %}A kernel of 5 weights reaches 2 pixels to each side.{% endif %}",
    "vi": "Dòng đúng là `{{ fixed }}`. {% if slip == 'odd' %}`1::2` giữ các hàng và cột 1, 3, 5, ….{% elif slip == 'no_blur' %}Dòng này lấy từ ảnh gốc, nên phần làm mờ không hề được dùng.{% elif slip == 'crop' %}Dòng này cắt lấy góc phần tư trên bên trái, chứ không lấy cách một điểm.{% elif slip == 'lost_pass' %}Lượt sau phải làm tiếp từ `a`, nếu không thì lượt đầu bị bỏ mất.{% elif slip == 'early' %}Viết như trên thì đã bỏ một nửa số cột, rồi dòng cuối lại bỏ thêm một nửa số cột còn lại.{% else %}Kernel có 5 trọng số thì với ra 2 điểm ảnh về mỗi phía.{% endif %}",
}
HINTS = [
    {"en": "Each line: what goes in, what should come out?", "vi": "Mỗi dòng: lấy gì vào, phải cho ra gì?"},
    {"en": "One pixel of `small`: which pixels of `image` is it made from?", "vi": "Một điểm ảnh của `small` được tính từ những điểm nào của `image`?"},
]
