"""The line of code that breaks a mask for bright red pixels."""
KIND = "line"
SECONDS = 30
SEED = "color-segmentation/find-the-bug"
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

RIGHT_CODE = [
    "r, g, b = img[..., 0], img[..., 1], img[..., 2]",
    "redness = r - np.maximum(g, b)",
    "red = redness > 0.5",
    "bright = r > 0.8",
    "mask = red & bright",
]
BUGS = [
    (0, "r, g, b = img[..., 2], img[..., 1], img[..., 0]", "In RGB order, red is channel 0. This way the code finds blue things.", "Theo thứ tự RGB, đỏ là kênh 0. Viết như vậy thì đoạn mã đi tìm vật màu xanh dương."),
    (1, "redness = r - np.minimum(g, b)", "With the smaller channel, yellow $(1, 1, 0)$ passes as red.", "Nếu trừ kênh nhỏ hơn, màu vàng $(1, 1, 0)$ cũng được coi là đỏ."),
    (1, "redness = r - np.maximum(r, b)", "Taking $r$ away from itself never leaves more than 0, so the mask stays empty.", "Lấy $r$ trừ đi chính nó thì không bao giờ được số lớn hơn 0, nên mask luôn rỗng."),
    (2, "red = r > 0.5", "White has a high $r$ too, so this lets the white pixels in.", "Màu trắng cũng có $r$ cao, nên dòng này để lọt các điểm ảnh trắng."),
    (3, "bright = g > 0.8", "Bright red has a low $g$, so the very pixels you want are lost.", "Đỏ tươi có $g$ thấp, nên mất đúng những điểm ảnh cần tìm."),
    (4, "mask = red | bright", "`|` accepts either one, so white, which is only bright, gets in.", "`|` chỉ cần một trong hai, nên màu trắng, vốn chỉ sáng, cũng lọt vào."),
]
COUNT = 6


def make(rng):
    bad, line, en, vi = BUGS[int(rng.integers(len(BUGS)))]
    return {"lines": [line if k == bad else c for k, c in enumerate(RIGHT_CODE)], "bad": bad, "fixed": RIGHT_CODE[bad], "en": en, "vi": vi}


def check(p):
    import numpy as np

    grid = np.linspace(0, 1, 11)
    img = np.stack(np.meshgrid(grid, grid, grid, indexing="ij"), axis=-1)
    want = [[[bool(r > 0.8 and r - g > 0.5 and r - b > 0.5) for b in grid] for g in grid] for r in grid]

    def mask(lines):
        scope = {"np": np, "img": img}
        exec("\n".join(lines), scope)
        return scope["mask"].tolist()

    assert mask(p["lines"]) != want
    assert mask([p["fixed"] if k == p["bad"] else c for k, c in enumerate(p["lines"])]) == want


ASK = {
    "en": "`img` is an RGB image with values from 0 to 1. This should keep the pixels whose red is bright and far above both green and blue. Which line has the bug?",
    "vi": "`img` là ảnh RGB có giá trị từ 0 đến 1. Đoạn này phải giữ những điểm ảnh có kênh đỏ vừa sáng vừa cao hơn hẳn cả xanh lá lẫn xanh dương. Dòng nào có lỗi?",
}
LINES = ["`{{ lines[%d] }}`" % k for k in range(5)]
BAD = "bad"
WHY = {"en": "It should be `{{ fixed }}`. {{ en }}", "vi": "Dòng đúng là `{{ fixed }}`. {{ vi }}"}
HINTS = [
    {"en": "Push a few colours through the lines.", "vi": "Cho vài màu chạy thử qua các dòng."},
    {"en": "Bright red, white, yellow: which should pass?", "vi": "Đỏ tươi, trắng, vàng: màu nào phải được giữ?"},
]
