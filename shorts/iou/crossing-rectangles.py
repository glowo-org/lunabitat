"""Compute the overlap and union from the corners of two boxes."""
KIND = "number"
SECONDS = 30
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    wanted = float(rng.choice([0.1, 0.2, 0.25, 0.4, 0.5]))
    while True:
        (ax, bx), (ay, by) = rng.integers(0, 5, 2).tolist(), rng.integers(0, 5, 2).tolist()
        aw, ah, bw, bh = rng.integers(1, 6, 4).tolist()
        a, b = [ax, ay, ax + aw, ay + ah], [bx, by, bx + bw, by + bh]
        x, y = [max(ax, bx), min(a[2], b[2])], [max(ay, by), min(a[3], b[3])]
        intersection = max(0, x[1] - x[0]) * max(0, y[1] - y[0])
        areas = [aw * ah, bw * bh]
        union = sum(areas) - intersection
        if max(areas) <= 12 and 0 < intersection < min(areas) and intersection / union == wanted:
            break
    return {"a": a, "b": b, "x": x, "y": y, "areas": areas, "answer": intersection / union,
            "intersection": intersection, "union": union, "twice": intersection / sum(areas)}


def check(p):
    def cells(box):
        x1, y1, x2, y2 = box
        return {(x, y) for x in range(x1, x2) for y in range(y1, y2)}

    a, b = cells(p["a"]), cells(p["b"])
    assert len(a & b) == p["intersection"]
    assert len(a | b) == p["union"]
    assert len(a & b) / len(a | b) == p["answer"]


ASK = {
    "en": "Boxes use [left, top, right, bottom] with area given by width times height. A is [{{ a | join(', ') }}], B is [{{ b | join(', ') }}]. What is their IoU?",
    "vi": "Hộp viết theo thứ tự [trái, trên, phải, dưới], diện tích bằng rộng nhân cao. A là [{{ a | join(', ') }}], B là [{{ b | join(', ') }}]. IoU bằng bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [
    ("twice", {"en": "The two areas added count the shared part twice. Take it off once for the union.", "vi": "Cộng hai diện tích thì phần giao bị tính hai lần. Phải trừ đi một lần để có phần hợp."}),
]
WHY = {
    "en": "The shared part is {{ x[1] - x[0] }} by {{ y[1] - y[0] }}, area {{ intersection }}. The union is ${{ areas[0] }} + {{ areas[1] }} - {{ intersection }} = {{ union }}$, so IoU is {{ intersection }} divided by {{ union }}.",
    "vi": "Phần giao là {{ x[1] - x[0] }} × {{ y[1] - y[0] }}, diện tích {{ intersection }}. Phần hợp là ${{ areas[0] }} + {{ areas[1] }} - {{ intersection }} = {{ union }}$, nên IoU bằng {{ intersection }} chia {{ union }}.",
}
HINTS = [
    {"en": "Start with the shared part. From which x to which x do both boxes reach? And from which y to which y?", "vi": "Bắt đầu từ phần giao. Cả hai hộp cùng phủ từ x nào đến x nào? Và từ y nào đến y nào?"},
    {"en": "They share x from {{ x[0] }} to {{ x[1] }}, and y from {{ y[0] }} to {{ y[1] }}. That gives the shared area. What is the area of each box?", "vi": "Phần giao có x từ {{ x[0] }} đến {{ x[1] }}, và y từ {{ y[0] }} đến {{ y[1] }}. Từ đó tính được diện tích phần giao. Diện tích từng hộp là bao nhiêu?"},
    {"en": "For the union, add the areas of A and B and take the shared area away once. Then divide the shared area by the union.", "vi": "Để có phần hợp, cộng diện tích A và B rồi trừ đi diện tích phần giao một lần. Sau đó lấy phần giao chia cho phần hợp."},
]
