"""The farthest contributing input column after several pyramid reductions."""
KIND = "number"
SECONDS = 25
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


def make(rng):
    levels = int(rng.choice([2, 3]))
    centre = int(rng.choice([3, 4, 5])) * 2**levels
    reach = 2 * sum(2**i for i in range(levels))
    return {"levels": levels, "centre": centre, "reach": reach, "answer": centre + reach,
            "once": centre + 2, "same_grid": centre + 2 * levels}


def check(p):
    # Trace the source indices backwards from the final column, expanding the
    # set by each 5-tap window, whose weights are all positive.
    level = p["levels"]
    columns = {p["centre"] // 2**level}
    for _ in range(level):
        columns = {j for col in columns for j in range(2 * col - 2, 2 * col + 3)}
    assert max(columns) == p["answer"]


ASK = {
    "en": "After {{ levels }} Gaussian pyramid reductions, an output pixel is centred on input column {{ centre }}, far from the border. Each blur reaches two columns to either side on the grid it blurs. What is the rightmost input column that contributes?",
    "vi": "Sau {{ levels }} lần giảm của kim tự tháp Gauss, tâm một điểm ảnh trùng với cột {{ centre }} của ảnh gốc, xa biên. Mỗi lần làm mờ lấy thêm hai cột mỗi bên tâm trên lưới đang được làm mờ. Cột nào xa nhất về bên phải trong ảnh gốc còn góp vào kết quả?",
}
ANSWER = "answer"
SLIPS = [
    ("once", {"en": "That is the reach of only one blur on the original grid.", "vi": "Kết quả đó chỉ tính một lần làm mờ trên lưới ban đầu."}),
    ("same_grid", {"en": "Later blurs cover two columns on a coarser grid, so those columns are farther apart on the original grid.", "vi": "Các lần làm mờ sau vươn hai cột trên lưới thưa hơn, nên tính theo lưới ban đầu thì khoảng cách xa hơn."}),
]
WHY = {
    "en": "The rightward reach grows by 2 and 4{% if levels == 3 %} and 8{% endif %} original columns at the successive levels. Add {{ reach }} to {{ centre }} to get {{ answer }}.",
    "vi": "Qua mỗi lần làm mờ, tầm với sang phải tăng thêm lần lượt 2 và 4{% if levels == 3 %} rồi 8{% endif %} cột ban đầu. Cộng {{ reach }} vào {{ centre }}, được {{ answer }}.",
}

HINTS = [
    {"en": "Column spacing on each blur's grid.", "vi": "Khoảng cách giữa các cột trên lưới của mỗi lần làm mờ."},
]
