"""Find the symmetric padding needed for an odd square kernel."""
KIND = "number"
SECONDS = 20
SEED = "border-handling/same-size-padding"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"


def make(rng):
    k = 2 * int(rng.integers(1, 9)) + 1
    return {"k": k, "answer": k // 2, "both": k - 1}


def check(p):
    import numpy as np
    from numpy.lib.stride_tricks import sliding_window_view

    image = np.zeros((32, 48))
    valid = [n for n in range(p["k"]) if sliding_window_view(np.pad(image, n), (p["k"], p["k"])).shape[:2] == image.shape]
    assert valid == [p["answer"]]


ASK = {
    "en": "{{ 'An' if k == 11 else 'A' }} {{ k }} by {{ k }} kernel slides by one pixel at a time over an image of 32 rows and 48 columns. To keep the output the same size, how many rows or columns of zero padding go on each side of the image?",
    "vi": "Kernel {{ k }} × {{ k }} trượt mỗi lần một điểm ảnh trên ảnh có 32 hàng và 48 cột. Muốn ảnh ra có cùng kích thước, cần đệm bao nhiêu hàng hoặc cột số 0 ở mỗi mép?",
}
ANSWER = "answer"
SLIPS = [
    ("both", {"en": "That is the padding of two opposite sides together. Each side gets half of it.", "vi": "Đó là tổng phần đệm của hai mép đối diện. Mỗi mép chỉ nhận một nửa."}),
]
WHY = {
    "en": "The kernel centre sits {{ answer }} position{{ 's' if answer > 1 }} from each end. Padding by that amount leaves room for a window centred on every image pixel.",
    "vi": "Tâm kernel cách mỗi đầu {{ answer }} vị trí. Đệm chừng đó thì đặt được tâm cửa sổ tại mọi điểm ảnh.",
}
HINTS = [
    {"en": "Kernel centred on an edge pixel: what sticks out?", "vi": "Đặt tâm kernel ở điểm ảnh mép: phần nào thò ra?"},
]
