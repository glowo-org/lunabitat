"""Trace NMS after reversing a stable ascending sort."""
KIND = "choice"
SECONDS = 25
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    t = int(rng.integers(3, 6))
    early, late = rng.permutation([0, 1]).tolist()
    links = [t - 1, t + 1]
    if rng.integers(2):
        links.reverse()
    reverse_two = links[late] <= t
    reverse = f"{late}, 2" if reverse_two else str(late)
    ref = f"{early}, 2" if links[early] <= t else str(early)
    return {"t": t / 10, "ab": (t + 1) / 10, "ac": links[0] / 10, "bc": links[1] / 10,
            "early": early, "late": late, "ref": ref, "reverse": reverse,
            "other": str(late) if reverse_two else f"{late}, 2"}


def check(p):
    iou = {(0, 1): p["ab"], (0, 2): p["ac"], (1, 2): p["bc"]}
    scores = [0.9, 0.9, 0.6]
    initial = [p["early"], p["late"], 2]
    orders = [sorted(initial, key=lambda i: -scores[i]), sorted(initial, key=scores.__getitem__)[::-1]]
    for order, expected in zip(orders, (p["ref"], p["reverse"])):
        kept = []
        while order:
            best, *order = order
            kept.append(best)
            order = [i for i in order if iou[tuple(sorted((best, i)))] <= p["t"]]
        assert ", ".join(map(str, kept)) == expected


ASK = {
    "en": "Boxes enter as {{ early }}, {{ late }}, 2, with scores 0.9, 0.9, 0.6. IoUs: 0–1 {{ ab }}, 0–2 {{ ac }}, 1–2 {{ bc }}. NMS reverses a stable ascending score sort to get its processing order. Which boxes survive threshold {{ t }}?",
    "vi": "Các hộp vào theo thứ tự {{ early }}, {{ late }}, 2, với điểm lần lượt là 0.9, 0.9, 0.6. IoU: 0–1 {{ ab }}, 0–2 {{ ac }}, 1–2 {{ bc }}. NMS sắp xếp ổn định theo điểm tăng dần rồi duyệt ngược. Với ngưỡng {{ t }}, hộp nào được giữ?",
}
RIGHT = "{{ reverse }}"
WRONG = [
    ("{{ ref }}", {"en": "This keeps the original order of the tied boxes. Reversing the sort also reverses the tie.", "vi": "Cách này giữ nguyên thứ tự của hai hộp bằng điểm. Bước đảo thứ tự cũng đảo chỗ hai hộp đó."}),
    ("{{ other }}", {"en": "Box {{ late }} wins the tie after reversal. Its IoU with box 2 decides whether 2 stays.", "vi": "Sau khi đảo, hộp {{ late }} đứng đầu trong hai hộp bằng điểm. IoU với hộp {{ late }} quyết định hộp 2 có được giữ hay không."}),
]
WHY = {
    "en": "Reversing puts {{ late }} before {{ early }}, so {{ late }} removes {{ early }}. Then box 2 is checked against {{ late }}, giving {{ reverse }}.",
    "vi": "Đảo thứ tự đưa {{ late }} lên trước {{ early }}, nên {{ late }} loại {{ early }}. Sau đó hộp 2 được so với {{ late }}, cho kết quả {{ reverse }}.",
}


HINTS = [
    {"en": "The order within the tie.", "vi": "Thứ tự của hai hộp bằng điểm."},
    {"en": "Which overlaps matter after the first pick?", "vi": "Sau khi chọn hộp đầu tiên, cần xét IoU nào?"},
]
