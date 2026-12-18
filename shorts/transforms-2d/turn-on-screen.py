"""Which way a rotation matrix turns on a screen, where y points down."""
KIND = "choice"
SECONDS = 20
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"
COUNT = 8


def make(rng):
    s = int(rng.choice([-1, 1]))
    sign = lambda v, up: v if up else "-" + v  # noqa: E731
    c, d = [("0", "1"), ("0.6", "0.8"), ("0.8", "0.6"), ("0.28", "0.96")][int(rng.integers(4))]
    M = [[c, sign(d, s < 0)], [sign(d, s > 0), c]]
    return {"M": M, "clockwise": s > 0}


def check(p):
    # (1, 0) goes to the first column; with y down, a positive y is lower on the screen: clockwise
    assert (float(p["M"][1][0]) > 0) == p["clockwise"]


ASK = {
    "en": r"In pixel coordinates ($x$ right, $y$ down), every point of an image goes through ${{ M | tex }}$. On the screen, the image…",
    "vi": r"Trong toạ độ điểm ảnh ($x$ sang phải, $y$ xuống dưới), mọi điểm của ảnh đi qua ${{ M | tex }}$. Trên màn hình, ảnh…",
}
CLOCK = {"en": "turns clockwise", "vi": "quay cùng chiều kim đồng hồ"}
COUNTER = {"en": "turns counterclockwise", "vi": "quay ngược chiều kim đồng hồ"}
RIGHT = {lang: "{% if clockwise %}" + CLOCK[lang] + "{% else %}" + COUNTER[lang] + "{% endif %}" for lang in CLOCK}
WRONG = [
    ({lang: "{% if clockwise %}" + COUNTER[lang] + "{% else %}" + CLOCK[lang] + "{% endif %}" for lang in CLOCK},
     {"en": "That is how it looks on graph paper. Here $y$ points down.", "vi": "Đó là chiều quay trên giấy kẻ ô. Ở đây $y$ hướng xuống."}),
    ({"en": "flips, without turning", "vi": "bị lật, không quay"}, {"en": "In a flip, one of the two columns would point the opposite way.", "vi": "Với phép lật, một trong hai cột sẽ chỉ theo chiều ngược lại."}),
]
WHY = {
    "en": "$(1, 0)$ goes to the first column, whose $y$ is {% if clockwise %}positive: down on the screen{% else %}negative: up on the screen{% endif %}. From right towards {% if clockwise %}down is clockwise{% else %}up is counterclockwise{% endif %}.",
    "vi": "$(1, 0)$ tới cột thứ nhất, có $y$ {% if clockwise %}dương: đi xuống trên màn hình{% else %}âm: đi lên trên màn hình{% endif %}. Từ bên phải {% if clockwise %}đi xuống là cùng chiều{% else %}đi lên là ngược chiều{% endif %} kim đồng hồ.",
}
HINTS = [
    {"en": "Follow the arrow that points right, $(1, 0)$. It lands on the first column.", "vi": "Theo dõi mũi tên chỉ sang phải, $(1, 0)$. Nó rơi vào cột thứ nhất."},
    {"en": "On the screen, a positive $y$ is further down.", "vi": "Trên màn hình, $y$ dương là đi xuống."},
]
