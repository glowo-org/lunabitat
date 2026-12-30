"""Distinguish centre spacing for align corners and half-pixel resize."""
KIND = "choice"
SECONDS = 18
SEED = "pixel-centres/corners-aligned"
COMPOSER = "GPT-6.2 Sol"

SIZES = [(5, 4), (13, 4), (10, 4), (5, 8), (8, 5), (7, 5),
         (16, 5), (4, 5), (7, 4), (10, 5)]


def make(rng):
    n, m = SIZES[int(rng.integers(len(SIZES)))]
    return {"n": n, "m": m, "corners": (n - 1) / (m - 1), "centres": n / m}


def check(p):
    from fractions import Fraction

    for method in ("corners", "centres"):
        # The correct step spans the full length on its own ruler.
        step = Fraction(p[method]).limit_denominator(10)
        gaps = p["m"] - (method == "corners")
        width = p["n"] - (method == "corners")
        assert step * gaps == width
    assert p["corners"] != p["centres"]


ASK = {
    "en": "Resize a row from {{ n }} pixels to {{ m }}. Which pair gives the spacing of neighbouring samples, in input pixels?",
    "vi": "Đổi cỡ một hàng từ {{ n }} thành {{ m }} điểm ảnh. Cặp nào cho đúng khoảng cách giữa hai vị trí lấy mẫu liền nhau, tính theo điểm ảnh vào?",
}
RIGHT = r"Align corners: $\tfrac{ {{ n-1 }} }{ {{ m-1 }} }$. Half-pixel: $\tfrac{ {{ n }} }{ {{ m }} }$."
WRONG = [
    (r"Align corners: $\tfrac{ {{ n }} }{ {{ m }} }$. Half-pixel: $\tfrac{ {{ n-1 }} }{ {{ m-1 }} }$.",
     {"en": "The two spacings are swapped. Align corners spans from centre to centre.",
      "vi": "Hai khoảng cách bị đảo chỗ. Align corners lấy độ dài từ tâm đầu đến tâm cuối."}),
    (r"Align corners: $\tfrac{ {{ n }} }{ {{ m-1 }} }$. Half-pixel: $\tfrac{ {{ n-1 }} }{ {{ m }} }$.",
     {"en": "Each fraction mixes a full row measurement with a centre-to-centre one.",
      "vi": "Mỗi phân số trộn số đo cả hàng với số đo từ tâm đầu đến tâm cuối."}),
]
RIGHT = {"en": RIGHT, "vi": RIGHT.replace("Half-pixel", "Tâm lệch nửa điểm ảnh")}
WRONG = [({"en": text, "vi": text.replace("Half-pixel", "Tâm lệch nửa điểm ảnh")}, slip) for text, slip in WRONG]

WHY = {
    "en": "Align corners spans {{ n-1 }} input pixels in {{ m-1 }} gaps. Half-pixel centres split the full width {{ n }} into {{ m }} equal pixels.",
    "vi": "Align corners chia đoạn {{ n-1 }} điểm ảnh từ tâm đầu đến tâm cuối thành {{ m-1 }} khoảng. Quy ước tâm lệch nửa điểm ảnh chia cả bề rộng {{ n }} thành {{ m }} phần bằng nhau.",
}

HINTS = [
    {"en": "Which part of the row gets divided?", "vi": "Mỗi quy ước chia đều đoạn nào của hàng?"},
]
