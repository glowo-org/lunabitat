"""The input pixel that an output pixel copies."""
ALSO = ["pixel-centres"]
KIND = "number"
SECONDS = 25
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"


def make(rng):
    while True:
        a, b = int(rng.integers(3, 13)), int(rng.choice([2, 4, 5, 8, 10]))  # halves, quarters, tenths
        i = int(rng.integers(1, b))
        right, corner = ((2 * i + 1) * a) // (2 * b), (i * a) // b
        if a != b and right != corner and ((2 * i + 1) * a) % (2 * b):
            return {"n_in": a, "n_out": b, "i": i, "answer": right, "corner": corner, "x": (i + 0.5) * a / b}


def check(p):
    edges = [j / p["n_in"] for j in range(p["n_in"] + 1)]
    at = (p["i"] + 0.5) / p["n_out"]
    assert [j for j in range(p["n_in"]) if edges[j] <= at < edges[j + 1]] == [p["answer"]]


ASK = {
    "en": "Nearest-neighbour resize of a row from {{ n_in }} to {{ n_out }} pixels, with half-pixel centres. Which input pixel does output pixel {{ i }} copy? (Both count from 0.)",
    "vi": "Đổi cỡ một hàng từ {{ n_in }} thành {{ n_out }} điểm ảnh theo điểm gần nhất (nearest), với tâm lệch nửa điểm ảnh. Điểm ảnh ra số {{ i }} chép điểm ảnh vào số mấy? (Cả hai đếm từ 0.)",
}
ANSWER = "answer"
SLIPS = [("corner", {"en": "That follows the left corner of the output pixel. Follow its centre.", "vi": "Cách đó theo góc trái của điểm ảnh ra. Hãy theo tâm của nó."})]
WHY = {
    "en": r"Its centre falls at $({{ i }} + 0.5) \cdot \tfrac{ {{ n_in }} }{ {{ n_out }} } \approx {{ '%.2f' | format(x) }}$ from the left edge, which is inside pixel {{ answer }}.",
    "vi": r"Tâm của nó rơi vào vị trí $({{ i }} + 0.5) \cdot \tfrac{ {{ n_in }} }{ {{ n_out }} } \approx {{ '%.2f' | format(x) }}$ tính từ mép trái, tức là nằm trong điểm ảnh {{ answer }}.",
}
HINTS = [
    {"en": "Where does the centre of output pixel {{ i }} land?", "vi": "Tâm của điểm ảnh ra số {{ i }} rơi vào đâu?"},
    {"en": r"$(i + 0.5) \cdot \tfrac{ {{ n_in }} }{ {{ n_out }} }$ from the left edge: inside which pixel?", "vi": r"$(i + 0.5) \cdot \tfrac{ {{ n_in }} }{ {{ n_out }} }$ tính từ mép trái: nằm trong điểm ảnh nào?"},
]
