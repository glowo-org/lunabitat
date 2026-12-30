"""Size the running sum for shifted slices over valid strided windows."""
KIND = "choice"
SECONDS = 25
SEED = "shifted-slices/how-many-slice-adds"
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    s = int(rng.integers(2, 4))
    h, w = rng.choice([6, 8, 10], 2, replace=False).tolist()
    k = 3
    shape = ((h - k) // s + 1, (w - k) // s + 1)
    return {"h": h, "w": w, "s": s, "shape": shape,
            "unit": (h - k + 1, w - k + 1), "taps": (k, k, *shape)}


def check(p):
    import numpy as np
    from numpy.lib.stride_tricks import sliding_window_view

    image = np.arange(p["h"] * p["w"]).reshape(p["h"], p["w"])
    windows = sliding_window_view(image, (3, 3))[::p["s"], ::p["s"]]
    expected = windows.sum(axis=(2, 3))
    assert p["shape"] == list(expected.shape)
    assert all(p[name] != list(expected.shape) for name in ("unit", "taps"))

    h, w = p["shape"]
    s = p["s"]
    acc = np.zeros(p["shape"], dtype=int)
    for y, x in np.ndindex(3, 3):
        acc += image[y:y + s * h:s, x:x + s * w:s]
    assert np.array_equal(acc, expected)


ASK = {
    "en": "Sum each full 3 × 3 window of a {{ h }} × {{ w }} image with stride {{ s }}. The loop adds one slice to `acc` for each offset inside the window. What shape should `acc` have to hold the sums?",
    "vi": "Tính tổng cho từng cửa sổ 3 × 3 nằm trọn trong ảnh {{ h }} × {{ w }}, với bước trượt {{ s }}. Đoạn mã lặp qua các vị trí bên trong cửa sổ, mỗi lượt cộng một lát cắt vào `acc`. `acc` cần có kích thước nào để khi vòng lặp kết thúc, nó chính là kết quả?",
}
RIGHT = "`({{ shape | join(', ') }})`"
WRONG = [
    ("`({{ unit | join(', ') }})`", {"en": "This gives each start a slot as if the stride were 1.", "vi": "Cách này dành một ô cho mỗi vị trí bắt đầu như khi bước trượt bằng 1."}),
    ("`({{ taps | join(', ') }})`", {"en": "This saves a separate slice for every position inside a window. A running sum combines them as it goes.", "vi": "Cách này dành một lát cắt riêng cho từng vị trí trong cửa sổ. Mảng tổng gộp chúng ngay sau mỗi lượt."}),
    ("`({{ h }}, {{ w }})`", {"en": "This gives each input pixel a slot even where no window starts.", "vi": "Cách này dành một ô cho mỗi điểm ảnh đầu vào, kể cả chỗ không có cửa sổ bắt đầu."}),
]
WHY = {
    "en": "At each offset the slice has one value per window start. The full windows at stride {{ s }} give a grid of shape `({{ shape | join(', ') }})`, so the sum has that shape too.",
    "vi": "Ở mỗi vị trí trong cửa sổ, lát cắt có một giá trị cho mỗi cửa sổ. Với bước trượt {{ s }}, các cửa sổ trọn vẹn tạo thành lưới `({{ shape | join(', ') }})`, nên mảng tổng cũng có kích thước đó.",
}


HINTS = [
    {"en": "What does one entry of `acc` hold?", "vi": "Mỗi ô của `acc` chứa gì?"},
    {"en": "Window starts at stride {{ s }}.", "vi": "Các vị trí đặt cửa sổ với bước trượt {{ s }}."},
]
