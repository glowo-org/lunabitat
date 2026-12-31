"""Infer what an NMS trace reveals about an unseen overlap."""
KIND = "choice"
SECONDS = 25
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    low = int(rng.integers(2, 6))
    high = low + int(rng.integers(1, 3))
    ask_bc = bool(rng.integers(2))
    return {"low": low / 10, "high": high / 10, "ask_bc": ask_bc,
            "pair": "B–C" if ask_bc else "A–B"}


def check(p):
    from itertools import product

    def run(threshold, overlaps):
        kept, left = [], list("ABC")
        while left:
            current, *left = left
            kept.append(current)
            left = [b for b in left if overlaps[current + b] <= threshold]
        return kept

    values = [i / 10 for i in range(11)]
    allowed = set()
    for ab, ac, bc in product(values, repeat=3):
        overlaps = {"AB": ab, "AC": ac, "BC": bc}
        if run(p["low"], overlaps) == ["A", "C"] and run(p["high"], overlaps) == ["A", "B"]:
            allowed.add(bc if p["ask_bc"] else ab)
    expected = {v for v in values if (v > p["high"] if p["ask_bc"] else p["low"] < v <= p["high"])}
    assert allowed == expected


ASK = {
    "en": "Boxes A, B, C have scores in decreasing order. At threshold {{ low }}, NMS keeps A and C. At {{ high }}, it keeps A and B. What must be true of the {{ pair }} IoU? Equality with the threshold does not remove a box.",
    "vi": "Ba hộp A, B, C có điểm theo thứ tự giảm dần. Với ngưỡng {{ low }}, NMS giữ A và C. Với ngưỡng {{ high }}, NMS giữ A và B. IoU của cặp {{ pair }} chắc chắn thỏa điều kiện nào? IoU đúng bằng ngưỡng thì không làm hộp bị loại.",
}
INTERVAL = {
    "en": "$> {{ low }}$ and $\\le {{ high }}$",
    "vi": "$> {{ low }}$ và $\\le {{ high }}$",
}
RIGHT = {lang: "{% if ask_bc %}$> {{ high }}${% else %}" + interval + "{% endif %}"
         for lang, interval in INTERVAL.items()}
WRONG = [
    ("$\\le {{ low }}$", {"en": "{% if ask_bc %}B is absent in the first run, so C surviving does not constrain B–C there.{% else %}A removes B at the lower threshold, so their overlap exceeds it.{% endif %}",
                        "vi": "{% if ask_bc %}B đã bị loại ở lần đầu, nên việc C được giữ ở lần đó không cho biết gì về IoU của cặp B–C.{% else %}A loại B ở ngưỡng thấp, nên IoU của cặp này vượt ngưỡng đó.{% endif %}"}),
    ({lang: "{% if ask_bc %}" + interval + "{% else %}$> {{ high }}${% endif %}"
      for lang, interval in INTERVAL.items()},
     {"en": "{% if ask_bc %}With overlap at most the higher threshold, B could not remove C in the second run.{% else %}B survives at the higher threshold, so A–B cannot exceed it.{% endif %}",
      "vi": "{% if ask_bc %}Nếu IoU không vượt ngưỡng cao hơn, B không thể loại C ở lần chạy thứ hai.{% else %}B được giữ ở ngưỡng cao, nên IoU của cặp A–B không thể vượt ngưỡng đó.{% endif %}"}),
]
WHY = {
    "en": "{% if ask_bc %}C survives A at the lower threshold, so A cannot remove C at the higher one. Then B stays and removes C, so B–C exceeds {{ high }}.{% else %}A goes first in both runs. B goes from removed to kept, so A–B exceeds {{ low }} and is at most {{ high }}.{% endif %}",
    "vi": "{% if ask_bc %}C qua được lượt so với A ở ngưỡng thấp, nên A cũng không thể loại C ở ngưỡng cao. Lúc đó B được giữ và loại C, nên IoU của cặp B–C vượt {{ high }}.{% else %}A được xét đầu tiên ở cả hai lần. B bị loại ở lần đầu rồi được giữ ở lần sau, nên IoU của cặp A–B lớn hơn {{ low }} và không vượt {{ high }}.{% endif %}",
}
HINTS = [
    {"en": "Who might remove {{ 'C' if ask_bc else 'B' }} in each run?", "vi": "Ở mỗi lần chạy, hộp nào có thể loại {{ 'C' if ask_bc else 'B' }}?"},
]
