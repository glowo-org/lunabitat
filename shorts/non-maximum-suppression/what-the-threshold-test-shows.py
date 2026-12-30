"""Infer what an NMS trace reveals about an unseen overlap."""
KIND = "choice"
SECONDS = 25
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    low = int(rng.integers(2, 6))
    high = low + int(rng.integers(1, 3))
    return {"low": low / 10, "high": high / 10, "right": high / 10}


def check(p):
    for bc in [i / 10 for i in range(11)]:
        overlaps = {"AB": p["high"], "AC": p["low"], "BC": bc}
        outcomes = []
        for t in (p["low"], p["high"]):
            left, kept = list("ABC"), []
            while left:
                top, *left = left
                kept.append(top)
                left = [b for b in left if overlaps[top + b] <= t]
            outcomes.append(kept)
        assert (outcomes == [["A", "C"], ["A", "B"]]) == (bc > p["right"])


ASK = {
    "en": "Scores fall from A to B to C. At threshold {{ low }}, NMS keeps A and C. At {{ high }}, it keeps A and B. What must be true of the B–C IoU? Equality with the threshold does not remove a box.",
    "vi": "Điểm giảm dần từ A đến B rồi C. Với ngưỡng {{ low }}, NMS giữ A và C. Với ngưỡng {{ high }}, NMS giữ A và B. IoU giữa B và C chắc chắn thỏa điều kiện nào? IoU đúng bằng ngưỡng thì không làm hộp bị loại.",
}
RIGHT = "$> {{ right }}$"
WRONG = [
    ("$\\le {{ low }}$", {"en": "C survives the first run because B was removed. That gives no upper bound on their overlap.", "vi": "C sống sót ở lần đầu vì B đã bị loại. Từ đó không suy ra được giới hạn trên cho IoU của cặp này."}),
    ("$> {{ low }}$ and $\\le {{ high }}$", {"en": "With overlap at most the higher threshold, B could not remove C in the second run.", "vi": "Nếu IoU không vượt ngưỡng cao hơn, B không thể loại C ở lần chạy thứ hai."}),
]
WHY = {
    "en": "C survives the lower threshold, so A cannot remove C at the higher one. At {{ high }}, B stays and must be the box that removes C.",
    "vi": "C qua được ngưỡng thấp, nên A cũng không thể loại C ở ngưỡng cao. Tại {{ high }}, B được giữ và phải là hộp đã loại C.",
}


HINTS = [
    {"en": "Who could remove C in each run?", "vi": "Mỗi lần chạy, hộp nào có thể loại C?"},
    {"en": "Could A remove C at the higher threshold?", "vi": "Ở ngưỡng cao hơn, A có thể loại C không?"},
]
