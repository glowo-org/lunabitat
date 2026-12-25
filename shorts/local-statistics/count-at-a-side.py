"""Count the real pixels of a clipped window along a side."""
KIND = "number"
SECONDS = 20
SEED = "border-handling/count-at-a-side"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    r = int(rng.integers(1, 7))
    return {"k": 2 * r + 1, "answer": (r + 1) * (2 * r + 1),
            "whole": (2 * r + 1) ** 2, "below": r * (2 * r + 1)}


def check(p):
    k = p["k"]
    r = (k - 1) // 2
    image = {(y, x) for y in range(k + 2) for x in range(k + 2)}
    window = {(y, x) for y in range(-r, r + 1) for x in range(1, k + 1)}
    assert len(window & image) == p["answer"]


ASK = {
    "en": "{{ 'An' if k == 11 else 'A' }} {{ k }} by {{ k }} window is centred on a pixel in the top row. It sticks out of the image only at the top. How many of its positions are inside the image?",
    "vi": "Cửa sổ {{ k }} × {{ k }} có tâm ở một điểm ảnh trên hàng đầu và chỉ thò ra ngoài ảnh ở phía trên. Có bao nhiêu vị trí trong cửa sổ nằm trong ảnh?",
}
ANSWER = "answer"
SLIPS = [
    ("whole", {"en": "That is the whole window. Its rows above the centre row are outside the image.", "vi": "Đó là cả cửa sổ. Các hàng phía trên hàng giữa nằm ngoài ảnh."}),
    ("below", {"en": "That leaves out the centre row, which lies on the top row of the image.", "vi": "Như vậy là bỏ sót hàng giữa, hàng nằm đúng trên hàng đầu của ảnh."}),
]
WHY = {
    "en": "The centre row and every row below it still fit. Each of those rows keeps all {{ k }} columns.",
    "vi": "Hàng giữa và các hàng phía dưới vẫn nằm trong ảnh. Mỗi hàng đó giữ đủ {{ k }} cột.",
}
HINTS = [
    {"en": "Which rows of the window stick out?", "vi": "Những hàng nào của cửa sổ thò ra ngoài?"},
    {"en": "And the row through the centre: inside or outside?", "vi": "Còn hàng đi qua tâm: nằm trong hay ngoài ảnh?"},
]
