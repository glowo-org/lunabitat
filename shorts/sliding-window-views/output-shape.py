"""Identify the window-grid and within-window axes of a view."""
KIND = "choice"
SECONDS = 20
SEED = "sliding-windows/output-shape"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    k = int(rng.integers(2, 4))
    h, w = rng.choice(range(k + 2, k + 6), 2, replace=False).tolist()
    oh, ow = h - k + 1, w - k + 1
    return {"h": h, "w": w, "k": k, "shape": (oh, ow, k, k),
            "front": (k, k, oh, ow), "flat": (oh, ow, k * k), "same": (h, w, k, k)}


def check(p):
    import numpy as np
    from numpy.lib.stride_tricks import sliding_window_view

    view = sliding_window_view(np.zeros((p["h"], p["w"])), (p["k"], p["k"]))
    assert list(view.shape) == p["shape"]
    assert list(view.shape) not in (p["front"], p["flat"], p["same"])


ASK = {
    "en": "The NumPy image `I` has shape `({{ h }}, {{ w }})`. What shape does `sliding_window_view(I, ({{ k }}, {{ k }}))` return?",
    "vi": "Ảnh NumPy `I` có kích thước `({{ h }}, {{ w }})`. Mảng do `sliding_window_view(I, ({{ k }}, {{ k }}))` trả về có kích thước nào?",
}
RIGHT = "`({{ shape | join(', ') }})`"
WRONG = [
    ("`({{ front | join(', ') }})`", {"en": "This puts the axes inside a window first. The view puts the window positions first.", "vi": "Cách này đặt các trục bên trong cửa sổ lên đầu. Mảng trả về đặt các trục chỉ vị trí cửa sổ lên trước."}),
    ("`({{ flat | join(', ') }})`", {"en": "This flattens each window into a list. The view keeps its rows and columns separate.", "vi": "Cách này dàn mỗi cửa sổ thành một danh sách. Mảng trả về giữ riêng trục hàng và trục cột của cửa sổ."}),
    ("`({{ same | join(', ') }})`", {"en": "This includes starts at which a window would run outside the image.", "vi": "Cách này tính cả những vị trí bắt đầu khiến cửa sổ tràn ra ngoài ảnh."}),
]
WHY = {
    "en": "The first two axes locate a window that fits. The last two give the row and column inside that window, so the shape is `{{ shape }}`.",
    "vi": "Hai trục đầu xác định vị trí của cửa sổ nằm trọn trong ảnh. Hai trục cuối xác định hàng và cột bên trong cửa sổ, nên kích thước là `{{ shape }}`.",
}


HINTS = [
    {"en": "Window positions and pixels inside each window.", "vi": "Vị trí cửa sổ và điểm ảnh bên trong."},
    {"en": "Where can the last full window start?", "vi": "Cửa sổ trọn vẹn cuối cùng bắt đầu ở đâu?"},
]
