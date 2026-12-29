"""The step between samples when the corner centres are aligned."""
KIND = "number"
SECONDS = 25
SEED = "pixel-centres/corners-aligned"
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

COUNT = 8
SIZES = [(5, 9), (9, 5), (9, 3), (5, 3), (3, 5), (7, 4), (4, 7), (13, 4), (11, 6), (6, 11), (3, 9), (9, 17)]


def make(rng):
    a, b = SIZES[int(rng.integers(len(SIZES)))]
    return {"n_in": a, "n_out": b, "answer": (a - 1) / (b - 1), "ratio": round(a / b, 4)}


def check(p):
    import numpy as np

    places = np.linspace(0, p["n_in"] - 1, p["n_out"])
    assert np.allclose(np.diff(places), p["answer"])


ASK = {
    "en": "A row of {{ n_in }} pixels is resized to {{ n_out }} so that the first output centre falls on the first input centre, and the last on the last (align corners). How far apart are two neighbouring output centres, in input pixels?",
    "vi": "Một hàng {{ n_in }} điểm ảnh được đổi cỡ thành {{ n_out }} sao cho tâm đầu của ảnh ra trùng với tâm đầu của ảnh vào, và tâm cuối trùng với tâm cuối (align corners). Hai tâm kề nhau của ảnh ra cách nhau bao nhiêu điểm ảnh của ảnh vào?",
}
ANSWER = "answer"
SLIPS = [("ratio", {"en": "That is the ratio of the sizes, for half-pixel centres. Here count the steps between centres.", "vi": "Đó là tỉ lệ hai kích thước, dùng cho tâm lệch nửa điểm ảnh. Ở đây hãy đếm số bước giữa các tâm."})]
WHY = {
    "en": r"From the first centre to the last it is {{ n_in - 1 }} input pixels, crossed in {{ n_out - 1 }} steps: $\tfrac{ {{ n_in - 1 }} }{ {{ n_out - 1 }} } = {{ answer | num }}$.",
    "vi": r"Từ tâm đầu tới tâm cuối là {{ n_in - 1 }} điểm ảnh của ảnh vào, đi trong {{ n_out - 1 }} bước: $\tfrac{ {{ n_in - 1 }} }{ {{ n_out - 1 }} } = {{ answer | num }}$.",
}
HINTS = [
    {"en": "First centre to last: how far in the input?", "vi": "Từ tâm đầu đến tâm cuối của ảnh vào: dài bao nhiêu?"},
    {"en": "The output cuts it into how many gaps?", "vi": "Ảnh ra chia đoạn đó thành mấy khoảng?"},
]
