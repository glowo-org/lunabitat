"""Find which coarse samples pick up a stripe between them."""
KIND = "choice"
SECONDS = 20
SEED = "image-pyramid/which-pixels-it-stands-on"
COMPOSER = "GPT-6.2 Sol"

COUNT = 8


def make(rng):
    left = int(rng.integers(2, 12))
    stripe = 2 * left + 1
    hit = [i for i in range(left + 4) if abs(2 * i - stripe) <= 2]
    return {"stripe": stripe, "hit": hit, "left": left, "right": left + 1}


def check(p):
    import numpy as np

    stripe = np.zeros(p["stripe"] + 9)
    stripe[p["stripe"]] = 1
    kernel = np.array([1, 4, 6, 4, 1]) / 16
    small = np.convolve(stripe, kernel, mode="same")[::2]
    assert np.flatnonzero(small).tolist() == p["hit"]
    assert not stripe[::2].any()


ASK = {
    "en": "A black image has one white column at index {{ stripe }}. You halve its width by keeping even columns. With a centred 5-tap Gaussian blur available, which small columns can show a gray trace? All indices start at 0.",
    "vi": "Một ảnh đen có đúng một cột trắng tại chỉ số {{ stripe }}. Bạn giảm một nửa chiều rộng bằng cách giữ các cột chẵn. Nếu dùng bộ lọc Gauss 5 hệ số đặt tâm, những cột nào của ảnh nhỏ có thể hiện vệt xám? Chỉ số bắt đầu từ 0.",
}
RIGHT = {"en": "Blur first: columns {{ hit | join(' and ') }}.", "vi": "Làm mờ trước: cột {{ hit | join(' và ') }}."}
WRONG = [
    ({"en": "Blur afterward: columns {{ hit | join(' and ') }}.", "vi": "Làm mờ sau: cột {{ hit | join(' và ') }}."},
     {"en": "Keeping even columns first throws away the white column, so a later blur has nothing to spread.",
      "vi": "Giữ cột chẵn trước sẽ bỏ mất cột trắng. Làm mờ sau đó thì không còn gì để lan ra."}),
    ({"en": "Blur first: column {{ left }} only.", "vi": "Làm mờ trước: chỉ cột {{ left }}."},
     {"en": "The blur reaches the next even input column as well.",
      "vi": "Phép làm mờ còn lan tới cả cột chẵn kế tiếp của ảnh vào."}),
    ({"en": "Blur first: column {{ right }} only.", "vi": "Làm mờ trước: chỉ cột {{ right }}."},
     {"en": "The blur reaches the preceding even input column as well.",
      "vi": "Phép làm mờ còn lan tới cả cột chẵn liền trước của ảnh vào."}),
]
WHY = {
    "en": "The white column is between input columns {{ stripe - 1 }} and {{ stripe + 1 }}. Blurring before dropping columns gives both a positive value, carried into small columns {{ hit | join(' and ') }}.",
    "vi": "Cột trắng nằm giữa hai cột vào số {{ stripe - 1 }} và {{ stripe + 1 }}. Làm mờ trước khi bỏ cột cho cả hai giá trị dương, nên ảnh nhỏ có vệt ở cột {{ hit | join(' và ') }}.",
}

HINTS = [
    {"en": "What survives if you sample first?", "vi": "Nếu lấy mẫu trước, vạch trắng có còn không?"},
    {"en": "The blur window and the kept columns.", "vi": "Cửa sổ làm mờ và các cột được giữ lại."},
]
