"""Complete the slices for a 2 × 2 valid window."""
KIND = "choice"
SECONDS = 20
SEED = "sliding-windows/each-offset-once"
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    slices = ["I[:-1, :-1]", "I[:-1, 1:]", "I[1:, :-1]", "I[1:, 1:]"]
    missing = int(rng.integers(len(slices)))
    given = [part for i, part in enumerate(slices) if i != missing]
    if rng.integers(2):
        given.reverse()
    wrong = [given[0], "I[1:-1, 1:-1]", "I[:, 1:]"]
    return {"given": given, "right": slices[missing], "wrong": wrong}


def check(p):
    import numpy as np
    from numpy.lib.stride_tricks import sliding_window_view

    image = np.arange(20).reshape(4, 5)
    windows = sliding_window_view(image, (2, 2))
    expected = np.sort(windows.reshape(3, 4, 4), axis=-1)
    for option in [p["right"], *p["wrong"]]:
        slices = [eval(part, {"I": image}) for part in [*p["given"], option]]
        works = all(part.shape == (3, 4) for part in slices)
        if works:
            works = np.array_equal(np.sort(np.stack(slices, axis=-1), axis=-1), expected)
        assert works == (option == p["right"])


ASK = {
    "en": "Use 2 × 2 sliding windows with stride 1 and no padding. The code stacks `{{ given | join('`, `') }}`. Which slice completes the four values of each window?",
    "vi": "Dùng cửa sổ trượt 2 × 2, bước trượt 1, không đệm. Đoạn mã xếp chồng `{{ given | join('`, `') }}`. Thêm lát cắt nào để mỗi cửa sổ có đủ bốn giá trị?",
}
RIGHT = "`{{ right }}`"
WRONG = [
    ("`{{ wrong[0] }}`", {"en": "This repeats an offset that is already in the stack.", "vi": "Lát cắt này lặp lại một vị trí đã có trong chồng lát cắt."}),
    ("`{{ wrong[1] }}`", {"en": "Trimming both ends leaves too few values to cover all window starts.", "vi": "Cắt cả hai đầu thì còn quá ít giá trị để phủ hết các vị trí đặt cửa sổ."}),
    ("`{{ wrong[2] }}`", {"en": "Keeping every row gives one row too many for the grid of full windows.", "vi": "Giữ tất cả các hàng thì thừa một hàng so với lưới cửa sổ trọn vẹn."}),
]
WHY = {
    "en": "A slice picks the same corner from every window. The three slices already pick three different corners, and `{{ right }}` picks the last one.",
    "vi": "Mỗi lát cắt lấy cùng một góc từ mọi cửa sổ. Ba lát cắt đã lấy ba góc khác nhau, còn `{{ right }}` lấy góc còn lại.",
}


HINTS = [
    {"en": "The corners of the first window.", "vi": "Các góc của cửa sổ đầu tiên."},
]
