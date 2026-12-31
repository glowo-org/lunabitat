"""Compare a box IoU computed from areas against a strict removal threshold."""
KIND = "number"
SECONDS = 20
SEED = "iou/nms-from-areas"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    union = int(rng.choice([4, 5, 8, 10]))
    share = int(rng.integers(1, union))
    return {"share": share, "union": union, "answer": share / union, "inverse": union / share}


def check(p):
    from fractions import Fraction

    a = set(range(p["share"] + 1))
    b = set(range(1, p["union"]))
    iou = Fraction(len(a & b), len(a | b))
    assert iou == Fraction(p["share"], p["union"])
    assert float(iou) == p["answer"] and float(1 / iou) == p["inverse"]


ASK = {
    "en": "NMS has kept box A. A and B intersect over area {{ share }} and their union has area {{ union }}. B is removed if its IoU with A exceeds the threshold. What is the smallest threshold that keeps B?",
    "vi": "NMS đã giữ hộp A. Phần giao của A với B có diện tích {{ share }}, phần hợp có diện tích {{ union }}. B bị loại nếu IoU với A vượt ngưỡng. Ngưỡng nhỏ nhất để giữ B là bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [
    ("inverse", {"en": "The areas are reversed. IoU divides the intersection area by the union area.",
                 "vi": "Hai diện tích bị đảo chỗ. IoU lấy diện tích phần giao chia cho phần hợp."}),
]
WHY = {
    "en": "IoU is intersection over union, {{ share }}/{{ union }}. At that threshold the IoU equals the threshold, so B stays. Any smaller threshold removes B.",
    "vi": "IoU là tỉ lệ diện tích phần giao trên phần hợp, {{ share }}/{{ union }}. Ở ngưỡng đó, IoU bằng ngưỡng nên B được giữ. Ngưỡng thấp hơn sẽ loại B.",
}
HINTS = [
    {"en": "Which area goes under the fraction bar?", "vi": "Diện tích nào nằm ở mẫu số?"},
]
