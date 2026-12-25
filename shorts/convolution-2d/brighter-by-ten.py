"""How much the output changes when every pixel gets brighter."""
KIND = "number"
SECONDS = 20
SEED = "cross-correlation/brighter-by-ten"
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

# (side weight, centre weight): the sums are 0, 2, 3 and 4
KERNELS = [(-1, 4), (1, -4), (-1, 6), (-1, 7), (1, -2), (1, -1), (-1, 8)]


def make(rng):
    side, centre = KERNELS[int(rng.integers(len(KERNELS)))]
    d = int(rng.choice([5, 10, 20]))
    total = 4 * side + centre
    return {"K": [[0, side, 0], [side, centre, side], [0, side, 0]], "d": d, "total": total, "answer": total * d, "middle": centre * d, "one": d}


def check(p):
    import numpy as np

    image, K = np.random.default_rng(5).integers(0, 100, (3, 3)), np.array(p["K"])
    assert ((image + p["d"]) * K).sum() - (image * K).sum() == p["answer"]


ASK = {
    "en": "You cross-correlate an image with $K = {{ K | tex }}$. Then you add {{ d }} to **every** pixel of the image and do it again. By how much does the output change, away from the border?",
    "vi": "Bạn tính tương quan chéo (cross-correlation) của một ảnh với $K = {{ K | tex }}$. Sau đó bạn cộng {{ d }} vào **mọi** điểm ảnh rồi tính lại. Ở xa biên ảnh, kết quả thay đổi bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [
    ("one", {"en": "That holds for a kernel whose weights add up to 1. These add up to {{ total }}.", "vi": "Điều đó đúng với kernel có tổng các trọng số bằng 1. Ở đây tổng là {{ total }}."}),
    ("middle", {"en": "That counts the centre weight only. The four neighbours got brighter too.", "vi": "Đó là chỉ tính trọng số ở tâm. Bốn điểm bên cạnh cũng sáng lên."}),
]
WHY = {
    "en": "Every weight meets {{ d }} more, so the output changes by {{ d }} times the sum of the weights: ${{ d }} \\cdot {{ total }} = {{ answer }}$.{% if total == 0 %} Such a kernel sees only differences between pixels.{% endif %}",
    "vi": "Mỗi trọng số gặp thêm {{ d }}, nên kết quả thay đổi một lượng bằng {{ d }} nhân với tổng các trọng số: ${{ d }} \\cdot {{ total }} = {{ answer }}$.{% if total == 0 %} Kernel như vậy chỉ thấy chỗ khác nhau giữa các điểm ảnh.{% endif %}",
}
HINTS = [
    {"en": "The extra {{ d }} alone: what comes out of $K$?", "vi": "Riêng phần cộng thêm {{ d }}: qua $K$ thì ra gì?"},
    {"en": "The total of all the weights, signs included.", "vi": "Tổng của mọi trọng số, tính cả dấu."},
]
