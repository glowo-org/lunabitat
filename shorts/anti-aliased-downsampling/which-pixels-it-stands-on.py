"""Find which coarse samples pick up a stripe between them."""
KIND = "number"
SECONDS = 20
SEED = "image-pyramid/which-pixels-it-stands-on"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

COUNT = 8


def make(rng):
    stripe = int(rng.integers(8, 22))
    radius = int(rng.choice([1, 2]))
    first = bool(rng.integers(2))
    before = sum(i % 2 == 0 for i in range(stripe - radius, stripe + radius + 1))
    after = (2 * radius + 1) if stripe % 2 == 0 else 0
    return {"stripe": stripe, "radius": radius, "taps": 2 * radius + 1, "first": first,
            "answer": before if first else after, "swapped": after if first else before}


def check(p):
    import numpy as np

    stripe = np.zeros(32)
    stripe[p["stripe"]] = 1
    weights = [1, 2, 1] if p["radius"] == 1 else [1, 4, 6, 4, 1]
    kernel = np.array(weights) / sum(weights)
    before = np.convolve(stripe, kernel, mode="same")[::2]
    after = np.convolve(stripe[::2], kernel, mode="same")
    actual, other = (before, after) if p["first"] else (after, before)
    assert np.count_nonzero(actual) == p["answer"]
    assert np.count_nonzero(other) == p["swapped"] != p["answer"]


ASK = {
    "en": "Only column {{ stripe }} is white in a 32-column black image. Halve its width by keeping even columns. Apply a centred horizontal {{ taps }}-tap Gaussian {{ 'before' if first else 'after' }} sampling. How many output columns show gray? Count columns from 0.",
    "vi": "Trong ảnh đen rộng 32 cột, chỉ cột {{ stripe }} màu trắng. Giữ các cột chẵn để giảm nửa chiều rộng. Làm mờ Gauss theo hàng bằng {{ taps }} trọng số đặt đối xứng, {{ 'trước' if first else 'sau' }} khi lấy mẫu. Có bao nhiêu cột ra màu xám? Đếm từ 0.",
}
ANSWER = "answer"
SLIPS = [
    ("swapped", {"en": "That counts the trace with blur and sampling in the opposite order.",
                 "vi": "Số đó đếm vệt xám khi đảo thứ tự làm mờ và lấy mẫu."}),
]
WHY = {
    "en": "{% if first %}The blur reaches from column {{ stripe-radius }} through {{ stripe+radius }}. The {{ answer }} even columns there survive sampling.{% elif stripe % 2 %}Column {{ stripe }} is odd and already gone when the blur runs.{% else %}Column {{ stripe }} survives sampling. The blur then spreads it across {{ taps }} columns of the small image.{% endif %}",
    "vi": "{% if first %}Vệt làm mờ kéo dài từ cột {{ stripe-radius }} đến cột {{ stripe+radius }}. Trong đoạn đó có {{ answer }} cột chẵn được giữ.{% elif stripe % 2 %}Cột {{ stripe }} là cột lẻ, đã mất trước khi làm mờ.{% else %}Cột {{ stripe }} được giữ lại. Sau đó bộ lọc lan vệt ra {{ taps }} cột của ảnh nhỏ.{% endif %}",
}
HINTS = [
    {"en": "Is the blur window on the large grid or the small one?", "vi": "Cửa sổ làm mờ nằm trên lưới ảnh lớn hay ảnh nhỏ?"},
]
