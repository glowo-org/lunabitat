"""Count IoU comparisons across the passes of greedy NMS."""
KIND = "number"
SECONDS = 25
SEED = "nms/the-loop"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    a, b, c, d = rng.permutation(list("ABCD")).tolist()
    case = int(rng.integers(4))
    links = [[a + b, a + c, b + d], [a + b, b + c, c + d],
             [b + c, c + d], [c + d]][case]
    return {"scores": [a, b, c, d], "overlap": ", ".join(links),
            "links": links, "answer": 3 + case, "after_first": case}


def check(p):
    overlap = {frozenset(pair) for pair in p["links"]}
    removed = set()
    tested = []
    for rank, box in enumerate(p["scores"]):
        if box in removed:
            continue
        for other in p["scores"][rank + 1:]:
            if other in removed:
                continue
            tested.append((box, other))
            if frozenset((box, other)) in overlap:
                removed.add(other)
    assert len(tested) == p["answer"]
    assert sum(a != p["scores"][0] for a, _ in tested) == p["after_first"]


ASK = {
    "en": "Boxes score highest to lowest as {{ scores | join(', ') }}. Only pairs {{ overlap }} exceed the overlap threshold. How many pairwise IoUs does greedy NMS compute if it skips comparisons involving boxes already removed?",
    "vi": "Các hộp có điểm giảm dần theo thứ tự {{ scores | join(', ') }}. Chỉ các cặp {{ overlap }} có IoU vượt ngưỡng. NMS tham lam tính IoU bao nhiêu lần nếu bỏ qua mọi phép so có hộp đã bị loại?",
}
ANSWER = "answer"
SLIPS = [
    ("after_first", {"en": "That leaves out the three IoU checks in the first pass.", "vi": "Cách đếm này bỏ sót ba lần tính IoU ngay ở lượt đầu."}),
]
WHY = {
    "en": "{{ scores[0] }} starts with three comparisons. Removing a box prevents it from taking part in any later pass, leaving {{ after_first }} more comparisons and {{ answer }} in total.",
    "vi": "{{ scores[0] }} được so với ba hộp kia ở lượt đầu. Hộp đã loại không tham gia các lượt sau, nên còn {{ after_first }} lần so nữa, tổng cộng {{ answer }}.",
}
HINTS = [
    {"en": "Who is left after the first pass?", "vi": "Hộp nào còn chờ xét sau lượt đầu?"},
]
