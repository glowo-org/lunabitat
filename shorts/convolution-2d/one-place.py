"""The output of a small kernel at one place, without flipping it."""
KIND = "number"
SECONDS = 20
SEED = "cross-correlation/one-place"
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"


def make(rng):
    while True:
        window = rng.integers(1, 10, (3, 3))
        K = [[0] * 3 for _ in range(3)]
        spots = [int(s) for s in rng.choice([s for s in range(9) if s != 4], 2, replace=False)]
        if spots[0] + spots[1] == 8:  # opposite places: flipping would only swap the two
            continue
        a, b = int(rng.integers(1, 4)), -int(rng.integers(1, 3))
        K[spots[0] // 3][spots[0] % 3], K[spots[1] // 3][spots[1] % 3] = a, b
        under = [int(window[s // 3, s % 3]) for s in spots]
        across = [int(window[2 - s // 3, 2 - s % 3]) for s in spots]
        answer, flipped, plus = a * under[0] + b * under[1], a * across[0] + b * across[1], a * under[0] - b * under[1]
        if len({answer, flipped, plus}) == 3 and answer > 0:
            return {"window": window.tolist(), "K": K, "a": a, "b": b, "under": under, "answer": answer, "flipped": flipped, "plus": plus}


def check(p):
    import numpy as np

    X, K = np.array(p["window"]), np.array(p["K"])
    assert (X * K).sum() == p["answer"] and (X * K[::-1, ::-1]).sum() == p["flipped"] != p["answer"]


ASK = {
    "en": "The kernel $K = {{ K | tex }}$ lies on this part of an image: ${{ window | tex }}$. What does **cross-correlation** give at the middle pixel?",
    "vi": "Kernel $K = {{ K | tex }}$ nằm trên phần ảnh này: ${{ window | tex }}$. **Tương quan chéo (cross-correlation)** cho kết quả bao nhiêu tại điểm ảnh ở giữa?",
}
ANSWER = "answer"
SLIPS = [
    ("flipped", {"en": "That flips the kernel first, which is convolution. Cross-correlation uses it as it stands.", "vi": "Đó là lật kernel trước, tức là tích chập (convolution). Tương quan chéo giữ nguyên kernel."}),
    ("plus", {"en": "The weight ${{ b }}$ is negative: its pixel is taken away, not added.", "vi": "Trọng số ${{ b }}$ là số âm: điểm ảnh ứng với nó bị trừ đi, không phải cộng vào."}),
]
WHY = {
    "en": "Each weight multiplies the pixel in the same place, and the products are added: ${{ a }} \\cdot {{ under[0] }} + ({{ b }}) \\cdot {{ under[1] }} = {{ answer }}$. The zeros add nothing.",
    "vi": "Mỗi trọng số nhân với điểm ảnh ở cùng vị trí, rồi cộng các tích lại: ${{ a }} \\cdot {{ under[0] }} + ({{ b }}) \\cdot {{ under[1] }} = {{ answer }}$. Các số 0 không góp gì.",
}
HINTS = [
    {"en": "Which pixels lie under the two non-zero weights?", "vi": "Điểm ảnh nào nằm dưới hai trọng số khác 0?"},
    {"en": "One weight is negative.", "vi": "Có một trọng số âm."},
]
