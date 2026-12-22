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
