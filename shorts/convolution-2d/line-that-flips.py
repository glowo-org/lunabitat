"""Find a scalar cross-correlation defect at an interior pixel."""
KIND = "line"
SECONDS = 25
SEED = "cross-correlation/line-that-flips"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

CODE = [
    "total = 0",
    "for i, j in np.ndindex(K.shape):",
    "    weight = K[i, j]",
    "    pixel = I[y + i - r, x + j - r]",
    "    total += weight * pixel",
]
BUGS = [
    (2, "    weight = K[-1 - i, -1 - j]", "It uses the weight across the centre.", "Dòng này lấy trọng số ở phía đối diện qua tâm."),
    (2, "    weight = K[j, i]", "It swaps the kernel's rows and columns.", "Dòng này đổi chỗ hàng và cột của kernel."),
    (3, "    pixel = I[y + r - i, x + r - j]", "It reads the pixel across the centre.", "Dòng này đọc điểm ảnh ở phía đối diện qua tâm."),
    (3, "    pixel = I[y + j - r, x + i - r]", "It swaps the row and column offsets.", "Dòng này đổi chỗ độ lệch theo hàng và theo cột."),
    (4, "    total = weight * pixel", "It overwrites the previous products instead of adding them.", "Dòng này ghi đè các tích trước đó thay vì cộng dồn."),
    (4, "    total += weight + pixel", "Each contribution is a product of the weight and the pixel.", "Mỗi số hạng phải là tích của trọng số và giá trị điểm ảnh."),
]
COUNT = 6


def make(rng):
    bad, wrong, en, vi = BUGS[int(rng.integers(len(BUGS)))]
    lines = CODE.copy()
    lines[bad] = wrong
    return {"lines": lines, "bad": bad, "fixed": CODE[bad].strip(), "en": en, "vi": vi}


def check(p):
    import numpy as np

    rng = np.random.default_rng(2)
    for r in (1, 2):
        image = rng.integers(0, 10, (9, 9))
        kernel = rng.integers(-3, 4, (2 * r + 1, 2 * r + 1))
        y, x = 4, 5
        expected = (kernel * image[y-r:y+r+1, x-r:x+r+1]).sum()

        def run(lines):
            scope = {"np": np, "I": image, "K": kernel, "y": y, "x": x, "r": r}
            exec("\n".join(lines), scope)
            return scope["total"]

        repairs = [i for i, line in enumerate(CODE) if run(p["lines"][:i] + [line] + p["lines"][i+1:]) == expected]
        assert run(p["lines"]) != expected and repairs == [p["bad"]]


ASK = {
    "en": "Compute the cross-correlation of image `I` and a square kernel `K` at pixel `(y, x)`, at least `r` pixels from the image edges. The kernel has width `2*r + 1`. Which line has the bug?",
    "vi": "Tính tương quan chéo của ảnh `I` với kernel vuông `K` tại điểm ảnh `(y, x)` cách biên ít nhất `r` điểm ảnh. Kernel rộng `2*r + 1`. Dòng nào có lỗi?",
}
LINES = ["`{{ lines[%d] }}`" % k for k in range(5)]
BAD = "bad"
WHY = {
    'en': 'Use `{{ fixed }}`. {{ en }}',
    'vi': 'Dùng `{{ fixed }}`. {{ vi }}',
}


HINTS = [
    {"en": "Which pixel lines up with each weight?", "vi": "Mỗi trọng số khớp với điểm ảnh nào?"},
]
