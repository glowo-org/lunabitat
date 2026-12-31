"""Set the lowest redness cutoff that blocks a bright distractor."""
KIND = "number"
SECONDS = 25
SEED = "color-segmentation/safe-thresholds"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    r = int(rng.choice([8, 9, 10]))
    strong = int(rng.choice([5, 6, 7]))
    weak = int(rng.choice([2, 3]))
    other = rng.permutation([strong, weak]).tolist()
    return {"dot": [r / 10, 0.1, 0.1], "wall": [r / 10, *[v / 10 for v in other]],
            "answer": (r - strong) / 10, "weak": (r - weak) / 10, "dot_score": (r - 1) / 10}


def check(p):
    import numpy as np

    dot, wall = np.rint(np.array([p["dot"], p["wall"]]) * 10).astype(int)
    cuts = [t for t in range(11) if np.all(dot[0] - dot[1:] > t) and not np.all(wall[0] - wall[1:] > t)]
    assert min(cuts) / 10 == p["answer"]


ASK = {
    "en": "The laser dot is RGB $({{ dot | join(', ') }})$. A distractor is $({{ wall | join(', ') }})$. Keep pixels with redness strictly above $t$. What is the smallest $t$ that blocks the distractor and keeps the dot?",
    "vi": "Chấm laser có RGB $({{ dot | join(', ') }})$. Điểm ảnh gây nhiễu có RGB $({{ wall | join(', ') }})$. Chỉ giữ điểm ảnh có độ đỏ lớn hơn $t$. Ngưỡng $t$ nhỏ nhất loại được điểm nhiễu mà vẫn giữ chấm laser là bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [
    ("weak", {"en": "Subtract the stronger of the two rival channels. The weaker one gives a cutoff higher than necessary.",
              "vi": "Hãy trừ kênh đối thủ mạnh hơn. Trừ kênh yếu hơn thì đặt ngưỡng cao hơn mức cần thiết."}),
    ("dot_score", {"en": "This equals the dot's own score, so a strict cutoff would drop the dot.",
                   "vi": "Ngưỡng này bằng độ đỏ của chấm laser, nên điều kiện lớn hơn sẽ loại luôn chấm."}),
]
WHY = {
    "en": "Subtract the larger of $G$ and $B$ from $R$. The distractor scores {{ answer }}, which fails at equality, and the dot scores {{ dot_score }}, which passes.",
    "vi": "Lấy $R$ trừ kênh lớn hơn trong $G$ và $B$. Điểm nhiễu có độ đỏ {{ answer }}, vừa bằng ngưỡng nên bị loại, còn chấm laser có độ đỏ {{ dot_score }} nên được giữ.",
}


HINTS = [
    {"en": "Redness scores for the two pixels.", "vi": "Độ đỏ của hai điểm ảnh."},
    {"en": "What happens right at the threshold?", "vi": "Nếu độ đỏ đúng bằng ngưỡng thì sao?"},
]
