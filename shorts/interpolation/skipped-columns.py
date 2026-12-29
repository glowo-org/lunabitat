"""Find the original columns a nearest-neighbour resize never reads."""
KIND = "multi"
SECONDS = 20
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    source, target = [(4, 2), (5, 2), (5, 3), (6, 2), (6, 3), (7, 3)][int(rng.integers(6))]
    used = [((2 * i + 1) * source) // (2 * target) for i in range(target)]
    unused = sorted(set(range(source)) - set(used))
    options = unused[:2] + used[:2]
    return {"source": source, "target": target, "used": used, "unused": unused, "options": options}


def check(p):
    import numpy as np

    source, target = p["source"], p["target"]
    boundaries = np.arange(1, source) * (2 * target)
    centre_numerators = np.arange(1, 2 * target, 2) * source
    used = np.searchsorted(boundaries, centre_numerators, side="right").tolist()
    assert used == p["used"]
    assert [index not in used for index in p["options"]] == [True, True, False, False]


ASK = {
    "en": "Shrink a row from {{ source }} to {{ target }} columns by nearest neighbour with half-pixel centres. At a tie, take the pixel on the right. Which listed input columns are never read? Count from 0 and tick all.",
    "vi": "Thu một hàng từ {{ source }} xuống {{ target }} cột bằng láng giềng gần nhất theo tâm. Tâm rơi đúng ranh giới thì lấy bên phải. Trong các cột đầu vào dưới đây, cột nào không được dùng? Đếm từ 0 và chọn tất cả.",
}
RIGHT = ["{{ options[0] }}", "{{ options[1] }}"]
WRONG = [
    ("{{ options[2] }}", {"en": "The first output centre lands in this column, so the resize reads it.", "vi": "Tâm đầu ra thứ nhất rơi vào cột này, nên phép thu ảnh có đọc cột đó."}),
    ("{{ options[3] }}", {"en": "The second output centre lands in this column, so the resize reads it.", "vi": "Tâm đầu ra thứ hai rơi vào cột này, nên phép thu ảnh có đọc cột đó."}),
]
WHY = {
    "en": "The centres read columns {{ used | join(\", \") }}. The skipped columns are {{ unused | join(\", \") }}, of which {{ options[0] }} and {{ options[1] }} are listed.",
    "vi": "Các tâm đọc cột {{ used | join(\", \") }}. Các cột bị bỏ qua là {{ unused | join(\", \") }}. Trong các phương án có {{ options[0] }} và {{ options[1] }}.",
}

HINTS = [
    {"en": "Where do the {{ target }} output centres land?", "vi": "{{ target }} tâm đầu ra rơi vào đâu?"},
]
