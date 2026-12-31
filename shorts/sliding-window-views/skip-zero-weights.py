"""Match the nonzero corner taps of a kernel to full-window slices."""
KIND = "multi"
SECONDS = 20
SEED = "shifted-slices/skip-zero-weights"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

SLICES = ["I[:-2, :-2]", "I[:-2, 2:]", "I[2:, :-2]", "I[2:, 2:]"]


def make(rng):
    keep = sorted(rng.choice(4, size=2, replace=False).tolist())
    skip = [i for i in range(4) if i not in keep]
    kernel = [[int(0 in keep), 0, int(1 in keep)], [0, 0, 0], [int(2 in keep), 0, int(3 in keep)]]
    return {"kernel": kernel, "keep": [SLICES[i] for i in keep], "skip": [SLICES[i] for i in skip]}


def check(p):
    import numpy as np
    from numpy.lib.stride_tricks import sliding_window_view

    image = (2 ** np.arange(20)).reshape(4, 5)
    windows = sliding_window_view(image, (3, 3))
    expected = (windows * p["kernel"]).sum(axis=(-2, -1))
    for i, left in enumerate(SLICES):
        for right in SLICES[i + 1:]:
            values = eval(left, {"I": image}) + eval(right, {"I": image})
            assert np.array_equal(values, expected) == ({left, right} == set(p["keep"]))


ASK = {
    "en": "Use the 3 × 3 kernel `{{ kernel }}` on image `I`, without flipping it or padding the image. Which slices must be added to get the result for all full windows? Tick all.",
    "vi": "Dùng kernel 3 × 3 `{{ kernel }}` trên ảnh `I`, giữ nguyên chiều kernel và không đệm ảnh. Cần cộng những lát cắt nào để có kết quả cho mọi cửa sổ trọn vẹn? Chọn tất cả.",
}
RIGHT = ["`{{ keep[0] }}`", "`{{ keep[1] }}`"]
WRONG = [
    ("`{{ skip[0] }}`", {"en": "The crop reads a corner whose kernel weight is 0.", "vi": "Lát cắt này đọc một ô góc có trọng số 0."}),
    ("`{{ skip[1] }}`", {"en": "That shifted slice would be multiplied by 0.", "vi": "Lát cắt lệch này sẽ được nhân với 0."}),
]
WHY = {
    "en": "The two nonzero taps choose `{{ keep[0] }}` and `{{ keep[1] }}`. From each window these slices read the corners with weight 1.",
    "vi": "Hai ô có trọng số khác 0 ứng với `{{ keep[0] }}` và `{{ keep[1] }}`. Trong mỗi cửa sổ, hai lát cắt này đọc đúng các góc có trọng số 1.",
}


HINTS = [
    {"en": "Where does each slice start?", "vi": "Mỗi lát cắt bắt đầu ở đâu?"},
]
