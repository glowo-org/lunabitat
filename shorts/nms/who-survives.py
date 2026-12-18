"""Greedy NMS on three boxes, where a removed box removes nothing."""
KIND = "choice"
SECONDS = 25
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

NAMES = "ABC"


def greedy(over, t):
    """The kept boxes, best first; `over` holds the IoU of each pair (i, j), i < j."""
    kept = []
    for j in range(3):
        if all(over[(i, j)] <= t for i in kept):
            kept.append(j)
    return kept


def make(rng):
    t = float(rng.choice([0.4, 0.5, 0.6]))
    while True:
        near = lambda: round(float(rng.choice([t + 0.1, t + 0.2, t - 0.1, t - 0.2, 0.1])), 1)  # noqa: E731
        over = {(0, 1): near(), (0, 2): near(), (1, 2): near()}
        gaps = sorted(1 - v for v in over.values())
        if gaps[2] > gaps[0] + gaps[1] + 1e-9:  # 1 - IoU is a distance: no three boxes have these numbers
            continue
        kept = greedy(over, t)
        chain = over[(0, 1)] > t and over[(1, 2)] > t >= over[(0, 2)]
        if not (chain or rng.random() < 0.25):
            continue
        others = [s for s in ([0], [0, 1], [0, 2], [0, 1, 2]) if s != kept]
        slips = []
        for s in others:
            x = next(j for j in (1, 2) if (j in s) != (j in kept))
            if x in s:  # kept by mistake
                i = next(i for i in kept if over[tuple(sorted((i, x)))] > t)
                slips.append((f"{NAMES[x]} overlaps the kept box {NAMES[i]} by {over[(i, x)]}, more than {t}, so it goes.",
                              f"{NAMES[x]} chồng lên hộp đã giữ {NAMES[i]} tới {over[(i, x)]}, hơn {t}, nên nó bị bỏ."))
            else:
                gone = next((i for i in range(x) if i not in kept and over[(i, x)] > t), None)
                slips.append((f"No kept box overlaps {NAMES[x]} by more than {t}." + (f" {NAMES[gone]} does, but it is gone already." if gone is not None else ""),
                              f"Không hộp nào đã giữ chồng lên {NAMES[x]} quá {t}." + (f" {NAMES[gone]} thì có, nhưng nó đã bị bỏ rồi." if gone is not None else "")))
        say = lambda s: ", ".join(NAMES[i] for i in s)  # noqa: E731
        return {"t": t, "ab": over[(0, 1)], "ac": over[(0, 2)], "bc": over[(1, 2)], "right": say(kept), "wrong": [say(s) for s in others],
                "slip_en": [a for a, _ in slips], "slip_vi": [b for _, b in slips], "b_gone": 1 not in kept, "chain": chain}


def check(p):
    # the textbook loop: take the best left, remove what overlaps it too much
    iou = {"AB": p["ab"], "AC": p["ac"], "BC": p["bc"]}
    left, kept = list("ABC"), []
    while left:
        best = left.pop(0)
        kept.append(best)
        left = [b for b in left if iou[best + b] <= p["t"]]
    assert ", ".join(kept) == p["right"] and p["right"] not in p["wrong"]


ASK = {
    "en": "Scores: A 0.9, B 0.8, C 0.7. IoU: A–B {{ ab }}, A–C {{ ac }}, B–C {{ bc }}. Which boxes does NMS with threshold {{ t }} keep?",
    "vi": "Điểm: A 0.9, B 0.8, C 0.7. IoU: A–B {{ ab }}, A–C {{ ac }}, B–C {{ bc }}. NMS với ngưỡng {{ t }} giữ lại những hộp nào?",
}
RIGHT = "{{ right }}"
WRONG = [("{{ wrong[%d] }}" % k, {"en": "{{ slip_en[%d] }}" % k, "vi": "{{ slip_vi[%d] }}" % k}) for k in range(3)]
WHY = {
    "en": "A is kept first. {% if b_gone %}It removes B, and a removed box removes nothing: C only has to clear A.{% else %}B overlaps A, but not over the threshold, so it stays. C has to clear both.{% endif %}",
    "vi": "A được giữ trước. {% if b_gone %}Nó loại B, và hộp đã bị loại thì không loại được ai: C chỉ cần không chồng quá nhiều lên A.{% else %}B chồng lên A nhưng không quá ngưỡng, nên ở lại. C phải không chồng quá nhiều lên cả hai.{% endif %}",
}
HINTS = [
    {"en": "Go in the order of the scores. A is kept. Does A remove B?", "vi": "Đi theo thứ tự điểm số. A được giữ. A có loại B không?"},
    {"en": "Now C. Compare it only with the boxes that were kept: a box that is already removed removes nothing.", "vi": "Giờ tới C. Chỉ so nó với các hộp đã được giữ: hộp đã bị loại thì không loại được ai."},
]
