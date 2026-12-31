"""Choose the smallest kernel with the same reach along a wider Gaussian."""
KIND = "number"
SECONDS = 20
SEED = "gaussian-kernel/how-many-taps"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

import math

COUNT = 9


def make(rng):
    sigma = int(rng.choice([5, 6, 7, 8, 9, 12, 14, 15, 16, 18, 20, 25, 30])) / 10
    radius = math.ceil(3 * sigma)
    return {"sigma": sigma, "r": radius, "answer": 2 * radius + 1,
            "short": 2 * (radius - 1) + 1, "even": 2 * radius}


def check(p):
    # Compare the relative weight of the outermost kept tap with the baseline.
    target = math.exp(-4.5)
    sigma, r = p["sigma"], p["r"]
    assert math.exp(-0.5 * ((r - 1) / sigma) ** 2) > target
    assert math.exp(-0.5 * (r / sigma) ** 2) <= target + 1e-12
    assert p["answer"] == len(range(-r, r + 1))


ASK = {
    "en": r"A 1D Gaussian with $\sigma=1$ keeps taps 3 pixels to each side. At $\sigma={{ sigma | num }}$, how many whole-pixel taps does the smallest centred kernel need to reach the same relative drop in weight or more?",
    "vi": r"Với $\sigma=1$, bộ lọc Gauss 1D giữ các hệ số cách tâm tới 3 điểm ảnh về mỗi phía. Với $\sigma={{ sigma | num }}$, hãy giữ hệ số đến chỗ trọng số giảm ít nhất theo cùng tỉ lệ so với đỉnh. Kernel đối xứng nhỏ nhất cần bao nhiêu hệ số? Đặt các hệ số tại vị trí nguyên.",
}
ANSWER = "answer"
SLIPS = [
    ("short", {"en": "One step less on each side cuts the bell too early.",
               "vi": "Bớt một bước mỗi phía sẽ cắt đường cong quá sớm."}),
    ("even", {"en": "That counts the side taps. Include the centre tap as well.",
              "vi": "Số đó chỉ tính các hệ số ở hai phía. Phải tính cả hệ số ở tâm."}),
]
WHY = {
    "en": r"The baseline reaches three standard deviations out, so use radius $\lceil 3 \cdot {{ sigma | num }} \rceil={{ r }}$. That is {{ r }} taps on each side and one in the centre.",
    "vi": r"Kernel ban đầu vươn tới ba lần độ lệch chuẩn, nên bán kính mới là $\lceil 3 \cdot {{ sigma | num }} \rceil={{ r }}$. Mỗi phía có {{ r }} hệ số và ở tâm có thêm một hệ số.",
}

HINTS = [
    {"en": "Distance measured in standard deviations.", "vi": "Khoảng cách tính theo độ lệch chuẩn."},
    {"en": "Two sides and the centre tap.", "vi": "Các hệ số ở hai phía và hệ số ở tâm."},
]
