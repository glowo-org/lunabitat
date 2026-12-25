"""Use the weight of the only RGB channel that changes."""
KIND = "number"
SECONDS = 20
SEED = "luma/one-channel-changes"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    grey = int(rng.integers(4, 8)) * 10
    delta = int(rng.choice([-30, 30]))
    channel = int(rng.integers(3))
    weight = [3, 6, 1][channel]
    shifted = delta * weight // 10
    return {"grey": grey, "delta": delta, "channel": "RGB"[channel],
            "level": grey + delta, "weight": weight / 10, "shifted": shifted,
            "answer": grey + shifted, "mean": grey + delta // 3}


def check(p):
    from fractions import Fraction

    rgb = [p["level"] if name == p["channel"] else p["grey"] for name in "RGB"]
    y = sum(w * c for w, c in zip(map(Fraction, ("0.3", "0.6", "0.1")), rgb))
    assert y == p["answer"] and y not in (p["mean"], p["grey"])
    assert sum(rgb) / 3 == p["mean"]


ASK = {
    "en": "An RGB pixel starts with all channels at {{ grey }}. Only {{ channel }} changes, to {{ level }}. Using $Y = 0.3R + 0.6G + 0.1B$, what is the new grayscale value?",
    "vi": "Một điểm ảnh RGB ban đầu có cả ba kênh bằng {{ grey }}. Chỉ kênh {{ channel }} đổi thành {{ level }}. Dùng $Y = 0.3R + 0.6G + 0.1B$, mức xám mới bằng bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [
    ("mean", {"en": "That gives each channel one third of the weight. Channel {{ channel }} has weight {{ weight | num }} here.",
              "vi": "Bạn cho mỗi kênh trọng số một phần ba. Ở đây kênh {{ channel }} có trọng số {{ weight | num }}."}),
    ("grey", {"en": "That is the old grayscale value, before channel {{ channel }} changed.",
              "vi": "Đó là mức xám cũ, trước khi kênh {{ channel }} thay đổi."}),
]
WHY = {
    "en": "The weights sum to 1, so the starting grayscale value is {{ grey }}. Channel {{ channel }} changes by {{ delta }}, moving the gray by ${{ weight | num }} \\cdot ({{ delta }}) = {{ shifted }}$ to {{ answer }}.",
    "vi": "Tổng trọng số bằng 1 nên mức xám ban đầu là {{ grey }}. Kênh {{ channel }} đổi một lượng {{ delta }}, làm mức xám đổi ${{ weight | num }} \\cdot ({{ delta }}) = {{ shifted }}$, thành {{ answer }}.",
}
HINTS = [
    {"en": "One more unit of {{ channel }}: how much more $Y$?", "vi": "Kênh {{ channel }} tăng 1 thì $Y$ tăng bao nhiêu?"},
]
