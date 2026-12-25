"""The line of code that breaks the angle of a shape."""
KIND = "line"
SECONDS = 30
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

RIGHT_CODE = [
    "y, x = np.nonzero(mask)",
    "dx, dy = x - x.mean(), y - y.mean()",
    "mu20, mu02 = (dx * dx).sum(), (dy * dy).sum()",
    "mu11 = (dx * dy).sum()",
    "theta = 0.5 * np.arctan2(2 * mu11, mu20 - mu02)",
]
BUGS = [
    (0, "x, y = np.nonzero(mask)", "`np.nonzero` gives the rows first, then the columns.", "`np.nonzero` trả về hàng trước, cột sau."),
    (1, "dx, dy = x, y", "These sums need distances from the centroid. Otherwise the angle depends on where the shape is.", "Các tổng này cần khoảng cách tới trọng tâm. Nếu không, góc sẽ phụ thuộc vào vị trí của hình."),
    (2, "mu20, mu02 = (dy * dy).sum(), (dx * dx).sum()", "The spread along x comes from `dx`, the spread along y from `dy`.", "Độ trải theo x tính từ `dx`, độ trải theo y tính từ `dy`."),
    (3, "mu11 = dx.sum() * dy.sum()", "Multiply pixel by pixel, then add. `dx.sum()` alone is always 0.", "Nhân từng điểm ảnh rồi mới cộng. Riêng `dx.sum()` thì luôn bằng 0."),
    (4, "theta = np.arctan2(2 * mu11, mu20 - mu02)", "`arctan2` gives twice the angle here, so it is halved.", "Ở đây `arctan2` cho ra hai lần góc cần tìm, nên phải chia đôi."),
    (4, "theta = 0.5 * np.arctan2(mu20 - mu02, 2 * mu11)", "`mu11` goes first. A flat bar has `mu11 = 0`, and its angle must be 0.", "`mu11` đứng trước. Thanh nằm ngang có `mu11 = 0`, và góc của nó phải bằng 0."),
]
COUNT = 6


def make(rng):
    bad, line, en, vi = BUGS[int(rng.integers(len(BUGS)))]
    return {"lines": [line if k == bad else c for k, c in enumerate(RIGHT_CODE)], "bad": bad, "fixed": RIGHT_CODE[bad], "en": en, "vi": vi}


def check(p):
    import numpy as np

    mask = np.zeros((30, 40), bool)
    for k in range(20):  # a bar that goes two columns right for each row down
        mask[8 + k // 2, 5 + k] = True

    def theta(lines):
        scope = {"np": np, "mask": mask}
        exec("\n".join(lines), scope)
        return scope["theta"]

    i, j = np.nonzero(mask)
    _, axes = np.linalg.eigh(np.cov(np.stack([j, i])))  # the direction in which the pixels spread most
    want = np.arctan(axes[1, 1] / axes[0, 1])
    assert not np.isclose(theta(p["lines"]), want)
    assert np.isclose(theta([p["fixed"] if k == p["bad"] else c for k, c in enumerate(p["lines"])]), want)


ASK = {
    "en": "This should find the angle between the $x$ axis and the long axis of a white shape. `x` holds columns, `y` rows; `mu20` is the spread along x, `mu02` along y. Which line has the bug?",
    "vi": "Đoạn này phải tìm góc giữa trục $x$ và trục dài của một hình trắng. `x` giữ các cột, `y` giữ các hàng; `mu20` là độ trải theo x, `mu02` là độ trải theo y. Dòng nào có lỗi?",
}
LINES = ["`{{ lines[%d] }}`" % k for k in range(5)]
BAD = "bad"
WHY = {"en": "It should be `{{ fixed }}`. {{ en }}", "vi": "Dòng đúng là `{{ fixed }}`. {{ vi }}"}
HINTS = [
    {"en": "Centroid first, then moments, then the angle.", "vi": "Trước là trọng tâm, rồi các momen, rồi góc."},
    {"en": "Picture a tilted bar far from pixel (0, 0).", "vi": "Hình dung một thanh nghiêng, nằm xa điểm ảnh (0, 0)."},
]
