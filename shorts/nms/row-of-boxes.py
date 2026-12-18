"""How many boxes of a chain survive."""
KIND = "number"
SECONDS = 20
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

COUNT = 8


def make(rng):
    n = int(rng.integers(3, 12))
    return {"n": n, "answer": (n + 1) // 2, "one": 1, "iou": float(rng.choice([0.6, 0.7]))}


def check(p):
    left, kept = list(range(p["n"])), 0
    while left:
        best = left.pop(0)
        kept += 1
        left = [b for b in left if abs(b - best) != 1]
    assert kept == p["answer"]


ASK = {
    "en": "{{ n }} boxes stand in a row, scores falling from left to right. Direct neighbours have IoU {{ iou }}, all other pairs less than 0.5. NMS with threshold 0.5 keeps how many?",
    "vi": "{{ n }} hộp xếp thành hàng, điểm giảm dần từ trái sang phải. Hai hộp kề nhau có IoU {{ iou }}, mọi cặp khác dưới 0.5. NMS với ngưỡng 0.5 giữ lại bao nhiêu hộp?",
}
ANSWER = "answer"
SLIPS = [
    ("one", {"en": "The first box removes only its neighbour. The third overlaps it too little.", "vi": "Hộp đầu chỉ loại hộp kề nó. Hộp thứ ba chồng lên nó quá ít."}),
    ("n", {"en": "IoU {{ iou }} is over the threshold, so neighbours do remove each other.", "vi": "IoU {{ iou }} vượt ngưỡng, nên các hộp kề nhau có loại nhau."}),
]
WHY = {
    "en": "The first is kept and removes the second. The third is then free, is kept, and removes the fourth. Every other box stays: {{ answer }} of {{ n }}.",
    "vi": "Hộp thứ nhất được giữ và loại hộp thứ hai. Hộp thứ ba khi đó được giữ và loại hộp thứ tư. Cứ cách một hộp thì giữ một: {{ answer }} trong {{ n }}.",
}
HINTS = [
    {"en": "The first box is kept. Which of the others does it remove?", "vi": "Hộp đầu tiên được giữ. Nó loại những hộp nào trong số còn lại?"},
    {"en": "Go on along the row. A box that is already removed cannot remove its neighbour any more.", "vi": "Cứ đi tiếp dọc theo hàng. Hộp đã bị loại thì không loại được hộp kề nó nữa."},
]
