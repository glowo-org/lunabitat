"""Find the symmetric padding needed for an odd square kernel."""
KIND = "number"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    k = int(rng.choice([3, 5, 7, 9]))
    h = int(rng.integers(3, 9))
    return {"k": k, "h": h, "answer": k // 2}


def check(p):
    import numpy as np
    from numpy.lib.stride_tricks import sliding_window_view

    image = np.zeros((p["h"], 4))
    valid = [n for n in range(p["k"]) if 2 * n + min(image.shape) >= p["k"]
             and sliding_window_view(np.pad(image, n), (p["k"], p["k"])).shape[:2] == image.shape]
    assert valid == [p["answer"]]


ASK = {
    "en": "On an image of {{ h }} rows and 4 columns, a {{ k }} by {{ k }} kernel slides by one pixel. To keep the output the same size, how many rows or columns of zero padding go on each side of the image?",
    "vi": "Nhân lọc {{ k }} × {{ k }} trượt mỗi lần một điểm ảnh trên ảnh {{ h }} × 4. Muốn ảnh ra có cùng kích thước, cần đệm bao nhiêu hàng hoặc cột số 0 ở mỗi mép?",
}
ANSWER = "answer"
WHY = {
    "en": "The kernel centre sits {{ answer }} positions from each end. Padding by that amount leaves room for a window centred on every image pixel.",
    "vi": "Tâm nhân lọc cách mỗi đầu {{ answer }} vị trí. Đệm chừng đó thì đặt được tâm cửa sổ tại mọi điểm ảnh.",
}
HINTS = [
    {"en": "The size of the image does not matter. Put the centre of the kernel on an edge pixel: how far does the kernel stick out?", "vi": "Kích thước ảnh không quan trọng. Đặt tâm nhân lọc lên một điểm ảnh ở mép: nhân thò ra ngoài bao xa?"},
    {"en": "Of the {{ k }} positions across the kernel, one is the centre. The others are split equally between its two sides.", "vi": "Trong {{ k }} vị trí theo một chiều của nhân, một vị trí là tâm. Các vị trí còn lại chia đều cho hai phía."},
]
