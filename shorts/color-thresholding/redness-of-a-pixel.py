"""How far the red channel stands above both other channels."""
KIND = "number"
SECONDS = 15
SEED = "color-segmentation/redness-of-a-pixel"
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"


def make(rng):
    while True:
        # the answer first: with three channels drawn at random it is 0.1 more often than not
        answer, top = int(rng.integers(1, 7)), int(rng.integers(2, 9))
        r, low = answer + top, int(rng.integers(1, top))
        # the order follows from the numbers, so no version is another one with G and B swapped
        g, b = (top, low) if (answer + low) % 2 else (low, top)
        out = {"answer": answer, "low": r - low, "both": r - g - b}
        if 6 <= r <= 10 and out["both"] != 0:
            return {"r": r / 10, "g": g / 10, "b": b / 10, "top": max(g, b) / 10, **{k: v / 10 for k, v in out.items()}}


def check(p):
    # the largest step, in tenths, by which R can come down and still not be below G or below B
    r, g, b = (round(10 * p[k]) for k in "rgb")
    assert max(s for s in range(11) if r - s >= g and r - s >= b) == round(10 * p["answer"])


ASK = {
    "en": "To find red things, you compute `r - np.maximum(g, b)` for every pixel. What does it give for the pixel $(R, G, B) = ({{ r | num }}, {{ g | num }}, {{ b | num }})$?",
    "vi": "Để tìm các vật màu đỏ, bạn tính `r - np.maximum(g, b)` cho từng điểm ảnh. Điểm ảnh $(R, G, B) = ({{ r | num }}, {{ g | num }}, {{ b | num }})$ cho kết quả bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [
    ("low", {"en": "That takes off the smaller of the two. Red has to stand out from the larger one too.", "vi": "Bạn đã trừ kênh nhỏ hơn. Đỏ phải nổi hơn cả kênh lớn hơn nữa."}),
    ("both", {"en": "That takes off both channels. `np.maximum` keeps only the larger one.", "vi": "Bạn đã trừ cả hai kênh. `np.maximum` chỉ giữ kênh lớn hơn."}),
]
WHY = {
    "en": "${{ r | num }} - {{ top | num }} = {{ answer | num }}$. Red is at least this much above each of the other two channels.",
    "vi": "${{ r | num }} - {{ top | num }} = {{ answer | num }}$. Kênh đỏ cao hơn mỗi kênh kia ít nhất chừng đó.",
}
HINTS = [
    {"en": "Here `np.maximum(g, b)` is just one number.", "vi": "Ở đây `np.maximum(g, b)` chỉ là một con số."},
]
