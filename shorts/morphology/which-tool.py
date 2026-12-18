"""Opening or closing for a given flaw in a mask."""
KIND = "choice"
SECONDS = 12
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

COUNT = 6
FLAWS = [
    ("small white specks in the background", "các đốm trắng nhỏ trên nền", "opening"),
    ("small black holes inside the objects", "các lỗ đen nhỏ bên trong vật", "closing"),
    ("thin white hairs sticking out of the objects", "các sợi trắng mảnh thò ra khỏi vật", "opening"),
    ("a thin black crack through an object", "một vết nứt đen mảnh chạy qua vật", "closing"),
    ("a thin white bridge joining two objects", "một cầu trắng mảnh nối hai vật", "opening"),
    ("a line broken by short black gaps", "một đường bị đứt bởi các khe đen ngắn", "closing"),
]


def make(rng):
    en, vi, tool = FLAWS[int(rng.integers(len(FLAWS)))]
    return {"en": en, "vi": vi, "opening": tool == "opening"}


def check(p):
    # an opening only takes white away, a closing only adds it: the flaw is white exactly when opening mends it
    assert ("white" in p["en"]) == p["opening"]


OPEN, CLOSE = {"en": "opening", "vi": "phép mở (opening)"}, {"en": "closing", "vi": "phép đóng (closing)"}
ASK = {
    "en": "Your mask (white objects) has {{ en }}. Which one step removes the flaw and leaves the objects about as large as they were?",
    "vi": "Mask của bạn (vật màu trắng) có {{ vi }}. Một bước nào xoá được lỗi đó mà các vật vẫn to gần như cũ?",
}
RIGHT = {lang: "{% if opening %}" + OPEN[lang] + "{% else %}" + CLOSE[lang] + "{% endif %}" for lang in OPEN}
WRONG = [
    ({lang: "{% if opening %}" + CLOSE[lang] + "{% else %}" + OPEN[lang] + "{% endif %}" for lang in OPEN},
     {"en": "{% if opening %}A closing only adds white. This flaw is white.{% else %}An opening only takes white away. This flaw is black.{% endif %}", "vi": "{% if opening %}Phép đóng chỉ thêm trắng. Lỗi này màu trắng.{% else %}Phép mở chỉ bớt trắng. Lỗi này màu đen.{% endif %}"}),
    ({"en": "erosion", "vi": "phép co (erosion)"}, {"en": "{% if opening %}It removes the flaw, but every object shrinks too.{% else %}It takes white away, and makes this flaw larger.{% endif %}", "vi": "{% if opening %}Nó xoá được lỗi, nhưng mọi vật cũng nhỏ đi.{% else %}Nó bớt trắng, nên làm lỗi này to thêm.{% endif %}"}),
    ({"en": "dilation", "vi": "phép giãn (dilation)"}, {"en": "{% if opening %}It adds white, and makes this flaw larger.{% else %}It removes the flaw, but every object grows too.{% endif %}", "vi": "{% if opening %}Nó thêm trắng, nên làm lỗi này to thêm.{% else %}Nó xoá được lỗi, nhưng mọi vật cũng to ra.{% endif %}"}),
]
WHY = {
    "en": "{% if opening %}Opening is erosion, then dilation: thin white things vanish in the first step, and the second gives the rest its size back.{% else %}Closing is dilation, then erosion: thin black things fill up in the first step, and the second gives the objects their size back.{% endif %}",
    "vi": "{% if opening %}Phép mở là co rồi giãn: những thứ trắng mảnh biến mất ở bước đầu, bước sau trả lại kích thước cho phần còn lại.{% else %}Phép đóng là giãn rồi co: những thứ đen mảnh được lấp ở bước đầu, bước sau trả lại kích thước cho các vật.{% endif %}",
}
