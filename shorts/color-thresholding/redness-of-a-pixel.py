"Recall which rival channel limits a red mask's contrast score."
KIND = 'number'
SECONDS = 20
SEED = 'color-segmentation/redness-of-a-pixel'
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"
COUNT = 6


def make(rng):
    r = int(rng.integers(5, 11))
    g, b = rng.choice(range(1, 9), 2, replace=False).tolist()
    return {"rgb": [r / 10, g / 10, b / 10],
            "answer": (r - max(g, b)) / 10, "rival": max(g, b) / 10,
            "gap": (r - min(g, b)) / 10, "red": r / 10}


def check(p):
    from fractions import Fraction

    r, g, b = [Fraction(str(c)) for c in p["rgb"]]
    assert float(min(r - g, r - b)) == p["answer"]


ASK = {
    'en': 'A laser-dot detector measures the redness of RGB $({{ rgb | join(", ") }})$. What redness score does it give this pixel?',
    'vi': 'Bộ dò chấm laser tính độ đỏ của điểm ảnh RGB $({{ rgb | join(", ") }})$. Độ đỏ của điểm ảnh này bằng bao nhiêu?',
}
ANSWER = "answer"
SLIPS = [
    ('red', {'en': 'Redness compares red with the other channels.', 'vi': 'Độ đỏ so sánh kênh đỏ với hai kênh kia.'}),
    ('gap', {'en': 'You subtracted the smaller channel.', 'vi': 'Bạn đã trừ kênh nhỏ hơn.'}),
]
WHY = {
    'en': 'Subtract the larger of $G$ and $B$, here {{ rival }}, from $R$. The redness is {{ answer }}.',
    'vi': 'Lấy $R$ trừ giá trị lớn hơn trong $G$ và $B$, ở đây là {{ rival }}. Độ đỏ bằng {{ answer }}.',
}

HINTS = [
    {'en': 'Which other channel comes closest to red?', 'vi': 'Kênh nào cao hơn trong hai kênh còn lại?'},
]
