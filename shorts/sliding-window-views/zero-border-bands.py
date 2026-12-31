"""Crop and pad a diagonal shifted slice without wrapping."""
KIND = "choice"
SECONDS = 25
SEED = "shifted-slices/zero-border-bands"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    dy, dx = rng.choice([-2, -1, 1, 2], 2).tolist()
    cuts = {1: "1:", 2: "2:", -1: ":-1", -2: ":-2"}
    pads = {1: (0, 1), 2: (0, 2), -1: (1, 0), -2: (2, 0)}

    def expression(y, x, py, px):
        return f"np.pad(I[{cuts[y]}, {cuts[x]}], {(pads[py], pads[px])})"

    return {"dy": dy, "dx": dx, "right": expression(dy, dx, dy, dx),
            "wrong": [expression(-dy, -dx, -dy, -dx), expression(dy, dx, -dy, -dx),
                      expression(dy, -dx, dy, -dx)]}


def check(p):
    import numpy as np

    image = np.arange(1, 21).reshape(4, 5)
    expected = np.zeros_like(image)
    for y, x in np.ndindex(image.shape):
        yy, xx = y + p["dy"], x + p["dx"]
        if 0 <= yy < 4 and 0 <= xx < 5:
            expected[y, x] = image[yy, xx]
    for option in [p["right"], *p["wrong"]]:
        assert np.array_equal(eval(option, {"np": np, "I": image}), expected) == (option == p["right"])


ASK = {
    "en": "Shift image `I` of shape `(4, 5)` without changing its shape. At `[y, x]` read `I[y + ({{ dy }}), x + ({{ dx }})]`, or 0 if outside. Which crop and pad expression works? `np.pad` here pads with zeros.",
    "vi": "Dịch ảnh `I` kích thước `(4, 5)` mà giữ nguyên kích thước. Tại `[y, x]`, đọc `I[y + ({{ dy }}), x + ({{ dx }})]`, hoặc lấy 0 nếu ra ngoài ảnh. Biểu thức cắt và đệm nào đúng? Ở đây `np.pad` đệm bằng số 0.",
}
RIGHT = "`{{ right }}`"
WRONG = [
    ("`{{ wrong[0] }}`", {"en": "The crop and the padding shift the read in the opposite direction on both axes.", "vi": "Cách cắt và đệm này dịch vị trí đọc theo hướng ngược lại trên cả hai trục."}),
    ("`{{ wrong[1] }}`", {"en": "The crop picks the right source pixels, but the zeros go on the wrong edges.", "vi": "Lát cắt lấy đúng các điểm ảnh nguồn, nhưng các số 0 nằm ở nhầm mép."}),
    ("`{{ wrong[2] }}`", {"en": "The row shift is right, but the column shift goes the other way.", "vi": "Dịch theo hàng thì đúng, nhưng dịch theo cột lại ngược hướng."}),
]
WHY = {
    "en": "The crop keeps the in-bounds source rows and columns. The padding puts zeros where the shifted read would leave the image.",
    "vi": "Phần cắt giữ lại các hàng và cột nguồn còn nằm trong ảnh. Phần đệm đặt số 0 vào những vị trí đọc ra ngoài ảnh.",
}


HINTS = [
    {"en": "Which edge would read outside the image?", "vi": "Ở mép nào thì vị trí đọc nằm ngoài ảnh?"},
    {"en": "The source pixels that are never read.", "vi": "Những điểm ảnh nguồn không được đọc đến."},
]
