"""Find when two independently reduced grids line up after a crop."""
KIND = "choice"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"


def make(rng):
    levels = int(rng.choice([2, 3]))
    spacing = 2**levels
    right = spacing * int(rng.integers(1, 4))
    return {"levels": levels, "spacing": spacing, "right": right,
            "half": right - spacing // 2, "odd": right + 1}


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
    "en": "Build two Gaussian pyramids: one from a wide image, one from that image cropped on the left. Both start counting columns at 0 in their own image. After {{ levels }} reductions, which crop start makes the two centre grids line up?",
    "vi": "Dựng hai kim tự tháp Gauss, từ ảnh rộng và từ chính ảnh đó sau khi cắt bớt bên trái. Mỗi ảnh đếm cột từ 0. Sau {{ levels }} lần giảm, bắt đầu cắt lấy từ cột nào của ảnh gốc để hai lưới tâm trùng nhau?",
}
RIGHT = {"en": "Original column {{ right }}", "vi": "Cột {{ right }} của ảnh gốc"}
WRONG = [
    ({"en": "Original column {{ half }}", "vi": "Cột {{ half }} của ảnh gốc"},
     {"en": "This starts halfway between two centres of the final whole-image grid.", "vi": "Vị trí này nằm giữa hai tâm của lưới cuối cùng trên ảnh nguyên."}),
    ({"en": "Original column {{ odd }}", "vi": "Cột {{ odd }} của ảnh gốc"},
     {"en": "The crop starts in an odd original column, which is already off the whole-image grid after one reduction.", "vi": "Ảnh cắt bắt đầu ở một cột lẻ của ảnh gốc, vốn đã lệch khỏi lưới của ảnh nguyên sau lần giảm đầu."}),
]
WHY = {
    "en": "The whole-image centres are {{ spacing }} original columns apart, starting at 0. The crop keeps its own first centre, so the grids align when it starts at a multiple of {{ spacing }}.",
    "vi": "Các tâm của ảnh nguyên cách nhau {{ spacing }} cột ban đầu, kể từ cột 0. Ảnh cắt giữ tâm đầu tiên của nó, nên hai lưới trùng khi cột bắt đầu là bội của {{ spacing }}.",
}

HINTS = [
    {"en": "The spacing of the final centres.", "vi": "Khoảng cách giữa các tâm sau lần giảm cuối."},
    {"en": "Where is the crop's column 0 on the original grid?", "vi": "Cột 0 của ảnh cắt nằm ở đâu trên lưới ban đầu?"},
]
