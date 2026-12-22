"""Count the real pixels of a clipped window along a side."""
KIND = "number"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    r = int(rng.integers(1, 7))
    return {"k": 2 * r + 1, "answer": (r + 1) * (2 * r + 1)}


def check(p):
    k = p["k"]
    r = (k - 1) // 2
    image = {(y, x) for y in range(k + 2) for x in range(k + 2)}
    window = {(y, x) for y in range(-r, r + 1) for x in range(1, k + 1)}
    assert len(window & image) == p["answer"]


ASK = {
    "en": "A {{ k }} by {{ k }} window is centred on a pixel in the top row. It reaches only the top edge. How many window positions are inside the image?",
    "vi": "Cửa sổ {{ k }} × {{ k }} có tâm ở một điểm ảnh trên hàng đầu. Cửa sổ chỉ chạm mép trên. Có bao nhiêu vị trí của cửa sổ nằm trong ảnh?",
}
ANSWER = "answer"
WHY = {
    "en": "The centre row and every row below it still fit. Each of those rows keeps all {{ k }} columns.",
    "vi": "Hàng giữa và các hàng phía dưới vẫn nằm trong ảnh. Mỗi hàng đó giữ đủ {{ k }} cột.",
}
HINTS = [
    {"en": "No column of the window is cut off. Which of its rows fall outside the image?", "vi": "Không cột nào của cửa sổ bị cắt. Những hàng nào của cửa sổ rơi ra ngoài ảnh?"},
    {"en": "The window has {{ k // 2 }} row{{ 's' if k > 3 }} above its centre row and {{ k // 2 }} below. Count the rows that stay, the centre row too, then multiply by the {{ k }} columns.", "vi": "Cửa sổ có {{ k // 2 }} hàng phía trên hàng giữa và {{ k // 2 }} hàng phía dưới. Đếm các hàng còn trong ảnh, kể cả hàng giữa, rồi nhân với {{ k }} cột."},
]
