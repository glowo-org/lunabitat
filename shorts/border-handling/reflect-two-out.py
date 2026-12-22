"""Read the second value beyond an edge with reflect-101."""
KIND = "number"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    row = rng.choice(range(1, 10), 4, replace=False).tolist()
    side = int(rng.integers(2))
    return {"row": row, "left": side == 0, "answer": row[2] if side == 0 else row[-3]}


def check(p):
    import numpy as np

    padded = np.pad(p["row"], 2, mode="reflect")
    assert padded[0 if p["left"] else -1] == p["answer"]


ASK = {
    "en": "A row is [{{ row | join(', ') }}]. With reflect padding that skips the edge pixel, what value goes two positions outside the {{ 'left' if left else 'right' }} edge?",
    "vi": "Một hàng có các giá trị [{{ row | join(', ') }}]. Đệm phản chiếu không lặp điểm biên. Vị trí thứ hai ngoài mép {{ 'trái' if left else 'phải' }} nhận giá trị nào?",
}
ANSWER = "answer"
WHY = {
    "en": "The first outside value mirrors the first pixel in from the edge. The second mirrors the next pixel in.",
    "vi": "Vị trí đầu tiên ngoài mép lấy giá trị của điểm ảnh ngay sau điểm biên. Vị trí thứ hai lấy giá trị của điểm ảnh kế tiếp.",
}
HINTS = [
    {"en": "Imagine a mirror standing on the edge pixel, {{ row[0] if left else row[3] }}. Which pixel do you see at each step outside?", "vi": "Tưởng tượng một tấm gương đặt đúng tại điểm biên, {{ row[0] if left else row[3] }}. Mỗi bước ra ngoài, bạn thấy điểm ảnh nào?"},
    {"en": "The first position outside shows {{ row[1] if left else row[2] }}. For the second, go one more pixel into the row.", "vi": "Vị trí thứ nhất ngoài mép nhận giá trị {{ row[1] if left else row[2] }}. Với vị trí thứ hai, đi thêm một điểm ảnh vào trong hàng."},
]
