"""Compute the overlap and union from the corners of two boxes."""
KIND = "number"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    x, y = rng.integers(0, 4, 2).tolist()
    width = int(rng.choice([3, 5]))
    a = [x, y + 1, x + width, y + 3]
    b = [x + 1, y, x + 3, y + width]
    intersection = 2 * 2
    union = 2 * width * 2 - intersection
    return {"a": a, "b": b, "answer": intersection / union,
            "intersection": intersection, "union": union}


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
WHY = {
    "en": "The shared square is 2 by 2. Counting it once in the union gives area {{ union }}, so IoU is 4 divided by {{ union }}.",
    "vi": "Phần giao là hình vuông 2 × 2. Chỉ tính phần này một lần thì diện tích phần hợp là {{ union }}, nên IoU bằng 4 chia {{ union }}.",
}
