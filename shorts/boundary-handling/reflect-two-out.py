"""Read the second value beyond an edge with reflect-101."""
KIND = "number"
SECONDS = 20
SEED = "border-handling/reflect-two-out"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    row = rng.choice(range(1, 10), 4, replace=False).tolist()
    side = int(rng.integers(2))
    return {"row": row, "left": side == 0, "answer": row[2] if side == 0 else row[-3],
            "near": row[1] if side == 0 else row[-2], "edge": row[0] if side == 0 else row[-1]}


def check(p):
    import numpy as np

    padded = np.pad(p["row"], 2, mode="reflect")
    assert padded[0 if p["left"] else -1] == p["answer"]


ASK = {
    "en": "A row is [{{ row | join(', ') }}]. With reflect padding, which does not repeat the edge pixel, what value goes two positions outside the {{ 'left' if left else 'right' }} edge?",
    "vi": "Một hàng có các giá trị [{{ row | join(', ') }}]. Đệm phản chiếu không lặp điểm biên. Vị trí thứ hai ngoài mép {{ 'trái' if left else 'phải' }} nhận giá trị nào?",
}
ANSWER = "answer"
SLIPS = [
    ("near", {"en": "That value goes one position outside. Reflect starts with the pixel next to the edge pixel, not with the edge pixel itself.", "vi": "Giá trị đó nằm ở vị trí thứ nhất ngoài mép. Đệm phản chiếu bắt đầu từ điểm ảnh kề điểm biên, không phải từ chính điểm biên."}),
    ("edge", {"en": "That is replicate padding, which copies the edge pixel to every position outside.", "vi": "Đó là đệm lặp biên, chép điểm biên ra mọi vị trí bên ngoài."}),
]
WHY = {
    "en": "The first position outside takes the value of the pixel next to the edge pixel. The second takes the value one pixel further in.",
    "vi": "Vị trí thứ nhất ngoài mép lấy giá trị của điểm ảnh kề điểm biên, ở phía trong ảnh. Vị trí thứ hai lấy giá trị của điểm ảnh tiếp theo vào phía trong.",
}
HINTS = [
    {"en": "A mirror standing on the edge pixel.", "vi": "Một tấm gương đặt đúng tại điểm ảnh biên."},
]
