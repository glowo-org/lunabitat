"""Recover the area of the union from the overlap and the IoU."""
KIND = "number"
SECONDS = 20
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
    {"en": "Write IoU as a fraction. Which area goes on top, and which one below?", "vi": "Viết IoU thành một phân số. Diện tích nào ở tử, diện tích nào ở mẫu?"},
    {"en": "The shared area is {{ 'half' if iou == 0.5 else 'a quarter' }} of the union. So {{ overlap }} is {{ 'half' if iou == 0.5 else 'a quarter' }} of what?", "vi": "Diện tích phần giao bằng {{ 'một nửa' if iou == 0.5 else 'một phần tư' }} phần hợp. Vậy {{ overlap }} là {{ 'một nửa' if iou == 0.5 else 'một phần tư' }} của số nào?"},
]
