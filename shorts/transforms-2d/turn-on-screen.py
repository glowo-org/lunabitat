"""Which way a rotation matrix turns on a screen, where y points down."""
KIND = "choice"
SECONDS = 20
COMPOSER = "Opus 5.5"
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
    "en": r"In pixel coordinates ($x$ right, $y$ down), every point of an image goes through ${{ M | tex }}$. On the screen, the image turns…",
    "vi": r"Trong toạ độ pixel ($x$ sang phải, $y$ xuống dưới), mọi điểm của ảnh đi qua ${{ M | tex }}$. Trên màn hình, ảnh quay…",
}
CLOCK = {"en": "clockwise", "vi": "cùng chiều kim đồng hồ"}
COUNTER = {"en": "counterclockwise", "vi": "ngược chiều kim đồng hồ"}
RIGHT = {lang: "{% if clockwise %}" + CLOCK[lang] + "{% else %}" + COUNTER[lang] + "{% endif %}" for lang in CLOCK}
WRONG = [
    ({lang: "{% if clockwise %}" + COUNTER[lang] + "{% else %}" + CLOCK[lang] + "{% endif %}" for lang in CLOCK},
     {"en": "That is how it looks on graph paper. Here $y$ points down.", "vi": "Đó là chiều quay trên giấy kẻ ô. Ở đây $y$ hướng xuống."}),
    ({"en": "it does not turn, it flips", "vi": "không quay mà bị lật"}, {"en": "In a flip, one of the two columns would point the opposite way.", "vi": "Với phép lật, một trong hai cột sẽ chỉ theo chiều ngược lại."}),
]
WHY = {
    "en": "$(1, 0)$ goes to the first column, whose $y$ is {% if clockwise %}positive: down on the screen{% else %}negative: up on the screen{% endif %}. An arrow that pointed right now points {% if clockwise %}lower{% else %}higher{% endif %}.",
    "vi": "$(1, 0)$ tới cột thứ nhất, có $y$ {% if clockwise %}dương: đi xuống trên màn hình{% else %}âm: đi lên trên màn hình{% endif %}. Mũi tên đang chỉ sang phải giờ chỉ {% if clockwise %}thấp xuống{% else %}cao lên{% endif %}.",
}
