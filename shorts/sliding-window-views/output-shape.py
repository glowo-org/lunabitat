"""Relate height and width to the two output axes."""
KIND = "choice"
SECONDS = 20
SEED = "sliding-windows/output-shape"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    k = int(rng.integers(2, 5))
    h, w = rng.choice(range(k + 1, k + 7), 2, replace=False).tolist()
    return {"h": h, "w": w, "k": k, "oh": h - k + 1, "ow": w - k + 1}


def check(p):
    import numpy as np

    image = np.zeros((p["h"], p["w"]))
    windows = np.lib.stride_tricks.sliding_window_view(image, (p["k"], p["k"]))
    shape = windows.max(axis=(-1, -2)).shape
    assert shape == (p["oh"], p["ow"])
    assert shape not in [(p["ow"], p["oh"]), image.shape, (p["h"] - p["k"], p["w"] - p["k"])]


ASK = {
    "en": "An image has {{ h }} rows and {{ w }} columns. Slide a {{ k }} × {{ k }} window one pixel at a time, keeping only windows that fit. With one maximum per window, what is the shape (rows, columns)?",
    "vi": "Ảnh có {{ h }} hàng và {{ w }} cột. Trượt cửa sổ {{ k }} × {{ k }} từng điểm ảnh, chỉ lấy cửa sổ nằm trọn trong ảnh. Mỗi cửa sổ cho một giá trị lớn nhất. Kết quả có bao nhiêu hàng và cột?",
}
RIGHT = "`({{ oh }}, {{ ow }})`"
WRONG = [
    ("`({{ ow }}, {{ oh }})`", {"en": "That puts columns first. The number of row starts gives the output height.", "vi": "Cách này đặt số cột trước. Số vị trí bắt đầu theo hàng cho chiều cao của kết quả."}),
    ("`({{ h }}, {{ w }})`", {"en": "That keeps edge positions where a window no longer fits.", "vi": "Cách này giữ cả những vị trí ở mép mà cửa sổ không còn vừa."}),
    ("`({{ h - k }}, {{ w - k }})`", {"en": "This leaves out the full window that ends right at each edge.", "vi": "Cách này bỏ sót cửa sổ nằm vừa khít đến tận mép theo mỗi chiều."}),
]
WHY = {
    "en": "The top row can be 0 through {{ h - k }} and the left column 0 through {{ w - k }}. That makes {{ oh }} row starts and {{ ow }} column starts.",
    "vi": "Hàng trên cùng có thể từ 0 đến {{ h - k }}, cột trái nhất từ 0 đến {{ w - k }}. Vậy có {{ oh }} vị trí theo hàng và {{ ow }} vị trí theo cột.",
}
HINTS = [
    {"en": "How many places can the window start?", "vi": "Cửa sổ có thể bắt đầu ở bao nhiêu chỗ?"},
    {"en": "Where is the last start that still fits?", "vi": "Chỗ bắt đầu cuối cùng còn vừa là ở đâu?"},
]
