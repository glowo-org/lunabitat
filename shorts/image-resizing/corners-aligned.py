"""Distinguish centre spacing for align corners and half-pixel resize."""
KIND = "number"
SECONDS = 18
SEED = "pixel-centres/corners-aligned"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

COUNT = 10
SIZES = [(3, 2, True), (4, 2, True), (4, 3, True), (7, 4, True), (10, 5, True),
         (3, 2, False), (7, 2, False), (6, 4, False), (9, 4, False), (5, 4, False),
         (9, 5, True), (6, 2, False)]


def make(rng):
    n, m, aligned = SIZES[int(rng.integers(len(SIZES)))]
    corners, half = (n - 1) / (m - 1), n / m
    return {"n": n, "m": m, "aligned": aligned,
            "answer": corners if aligned else half, "other": half if aligned else corners}


def check(p):
    import numpy as np

    n, m = p["n"], p["m"]
    if p["aligned"]:
        samples = np.linspace(0, n - 1, m)
    else:
        edges = np.linspace(-0.5, n - 0.5, m + 1)
        samples = (edges[:-1] + edges[1:]) / 2
    assert np.allclose(np.diff(samples), p["answer"])
    assert not np.isclose(p["other"], p["answer"])


ASK = {
    "en": "Resize a row from {{ n }} pixels to {{ m }} using {{ 'align corners' if aligned else 'half-pixel centres' }}. How far apart are neighbouring sample positions, in input pixels?",
    "vi": "Đổi cỡ một hàng từ {{ n }} thành {{ m }} điểm ảnh theo quy ước {{ 'align corners' if aligned else 'tâm lệch nửa điểm ảnh' }}. Hai vị trí lấy mẫu liền nhau cách nhau bao nhiêu, tính theo bề rộng điểm ảnh vào?",
}
ANSWER = "answer"
SLIPS = [
    ("other", {"en": "That uses {{ 'half-pixel spacing' if aligned else 'align-corners spacing' }}.",
               "vi": "Số đó dùng khoảng cách theo quy ước {{ 'tâm lệch nửa điểm ảnh' if aligned else 'align corners' }}."}),
]
WHY = {
    "en": "{% if aligned %}The first and last centres span {{ n-1 }} input pixels in {{ m-1 }} equal gaps.{% else %}The whole width of {{ n }} input pixels is split into {{ m }} equal output pixels.{% endif %} The step is {{ answer | num }}.",
    "vi": "{% if aligned %}Từ tâm đầu đến tâm cuối dài {{ n-1 }} điểm ảnh vào, chia thành {{ m-1 }} khoảng bằng nhau.{% else %}Cả hàng rộng {{ n }} điểm ảnh vào, chia thành {{ m }} điểm ảnh ra bằng nhau.{% endif %} Bước lấy mẫu là {{ answer | num }}.",
}
HINTS = [
    {"en": "Which stretch of the row gets divided?", "vi": "Quy ước này chia đều đoạn nào của hàng?"},
]
