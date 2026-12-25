"""The first pixel of the next level, with reflect padding."""
KIND = "number"
SECONDS = 30
ALSO = ["boundary-handling"]
SEED = "image-pyramid/folded-at-the-border"
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"
COUNT = 10


def make(rng):
    v, c = 16 * int(rng.choice([1, 2, 3, 5, 10])), int(rng.integers(1, 3))
    weight = {1: 4, 2: 1}[c]
    return {"v": v, "c": c, "row": [v if j == c else 0 for j in range(6)], "weight": weight, "answer": 2 * weight * v // 16, "once": weight * v // 16, "centre": 6 * v // 16}


def check(p):
    import numpy as np

    padded = np.pad(np.array(p["row"], float), 2, mode="reflect")
    small = np.convolve(padded, np.array([1, 4, 6, 4, 1]) / 16, "valid")[::2]
    assert small[0] == p["answer"] and len(small) == 3


ASK = {
    "en": "One level of a pyramid, on a single row: $({{ row | join(', ') }})$. Blur it with $(1, 4, 6, 4, 1) / 16$, using reflect padding that does not repeat the edge pixel. Then keep columns 0, 2, 4. What is the **first** value of the small row?",
    "vi": "Một tầng của kim tự tháp ảnh (image pyramid), trên một hàng duy nhất: $({{ row | join(', ') }})$. Làm mờ hàng đó bằng $(1, 4, 6, 4, 1) / 16$, đệm phản chiếu không lặp điểm biên. Rồi giữ các cột 0, 2, 4. Giá trị **đầu tiên** của hàng nhỏ là bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [
    ("once", {"en": "The padding holds a mirrored {{ v }} on the left too, so it counts twice.", "vi": "Phần đệm bên trái cũng có một số {{ v }} do phản chiếu, nên nó được tính hai lần."}),
    ("centre", {"en": "The weight 6 belongs to column 0 itself. The {{ v }} is {{ c }} column{{ 's' if c > 1 }} away.", "vi": "Trọng số 6 là của chính cột 0. Số {{ v }} nằm cách đó {{ c }} cột."}),
]
WHY = {
    "en": "Around column 0, the mirror puts a second {{ v }} at the same distance on the left. Both have weight {{ weight }}: $2 \\cdot {{ weight }} \\cdot {{ v }} / 16 = {{ answer }}$.",
    "vi": "Quanh cột 0, phép phản chiếu đặt thêm một số {{ v }} ở bên trái, cách đúng bằng ấy. Cả hai đều có trọng số {{ weight }}: $2 \\cdot {{ weight }} \\cdot {{ v }} / 16 = {{ answer }}$.",
}
HINTS = [
    {"en": "What does the mirror put left of column 0?", "vi": "Phép phản chiếu đặt gì ở bên trái cột 0?"},
    {"en": "Which of the five weights meet a {{ v }}?", "vi": "Trong năm trọng số, cái nào gặp số {{ v }}?"},
]
