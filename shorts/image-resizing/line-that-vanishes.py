"""How often a line one pixel wide is lost when an image is shrunk."""
KIND = "number"
SECONDS = 25
ALSO = ["interpolation"]
SEED = "nearest-interpolation/line-that-vanishes"
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"


def make(rng):
    s, n_out = int(rng.choice([3, 4, 5, 10])), int(rng.choice([10, 20, 30, 50, 100]))
    return {"s": s, "n_in": s * n_out, "n_out": n_out, "answer": s * n_out - n_out, "none": 0}


def check(p):
    lost = 0
    for c in range(p["n_in"]):  # put the white line in every column in turn
        row = [int(j == c) for j in range(p["n_in"])]
        lost += not any(row[((2 * i + 1) * p["n_in"]) // (2 * p["n_out"])] for i in range(p["n_out"]))
    assert lost == p["answer"]


ASK = {
    "en": "A black image, {{ n_in }} pixels wide, has one white column. It is shrunk to a width of {{ n_out }} by nearest neighbour. The white column can be any of the {{ n_in }}. For how many of these positions is it missing from the result?",
    "vi": "Một ảnh đen rộng {{ n_in }} điểm ảnh có đúng một cột trắng. Ảnh được thu nhỏ còn rộng {{ n_out }} theo điểm gần nhất (nearest). Cột trắng có thể nằm ở bất kỳ cột nào trong {{ n_in }} cột. Có bao nhiêu vị trí khiến nó biến mất khỏi kết quả?",
}
ANSWER = "answer"
SLIPS = [
    ("n_out", {"en": "Those are the positions where it survives: each output column reads one input column.", "vi": "Đó là số vị trí mà nó còn lại: mỗi cột ra đọc một cột vào."}),
    ("none", {"en": "An average would keep a gray trace of it. Nearest neighbour reads one column and ignores its neighbours.", "vi": "Lấy trung bình thì còn lại một vệt xám. Nearest chỉ đọc một cột và bỏ qua các cột bên cạnh."}),
]
WHY = {
    "en": "The output has {{ n_out }} columns and each copies one input column. The other ${{ n_in }} - {{ n_out }} = {{ answer }}$ are never read, so a line there is lost.",
    "vi": "Ảnh ra có {{ n_out }} cột, mỗi cột chép một cột vào. ${{ n_in }} - {{ n_out }} = {{ answer }}$ cột còn lại không bao giờ được đọc, nên đường trắng nằm ở đó sẽ mất.",
}
HINTS = [
    {"en": "Which input columns are ever read?", "vi": "Những cột vào nào được đọc đến?"},
]
