"""Pick a test that can reveal a flipped kernel after symmetric tests passed."""
KIND = "choice"
SECONDS = 27
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    a, b = rng.choice([0, 1, 2, 3], size=2, replace=False).tolist()
    w = int(rng.integers(1, 3))
    asymmetric = [w, 0, 0] if rng.integers(2) else [0, 0, w]
    textured = [a, b, b]
    cases = [
        {"k": asymmetric, "x": textured},
        {"k": [w, 0, w], "x": textured},
        {"k": asymmetric, "x": [a, a, a]},
    ]

    def outputs(case):
        k, x = case["k"], case["x"]
        return sum(w * v for w, v in zip(k, x)), sum(w * v for w, v in zip(k[::-1], x))

    right, = [v for v in cases if outputs(v)[0] != outputs(v)[1]]
    direct, flipped = outputs(right)
    return {"right": right, "wrong": [v for v in cases if v != right], "direct": direct, "flipped": flipped}


def check(p):
    import numpy as np

    for case, separates in [(p["right"], True), *((v, False) for v in p["wrong"])]:
        patch = np.tile(case["x"], (3, 1))
        kernel = np.zeros((3, 3), int)
        kernel[1, :] = case["k"]
        direct = int((patch * kernel).sum())
        flipped = int((patch * np.rot90(kernel, 2)).sum())
        # Equal end weights, or equal end pixels, force the two outputs to agree.
        assert (direct != flipped) == separates
        if separates:
            assert direct == p["direct"] and flipped == p["flipped"]


ASK = {
    "en": "A filter passes its tests with a symmetric kernel, but may flip the kernel (left to right, top to bottom) by mistake. Which test shows this at the window’s centre? Each option gives the kernel’s middle row (other weights zero), then the window’s middle row.",
    "vi": "Bộ lọc qua được các phép thử với kernel đối xứng, nhưng có thể đang lật nhầm kernel (trái sang phải, trên xuống dưới). Phép thử nào, tính tại tâm cửa sổ, sẽ làm lộ lỗi đó? Mỗi phương án ghi hàng giữa của kernel (các trọng số khác bằng 0), rồi đến hàng giữa của cửa sổ.",
}
RIGHT = "`{{ right.k }}`, `{{ right.x }}`"
WRONG = [
    ("`{{ wrong[0].k }}`, `{{ wrong[0].x }}`",
     {"en": "The two end weights are equal, so flipping the kernel changes nothing.",
      "vi": "Hai trọng số ở hai đầu bằng nhau, nên lật xong kernel vẫn y như cũ."}),
    ("`{{ wrong[1].k }}`, `{{ wrong[1].x }}`",
     {"en": "The moved weight still sees the same pixel value at either end of the row.",
      "vi": "Trọng số đổi chỗ nhưng vẫn gặp cùng một giá trị điểm ảnh ở cả hai đầu hàng."}),
]
WHY = {
    "en": "The nonzero weight meets different pixels on the two ends of the row. Without a flip you get {{ direct }}, and with a flip you get {{ flipped }}.",
    "vi": "Trọng số khác 0 gặp hai giá trị khác nhau ở hai đầu hàng. Không lật thì ra {{ direct }}, còn lật thì ra {{ flipped }}.",
}
HINTS = [
    {"en": "What does a flip do to the kernel’s row?", "vi": "Lật kernel thì hàng giữa của nó thành ra sao?"},
    {"en": "Is an asymmetric kernel enough on its own?", "vi": "Chỉ cần kernel không đối xứng là đủ chưa?"},
]
