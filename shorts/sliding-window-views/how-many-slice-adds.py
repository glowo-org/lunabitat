"""Count whole-slice additions rather than individual pixel additions."""
KIND = "number"
SECONDS = 15
SEED = "shifted-slices/how-many-slice-adds"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    k = int(rng.choice([3, 5, 7, 9]))
    h, w = rng.choice(range(10, 15), 2, replace=False).tolist()
    return {"k": k, "h": h, "w": w, "answer": k ** 2, "pixels": h * w}


def check(p):
    import numpy as np

    k, h, w = p["k"], p["h"], p["w"]
    image, kernel = np.arange(h * w).reshape(h, w) % 11, np.arange(1, k * k + 1).reshape(k, k)
    pad = np.pad(image, k // 2)
    slices = [kernel[dy, dx] * pad[dy:dy + h, dx:dx + w] for dy in range(k) for dx in range(k)]
    windows = np.lib.stride_tricks.sliding_window_view(pad, (k, k))
    assert np.array_equal(sum(slices), (windows * kernel).sum((2, 3)))
    assert len(slices) == p["answer"] and len({p["answer"], k, p["pixels"]}) == 3


ASK = {
    "en": "The code filters an image of shape {{ h }} × {{ w }} with a {{ k }} × {{ k }} kernel without zeros. It does not loop over pixels: it adds up shifted slices, each as large as the image, times one weight. How many slices does it add?",
    "vi": "Đoạn mã lọc ảnh {{ h }} × {{ w }} bằng kernel {{ k }} × {{ k }} không có ô nào bằng 0. Nó không lặp qua từng điểm ảnh mà cộng các lát cắt lệch, mỗi lát cắt to bằng cả ảnh và nhân với một trọng số. Có bao nhiêu lát cắt được cộng?",
}
ANSWER = "answer"
SLIPS = [
    ("k", {"en": "That counts only one row or column of the kernel.", "vi": "Đó mới là số ô trong một hàng hoặc một cột của kernel."}),
    ("pixels", {"en": "That counts image pixels. Each addition works on a whole slice and corresponds to one kernel entry.", "vi": "Đó là số điểm ảnh. Mỗi phép cộng xử lý cả một lát cắt và ứng với một ô của kernel."}),
]
WHY = {
    "en": "Each kernel entry has its own slice, so the code adds {{ k }} × {{ k }} = {{ answer }} slices. The size of the image does not matter.",
    "vi": "Mỗi ô của kernel có một lát cắt riêng, nên đoạn mã cộng {{ k }} × {{ k }} = {{ answer }} lát cắt. Kích thước của ảnh không ảnh hưởng.",
}
HINTS = [
    {"en": "What does the loop walk over?", "vi": "Vòng lặp đi qua những gì?"},
]
