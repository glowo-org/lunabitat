"""The horizontal Sobel response on a one-row image with replicate padding."""
KIND = "number"
SECONDS = 20
ALSO = ["boundary-handling"]
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    a = int(rng.integers(7, 10))
    b = a + int(rng.choice([-2, -1, 1, 2]))
    at = int(rng.integers(2))
    return {"a": a, "b": b, "at": at, "answer": 4 * (b - a),
            "only_row": 2 * (b - a), "zero": 2 * (b if at == 0 else -a)}


def check(p):
    import numpy as np

    image = np.array([[p["a"], p["b"]]])
    kernel = np.array([[-1, 0, 1], [-2, 0, 2], [-1, 0, 1]])
    for mode, key in [("edge", "answer"), ("constant", "zero")]:
        padded = np.pad(image, 1, mode=mode)
        assert np.sum(padded[:, p["at"]:p["at"] + 3] * kernel) == p[key]


ASK = {
    "en": "An image has just one row, `[{{ a }}, {{ b }}]`. What is the horizontal Sobel component $g_x$ at column {{ at }}, counting from 0? Use replicate padding and unscaled Sobel, positive to the right.",
    "vi": "Ảnh chỉ có một hàng, `[{{ a }}, {{ b }}]`. Thành phần Sobel theo chiều ngang $g_x$ tại cột {{ at }} bằng bao nhiêu? Đếm từ 0. Dùng đệm lặp biên và Sobel không chuẩn hóa, chiều dương sang phải.",
}
ANSWER = "answer"
SLIPS = [
    ("only_row", {"en": "The padding copies the row above and below, so all three Sobel rows contribute.", "vi": "Hàng duy nhất được chép lên trên và xuống dưới, nên cả ba hàng của Sobel đều góp vào kết quả."}),
    ("zero", {"en": "Replicate padding copies the nearest border pixel in every direction, even above and below a one-row image.", "vi": "Đệm lặp biên chép điểm ảnh gần nhất trên biên theo mọi hướng, kể cả phía trên và dưới ảnh một hàng."}),
]
WHY = {
    "en": "The padded window has three identical rows. In each, the right value is {{ b }} and the left value is {{ a }}, giving $4({{ b }} - {{ a }}) = {{ answer }}$.",
    "vi": "Cửa sổ sau khi đệm có ba hàng giống nhau. Mỗi hàng có giá trị bên phải là {{ b }} và bên trái là {{ a }}, nên $g_x = 4({{ b }} - {{ a }}) = {{ answer }}$.",
}

HINTS = [
    {"en": "The padded window at column {{ at }}.", "vi": "Cửa sổ sau khi đệm ở cột {{ at }}."},
    {"en": "Sobel weights above and below the middle row.", "vi": "Trọng số Sobel ở trên và dưới hàng giữa."},
]
