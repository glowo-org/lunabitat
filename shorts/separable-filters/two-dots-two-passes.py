"""Choose two passes that grow two dots into squares."""
KIND = "choice"
SECONDS = 22
SEED = "separable-filter/two-dots-two-passes"
COMPOSER = "GPT-6.2 Sol"

from draw import bitmap

H, W = 5, 11


def make(rng):
    y1, y2 = (int(v) for v in rng.integers(1, H - 1, size=2))
    x1, x2 = int(rng.integers(1, 4)), int(rng.integers(7, 10))
    dots = [(y1, x1), (y2, x2)]
    before = [[int((y, x) in dots) for x in range(W)] for y in range(H)]
    # In a square maximum, each white dot reaches one place in both directions.
    after = [[int(any(max(abs(a - y), abs(b - x)) <= 1 for a, b in dots))
              for x in range(W)] for y in range(H)]
    return {"before": before, "after": after}


def check(p):
    import numpy as np

    before = np.array(p["before"])

    def spread(image, axis):
        pad = [(1, 1) if i == axis else (0, 0) for i in range(2)]
        windows = np.lib.stride_tricks.sliding_window_view(np.pad(image, pad), 3, axis=axis)
        return windows.max(axis=-1)

    horizontal, vertical = spread(before, 1), spread(before, 0)
    candidates = [spread(horizontal, 0), np.maximum(horizontal, vertical),
                  spread(horizontal, 1), spread(vertical, 0)]
    assert [np.array_equal(p["after"], image) for image in candidates] == [True, False, False, False]


def figures(p, lang):
    return {"a": bitmap(p["before"], cell=16), "b": bitmap(p["after"], cell=16)}


ASK = {
    "en": "Start ![](figure:a)\n\nTarget ![](figure:b)\n\nWhich two passes of a 3-pixel maximum turn the first mask into the second? White is 1. Treat the outside as black.",
    "vi": "Ban đầu ![](figure:a)\n\nKết quả cần có ![](figure:b)\n\nHai lượt nào, mỗi lượt lấy giá trị lớn nhất của 3 điểm ảnh, biến mask đầu thành mask sau? Trắng là 1. Bên ngoài ảnh là đen.",
}
RIGHT = {"en": "across each row, then down each column of the result",
         "vi": "theo từng hàng, rồi theo từng cột của kết quả lượt đầu"}
WRONG = [
    ({"en": "across rows and down columns on the original, then take the larger result at each pixel",
      "vi": "theo hàng và theo cột trên ảnh ban đầu, rồi lấy kết quả lớn hơn tại mỗi điểm"},
     {"en": "That gives a cross at each dot. Neither pass sees the new pixels made by the other.",
      "vi": "Cách đó tạo một dấu cộng ở mỗi chấm. Không lượt nào dùng các điểm mới do lượt kia tạo ra."}),
    ({"en": "across each row twice", "vi": "theo từng hàng hai lượt"},
     {"en": "That can spread the dots sideways, but never into another row.",
      "vi": "Cách đó chỉ lan chấm sang hai bên, không lan sang hàng khác."}),
    ({"en": "down each column twice", "vi": "theo từng cột hai lượt"},
     {"en": "That can spread the dots up and down, but never into another column.",
      "vi": "Cách đó chỉ lan chấm lên xuống, không lan sang cột khác."}),
]
WHY = {
    "en": "A row pass widens each dot to three pixels. The column pass spreads that full width to three rows, giving the same result as a $3 \\times 3$ maximum.",
    "vi": "Lượt theo hàng làm mỗi chấm rộng ba điểm ảnh. Lượt theo cột lan cả dải đó ra ba hàng, cho cùng kết quả với phép lấy giá trị lớn nhất trên cửa sổ $3 \\times 3$.",
}

HINTS = [
    {"en": "How could a corner turn white?", "vi": "Làm sao một góc của ô vuông chuyển thành trắng?"},
]
