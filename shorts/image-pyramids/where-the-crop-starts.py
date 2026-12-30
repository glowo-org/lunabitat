"""Find when two independently reduced grids line up after a crop."""
KIND = "choice"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    levels = int(rng.choice([2, 3]))
    spacing = 2**levels
    right = spacing * int(rng.integers(1, 4))
    return {"levels": levels, "spacing": spacing, "right": right,
            "half": right + spacing // 2 * int(rng.choice([-1, 1])),
            "odd": right + int(rng.choice([-3, -1, 1, 3]))}


def check(p):
    def reduce_columns(columns):
        for _ in range(p["levels"]):
            columns = columns[::2]
        return columns

    image = range(80)
    original = set(reduce_columns(image))
    hits = [bool(original.intersection(reduce_columns(image[p[key]:]))) for key in ("right", "half", "odd")]
    assert hits == [True, False, False]


ASK = {
    "en": "Cut off some columns from the left of a wide image. Number each image’s columns from 0. After {{ levels }} Gaussian pyramid reductions, which listed crop start makes the two grids of pixel centres line up?",
    "vi": "Bỏ vài cột bên trái của một ảnh rộng. Đánh số cột từ 0 ở mỗi ảnh. Sau {{ levels }} lần giảm theo kim tự tháp Gauss, ảnh cắt phải bắt đầu ở cột nào dưới đây để tâm điểm ảnh trên hai lưới trùng nhau?",
}
RIGHT = {"en": "Original column {{ right }}", "vi": "Cột {{ right }} của ảnh gốc"}
WRONG = [
    ({"en": "Original column {{ half }}", "vi": "Cột {{ half }} của ảnh gốc"},
     {"en": "This starts halfway between two centres of the final whole-image grid.", "vi": "Vị trí này nằm giữa hai tâm của lưới cuối cùng trên ảnh nguyên."}),
    ({"en": "Original column {{ odd }}", "vi": "Cột {{ odd }} của ảnh gốc"},
     {"en": "The crop starts in an odd original column, which is already off the whole-image grid after one reduction.", "vi": "Ảnh cắt bắt đầu ở một cột lẻ của ảnh gốc, vốn đã lệch khỏi lưới của ảnh nguyên sau lần giảm đầu."}),
]
WHY = {
    "en": "The whole-image centres start at 0 and are {{ spacing }} original columns apart. Any valid crop start divisible by {{ spacing }} aligns. Of the options, only column {{ right }} does.",
    "vi": "Các tâm của ảnh nguyên bắt đầu ở cột 0 và cách nhau {{ spacing }} cột gốc. Vị trí bắt đầu hợp lệ nào là bội của {{ spacing }} cũng cho các tâm trùng nhau. Trong các phương án, chỉ cột {{ right }} thoả điều đó.",
}

HINTS = [
    {"en": "The spacing of the final centres.", "vi": "Khoảng cách giữa các tâm sau lần giảm cuối."},
    {"en": "Where is the crop's column 0 on the original grid?", "vi": "Cột 0 của ảnh cắt nằm ở đâu trên lưới ban đầu?"},
]
