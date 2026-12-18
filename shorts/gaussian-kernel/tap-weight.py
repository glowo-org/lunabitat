"""How light a tap is one, two or three sigmas from the centre."""
KIND = "choice"
SECONDS = 20
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"


def make(rng):
    sigma, k = int(rng.choice([1, 2, 3, 4, 5])), int(rng.choice([1, 2, 3]))
    weights = {1: "0.61", 2: "0.14", 3: "0.01"}
    return {"sigma": sigma, "d": k * sigma, "k": k, "right": weights[k], "wrong": [w for j, w in weights.items() if j != k], "far": [j for j in weights if j != k]}


def check(p):
    import math

    weight = lambda d: math.exp(-d * d / (2 * p["sigma"] ** 2))  # noqa: E731
    assert f"{weight(p['d']):.2f}" == p["right"]
    assert all(f"{weight(j * p['sigma']):.2f}" == w for j, w in zip(p["far"], p["wrong"]))


ASK = {
    "en": r"A Gaussian kernel has $\sigma = {{ sigma }}$. How heavy is the tap {{ d }} pixel{{ 's' if d > 1 }} from the centre, compared with the centre tap?",
    "vi": r"Một kernel Gauss có $\sigma = {{ sigma }}$. So với hệ số ở tâm, hệ số cách đó {{ d }} điểm ảnh nặng bao nhiêu?",
}
RIGHT = {"en": "about {{ right }} times as heavy", "vi": "khoảng {{ right }} lần"}
WRONG = [
    ({"en": "about {{ wrong[0] }} times as heavy", "vi": "khoảng {{ wrong[0] }} lần"}, {"en": r"That is the weight at ${{ far[0] if far[0] > 1 }}\sigma$.", "vi": r"Đó là hệ số tại ${{ far[0] if far[0] > 1 }}\sigma$."}),
    ({"en": "about {{ wrong[1] }} times as heavy", "vi": "khoảng {{ wrong[1] }} lần"}, {"en": r"That is the weight at ${{ far[1] if far[1] > 1 }}\sigma$.", "vi": r"Đó là hệ số tại ${{ far[1] if far[1] > 1 }}\sigma$."}),
    ({"en": "just as heavy", "vi": "nặng bằng nhau"}, {"en": "Only a box filter weighs all taps the same.", "vi": "Chỉ bộ lọc trung bình mới cho mọi hệ số bằng nhau."}),
]
WHY = {
    "en": r"The distance is ${{ k if k > 1 }}\sigma$, so the weight is $e^{-{{ k }}^2/2} \approx {{ right }}$. At $3\sigma$ almost nothing is left, which is why kernels are cut there.",
    "vi": r"Khoảng cách là ${{ k if k > 1 }}\sigma$, nên hệ số là $e^{-{{ k }}^2/2} \approx {{ right }}$. Tại $3\sigma$ gần như không còn gì, nên người ta cắt kernel ở đó.",
}
HINTS = [
    {"en": "Measure the distance in sigmas first.", "vi": "Trước hết hãy đo khoảng cách bằng $\\sigma$."},
    {"en": "At $k$ sigmas the weight is $e^{-k^2/2}$. For $k = 1$ that is about 0.6, and it falls fast.", "vi": "Cách $k$ lần $\\sigma$ thì hệ số là $e^{-k^2/2}$. Với $k = 1$ nó khoảng 0.6, rồi giảm rất nhanh."},
]
