"""Recover the area of the union from the overlap and the IoU."""
KIND = "number"
SECONDS = 20
SEED = "iou/find-the-union"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    overlap = int(rng.integers(2, 13))
    copies = int(rng.choice([2, 4]))
    iou = 1 / copies
    return {"overlap": overlap, "iou": iou,
            "answer": int(overlap / iou), "times": overlap * iou}


def check(p):
    from fractions import Fraction

    ratio = Fraction(p["iou"])
    candidates = [area for area in range(p["overlap"], 4 * p["overlap"] + 1)
                  if Fraction(p["overlap"], area) == ratio]
    assert candidates == [p["answer"]]


ASK = {
    "en": "Two boxes share an area of {{ overlap }} and have IoU {{ iou | num }}. What is the area of their union?",
    "vi": "Hai hộp có diện tích phần giao là {{ overlap }} và IoU bằng {{ iou | num }}. Diện tích phần hợp là bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [
    ("times", {"en": "That multiplies by the IoU. The union holds the shared part, so it cannot be smaller.", "vi": "Cách đó nhân với IoU. Phần hợp chứa cả phần giao, nên không thể nhỏ hơn phần giao."}),
]
WHY = {
    "en": "IoU is the shared area divided by the union area. The union is therefore {{ overlap }} divided by {{ iou | num }}.",
    "vi": "IoU là diện tích phần giao chia cho diện tích phần hợp. Vậy diện tích phần hợp bằng {{ overlap }} chia cho {{ iou | num }}.",
}
HINTS = [
    {"en": "IoU is what divided by what?", "vi": "IoU là gì chia cho gì?"},
]
