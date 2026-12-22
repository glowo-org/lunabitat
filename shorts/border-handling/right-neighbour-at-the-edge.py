"""Follow an asymmetric kernel into zero padding."""
KIND = "number"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"
ALSO = ["cross-correlation"]


def make(rng):
    a, b = rng.choice(range(1, 6), 2, replace=False).tolist()
    c = int(rng.integers(2, 5))
    return {"a": a, "b": b, "c": c, "answer": c * b, "repeat": (c + 1) * b, "flipped": c * b + a}


def check(p):
    import numpy as np

    image = np.array([[p["a"], p["b"]]])
    kernel = [[0, 0, 0], [0, p["c"], 1], [0, 0, 0]]
    assert (np.pad(image, 1)[:, 1:] * kernel).sum() == p["answer"]
    assert p["answer"] != p["repeat"]


ASK = {
    "en": "An image has one row [{{ a }}, {{ b }}]. Cross-correlate with a 3 by 3 kernel whose middle row is [0, {{ c }}, 1] and whose other entries are zero. Use zero padding. What comes out at the rightmost pixel?",
    "vi": "Ảnh có một hàng [{{ a }}, {{ b }}]. Tính tương quan chéo với kernel 3 × 3 có hàng giữa [0, {{ c }}, 1], các phần tử khác bằng 0. Dùng đệm 0. Kết quả tại điểm ảnh ngoài cùng bên phải là bao nhiêu?",
}
ANSWER = "answer"
SLIPS = [
    ("repeat", {"en":"That repeats the edge pixel in the padding. Here the right neighbour is zero.","vi":"Cách đó lặp điểm biên vào phần đệm. Ở đây điểm bên phải có giá trị 0."}),
    ("flipped", {"en": "That puts the 1 on the left neighbour, as if the kernel were flipped. Cross-correlation does not flip it.", "vi": "Cách đó đặt hệ số 1 lên điểm bên trái, như thể kernel bị lật. Tương quan chéo không lật kernel."}),
]
WHY = {
    "en": "The centre contributes {{ c }} times {{ b }}. The weight on the right multiplies a zero from the padding.",
    "vi": "Điểm ở tâm đóng góp {{ c }} lần {{ b }}. Hệ số bên phải nhân với số 0 ở phần đệm.",
}
HINTS = [
    {"en": "Put the centre of the kernel, {{ c }}, on the pixel {{ b }}. What lies under the 1 to its right?", "vi": "Đặt tâm của kernel, hệ số {{ c }}, lên điểm ảnh {{ b }}. Hệ số 1 ở bên phải nằm trên giá trị nào?"},
    {"en": "The 1 falls outside the image, on the padding. Multiply it by the value there, then add the product at the centre.", "vi": "Hệ số 1 rơi ra ngoài ảnh, vào phần đệm. Nhân nó với giá trị ở đó, rồi cộng với tích ở tâm."},
]
