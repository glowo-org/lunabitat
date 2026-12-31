"""Read an interior resize centre from the input's left edge."""
KIND = "number"
SECONDS = 20
SEED = "pixel-centres/where-it-samples"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

SIZES = [(8, 4, 1), (8, 4, 2), (12, 4, 1), (12, 4, 2), (16, 4, 1),
         (16, 4, 2), (20, 4, 1), (20, 4, 2), (20, 5, 3), (10, 5, 2)]


def make(rng):
    n, m, i = SIZES[int(rng.integers(len(SIZES)))]
    s = n // m
    return {"n": n, "m": m, "i": i, "s": s, "answer": (i + 0.5) * s,
            "left": i * s, "right": (i + 1) * s, "index_origin": (i + 0.5) * s - 0.5}


def check(p):
    row = list(range(p["n"]))
    group = row[p["left"]:p["right"]]
    # A group's centre is the average of its outer edges.
    assert p["answer"] == (group[0] + (group[-1] + 1)) / 2


ASK = {
    "en": "Shrink a row from {{ n }} to {{ m }} pixels with half-pixel centres. How far from the input's left edge does output centre {{ i }} land, in input pixels? Output indices start at 0.",
    "vi": "Thu một hàng từ {{ n }} còn {{ m }} điểm ảnh theo quy ước tâm lệch nửa điểm ảnh. Tâm của điểm ảnh ra số {{ i }} cách mép trái ảnh vào bao xa, tính theo bề rộng một điểm ảnh vào? Chỉ số ảnh ra bắt đầu từ 0.",
}
ANSWER = "answer"
SLIPS = [
    ("left", {"en": "That is the left edge of the output pixel. Use its centre.",
              "vi": "Đó là mép trái của điểm ảnh ra. Hãy lấy tâm của nó."}),
    ("right", {"en": "That is the right edge of the output pixel. Use its centre.",
               "vi": "Đó là mép phải của điểm ảnh ra. Hãy lấy tâm của nó."}),
    ("index_origin", {"en": "That measures from the first input centre. The question measures from the edge.",
                      "vi": "Số đó đo từ tâm đầu tiên của ảnh vào. Đề hỏi khoảng cách tính từ mép."}),
]
WHY = {
    "en": "The output pixel covers {{ s }} input pixels, from {{ left }} to {{ right }} on the edge ruler. Its centre is at {{ answer | num }}.",
    "vi": "Điểm ảnh ra phủ {{ s }} điểm ảnh vào, từ {{ left }} đến {{ right }} tính từ mép. Tâm của nó nằm tại {{ answer | num }}.",
}

HINTS = [
    {"en": "The two edges of output pixel {{ i }}.", "vi": "Hai mép của điểm ảnh ra số {{ i }}."},
]
