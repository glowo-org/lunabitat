"""Choose two passes that grow two dots into squares."""
KIND = "choice"
SECONDS = 22
SEED = "separable-filter/two-dots-two-passes"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

from draw import bitmap

H, W = 5, 11


def make(rng):
    y1, y2 = (int(v) for v in rng.integers(1, H - 1, size=2))
    x1, x2 = int(rng.integers(1, 4)), int(rng.integers(7, 10))
    dots = [(y1, x1), (y2, x2)]
    before = [[int((y, x) in dots) for x in range(W)] for y in range(H)]
    square = bool(rng.integers(2))
    after = [[int(any((max(abs(a - y), abs(b - x)) if square else abs(a - y) + abs(b - x)) <= 1
                      for a, b in dots))
              for x in range(W)] for y in range(H)]
    return {"before": before, "after": after, "square": square}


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
    assert [np.array_equal(p["after"], image) for image in candidates] == [p["square"], not p["square"], False, False]


def figures(p, lang):
    return {"a": bitmap(p["before"], cell=16), "b": bitmap(p["after"], cell=16)}


ASK = {
    "en": "Start ![](figure:a)\n\nTarget ![](figure:b)\n\nWhich option turns the first mask into the second? Each pass takes a centred 3-pixel maximum. White is 1. Treat the outside as black.",
    "vi": "Ban đầu ![](figure:a)\n\nKết quả cần có ![](figure:b)\n\nPhương án nào biến mask đầu thành mask sau? Mỗi lượt lấy giá trị lớn nhất trong cửa sổ 3 điểm ảnh đặt tâm ở giữa. Trắng là 1. Bên ngoài ảnh là đen.",
}
SEQUENTIAL = {
    "en": "across each row, then down each column of the result",
    "vi": "theo từng hàng, rồi theo từng cột trên kết quả lượt đầu",
}
PARALLEL = {
    "en": "both directions on the original, then keep the larger value at each pixel",
    "vi": "theo hai hướng trên mask gốc, rồi lấy giá trị lớn hơn ở từng điểm",
}
RIGHT = {lang: "{% if square %}" + SEQUENTIAL[lang] + "{% else %}" + PARALLEL[lang] + "{% endif %}"
         for lang in SEQUENTIAL}
WRONG = [
    ({lang: "{% if square %}" + PARALLEL[lang] + "{% else %}" + SEQUENTIAL[lang] + "{% endif %}"
      for lang in SEQUENTIAL},
     {"en": "{% if square %}Two passes on the original give only a cross, with no diagonal pixels.{% else %}Feeding one pass into the next spreads white to the diagonal pixels too.{% endif %}",
      "vi": "{% if square %}Hai lượt cùng dùng mask gốc chỉ tạo dấu cộng, thiếu các điểm chéo.{% else %}Dùng kết quả lượt đầu cho lượt sau làm màu trắng lan cả sang các điểm chéo.{% endif %}"}),
    ({"en": "across each row twice", "vi": "theo từng hàng hai lượt"},
     {"en": "That spreads white sideways only.", "vi": "Cách đó chỉ lan màu trắng sang hai bên."}),
    ({"en": "down each column twice", "vi": "theo từng cột hai lượt"},
     {"en": "That spreads white up and down only.", "vi": "Cách đó chỉ lan màu trắng lên trên và xuống dưới."}),
]
WHY = {
    "en": "{% if square %}The row pass widens each dot to three pixels, then the column pass spreads that width over three rows. Reversing the two passes also makes the same squares.{% else %}Both passes start from the original dot, so each reaches direct neighbours along only its own axis. Taking the larger result makes a cross.{% endif %}",
    "vi": "{% if square %}Lượt theo hàng làm mỗi chấm rộng ba điểm ảnh, rồi lượt theo cột trải dải đó ra ba hàng. Đảo thứ tự hai lượt cũng cho các hình vuông như vậy.{% else %}Cả hai lượt đều bắt đầu từ chấm gốc, nên mỗi lượt chỉ lan sang điểm liền kề theo trục của nó. Lấy giá trị lớn hơn cho hình dấu cộng.{% endif %}",
}
HINTS = [
    {"en": "Look at the diagonal neighbours of one dot.", "vi": "Nhìn các điểm kề chéo của một chấm."},
]
