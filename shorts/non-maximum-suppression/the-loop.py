"""Choose the next comparison after the first NMS pass."""
KIND = "choice"
SECONDS = 20
SEED = "nms/the-loop"
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    a, b, c, d = rng.permutation(list("ABCD")).tolist()
    return {"a": a, "b": b, "c": c, "d": d, "scores": [a, b, c, d],
            "right": f"{c}–{d}", "wrong": [f"{b}–{c}", f"{a}–{c}", f"{b}–{d}"]}


def check(p):
    it = iter(p["scores"])
    first = next(it)
    removed = p["b"]
    left = [box for box in it if box != removed]
    visited = [(first, box) for box in p["scores"][1:]]
    visited += [(left[0], box) for box in left[1:]]
    comparison = "–".join(visited[3])
    assert comparison == p["right"] and comparison not in p["wrong"]


ASK = {
    "en": "Four boxes score from highest to lowest: {{ scores | join(', ') }}. The first NMS pass checks all pairs with {{ a }} and removes only {{ b }}. Which pair does the next pass compare?",
    "vi": "Bốn hộp có điểm từ cao xuống thấp theo thứ tự {{ scores | join(', ') }}. Lượt NMS đầu so {{ a }} với từng hộp kia và chỉ loại {{ b }}. Lượt tiếp theo so cặp nào?",
}
RIGHT = "{{ right }}"
WRONG = [
    ("{{ wrong[0] }}", {"en": "Box {{ b }} is already removed. It cannot suppress {{ c }}.", "vi": "Hộp {{ b }} đã bị loại, nên không thể loại {{ c }}."}),
    ("{{ wrong[1] }}", {"en": "This pair was checked during the first pass.", "vi": "Cặp này đã được so trong lượt đầu."}),
    ("{{ wrong[2] }}", {"en": "Box {{ b }} has a higher score than {{ d }}, but it is already gone.", "vi": "Hộp {{ b }} có điểm cao hơn {{ d }}, nhưng đã bị loại."}),
]
WHY = {
    "en": "{{ c }} now has the highest score among the remaining boxes. Keep it and test it against {{ d }}.",
    "vi": "Trong các hộp còn lại, {{ c }} có điểm cao nhất. Giữ hộp này rồi đem so với {{ d }}.",
}


HINTS = [
    {"en": "Boxes still waiting for a turn.", "vi": "Những hộp vẫn đang chờ đến lượt."},
]
