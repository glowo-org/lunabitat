"""Compare a box IoU computed from areas against a strict removal threshold."""
KIND = "choice"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"
ALSO = ["nms"]


def make(rng):
    share = int(rng.integers(1, 5))
    factor = int(rng.choice([2, 4]))
    union = factor * share
    threshold = float(rng.choice([0.2, 0.25, 0.5]))
    kept = ["A"] if share / union > threshold else ["A", "B"]
    other = ["A", "B"] if kept == ["A"] else ["A"]
    return {"share": share, "union": union, "t": threshold,
            "right": ", ".join(kept), "other": ", ".join(other), "drops": len(kept) == 1}


def check(p):
    from fractions import Fraction

    a = set(range(p["share"] + 1))
    b = set(range(1, p["union"]))
    iou = Fraction(len(a & b), len(a | b))
    out = ["A"]
    if iou <= Fraction(str(p["t"])):
        out.append("B")
    assert len(a & b) == p["share"] and len(a | b) == p["union"]
    assert ", ".join(out) == p["right"] != p["other"]


ASK = {
    "en": "Box A scores higher than B. Their intersection area is {{ share }} and their union area is {{ union }}. NMS removes a box only when its IoU is above {{ t }}. Which boxes does it keep, in order?",
    "vi": "Hộp A có điểm cao hơn B. Diện tích phần giao là {{ share }}, phần hợp là {{ union }}. NMS chỉ loại một hộp khi IoU lớn hơn {{ t }}. Nó giữ các hộp nào, theo thứ tự nào?",
}
RIGHT = "{{ right }}"
WRONG = [
    ("{{ other }}", {"en":"{% if drops %}Their IoU is above the threshold, so A removes B.{% else %}Their IoU is at or below the threshold, so B stays eligible and is kept next.{% endif %}","vi":"{% if drops %}IoU vượt ngưỡng nên A loại B.{% else %}IoU không vượt ngưỡng nên sau A, NMS giữ tiếp B.{% endif %}"}),
    ("B", {"en":"NMS starts with the higher-scoring box, A, and keeps it.","vi":"NMS bắt đầu với hộp điểm cao hơn là A và giữ hộp đó."}),
]
WHY = {
    "en": "IoU is {{ share }} divided by {{ union }}. NMS keeps A first and removes B only if that ratio exceeds {{ t }}.",
    "vi": "IoU bằng {{ share }} chia {{ union }}. NMS giữ A trước và chỉ loại B khi tỉ lệ này vượt {{ t }}.",
}
HINTS = [
    {"en": "Which box does NMS take first? Then work out the IoU of the two boxes from the two areas.", "vi": "NMS lấy hộp nào trước? Sau đó tính IoU của hai hộp từ hai diện tích đã cho."},
    {"en": "The IoU is {{ share }} divided by {{ union }}. The second box goes only if this is more than {{ t }}; being equal is not enough.", "vi": "IoU bằng {{ share }} chia {{ union }}. Hộp thứ hai chỉ bị loại nếu kết quả lớn hơn {{ t }}; bằng đúng ngưỡng thì chưa bị loại."},
]
