"""Trace NMS after reversing a stable ascending sort."""
KIND = "choice"
SECONDS = 25
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    t = int(rng.integers(3, 6))
    side = int(rng.integers(2))
    links = [t + 1, t - 1] if side == 0 else [t - 1, t + 1]
    reference = "0" if links[0] > t else "0, 2"
    reverse = "1" if links[1] > t else "1, 2"
    return {"t": t / 10, "ab": (t + 1) / 10, "ac": links[0] / 10, "bc": links[1] / 10,
            "ref": reference, "reverse": reverse, "both": ("1" if reverse == "1, 2" else "1, 2")}


def check(p):
    iou = {(0, 1): p["ab"], (0, 2): p["ac"], (1, 2): p["bc"]}
    scores = [0.9, 0.9, 0.6]
    orders = [sorted(range(3), key=lambda i: -scores[i]), sorted(range(3), key=scores.__getitem__)[::-1]]
    for order, expected in zip(orders, (p["ref"], p["reverse"])):
        kept = []
        while order:
            best, *order = order
            kept.append(best)
            order = [i for i in order if iou[tuple(sorted((best, i)))] <= p["t"]]
        assert ", ".join(map(str, kept)) == expected


ASK = {
    "en": "NMS ties should favor the smaller index. Scores: 0 and 1 tie at 0.9, 2 has 0.6. IoUs: 0–1 {{ ab }}, 0–2 {{ ac }}, 1–2 {{ bc }}. At threshold {{ t }}, what does NMS keep if it reverses a stable ascending score sort?",
    "vi": "Khi bằng điểm, NMS phải ưu tiên chỉ số nhỏ hơn. Hộp 0 và 1 cùng được 0.9, hộp 2 được 0.6. IoU: 0–1 {{ ab }}, 0–2 {{ ac }}, 1–2 {{ bc }}. Với ngưỡng {{ t }}, NMS giữ những hộp nào nếu xếp điểm tăng dần bằng sắp xếp ổn định rồi đảo thứ tự?",
}
RIGHT = "{{ reverse }}"
WRONG = [
    ("{{ ref }}", {"en": "This is the intended result. Reversing the sort also reverses the tie.", "vi": "Đây là kết quả mong muốn. Đảo thứ tự sau khi sắp xếp cũng đảo thứ tự của hai hộp bằng điểm."}),
    ("{{ both }}", {"en": "Box 1 wins the tie after reversal. Its IoU with 2, not box 0's, decides whether 2 stays.", "vi": "Sau khi đảo, hộp 1 thắng khi bằng điểm. IoU giữa hộp 1 và hộp 2 quyết định hộp 2 có được giữ hay không."}),
]
WHY = {
    "en": "Reversing puts 1 before 0, so 1 removes 0. Then box 2 is checked against box 1, giving {{ reverse }}.",
    "vi": "Đảo thứ tự đưa 1 lên trước 0, nên 1 loại 0. Sau đó hộp 2 được so với hộp 1, cho kết quả {{ reverse }}.",
}


HINTS = [
    {"en": "The order within the tie.", "vi": "Thứ tự của hai hộp bằng điểm."},
    {"en": "Which overlaps matter after the first pick?", "vi": "Sau khi chọn hộp đầu tiên, cần xét IoU nào?"},
]
