"""Find the accumulator axis length for aligned slices at non-unit stride."""
KIND = "number"
SECONDS = 20
SEED = "shifted-slices/how-many-slice-adds"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    side = int(rng.choice([3, 4]))
    stride = int(rng.choice([2, 3]))
    h, w = rng.choice([9, 11, 13, 14], 2, replace=False).tolist()
    axis = int(rng.integers(2))
    dim = (h, w)[axis]
    return {"side": side, "s": stride, "h": h, "w": w, "axis": axis,
            "last": dim - side, "answer": (dim - side) // stride + 1,
            "unit": dim - side + 1, "forgot_first": (dim - side) // stride}


def check(p):
    import numpy as np
    from numpy.lib.stride_tricks import sliding_window_view

    image = np.arange(p["h"] * p["w"]).reshape(p["h"], p["w"])
    s, k = p["s"], p["side"]
    view = sliding_window_view(image, (k, k))
    totals = view[::s, ::s].sum(axis=(-2, -1))
    assert (totals.shape[p["axis"]], view.shape[p["axis"]]) == (p["answer"], p["unit"])
    assert len(range(s, p["last"] + 1, s)) == p["forgot_first"]


ASK = {
    "en": "Sum each full {{ side }} × {{ side }} window of a {{ h }}-row, {{ w }}-column image with stride {{ s }}. Each offset adds one shifted slice to the accumulator `acc`. How many {{ 'rows' if axis == 0 else 'columns' }} does `acc` need?",
    "vi": "Tính tổng từng cửa sổ {{ side }} × {{ side }} nằm trọn trong ảnh {{ h }} hàng, {{ w }} cột, với bước trượt {{ s }}. Mỗi vị trí trong cửa sổ góp một lát cắt vào `acc`. `acc` cần bao nhiêu {{ 'hàng' if axis == 0 else 'cột' }}?",
}
ANSWER = "answer"
SLIPS = [
    ("unit", {"en": "That counts starts at stride 1.", "vi": "Đó là số vị trí bắt đầu với bước trượt 1."}),
    ("forgot_first", {"en": "Count the window starting at 0 too.", "vi": "Tính cả cửa sổ bắt đầu ở chỉ số 0."}),
]
WHY = {
    "en": "Starts on that axis go from 0 in steps of {{ s }}, up to {{ last }}. There are {{ answer }} such starts, with one accumulator slot per start.",
    "vi": "Trên trục đó, cửa sổ bắt đầu ở chỉ số 0 rồi dịch từng bước {{ s }}, không vượt quá {{ last }}. Có {{ answer }} vị trí bắt đầu, mỗi vị trí ứng với một ô trong mảng cộng dồn.",
}
HINTS = [
    {"en": "The last start that still fits.", "vi": "Vị trí bắt đầu xa nhất mà cửa sổ vẫn nằm trọn."},
]
