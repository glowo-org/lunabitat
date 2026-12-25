"""How many rows are left after some levels of a pyramid."""
KIND = "number"
SECONDS = 20
SEED = "image-pyramid/size-after-levels"
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"


def make(rng):
    while True:
        rows, levels = int(rng.integers(9, 121)), int(rng.integers(2, 4))
        steps, down = [rows], rows
        for _ in range(levels):
            steps.append(-(-steps[-1] // 2))
            down //= 2
        if down != steps[-1] and steps[-1] >= 3:
            return {"rows": rows, "levels": levels, "steps": steps, "answer": steps[-1], "down": down, "early": steps[-2]}


def check(p):
    column = list(range(p["rows"]))
    for _ in range(p["levels"]):
        column = column[::2]
    assert len(column) == p["answer"]


ASK = {
    "en": "Each level of a pyramid blurs the image, then keeps only rows 0, 2, 4, … and columns 0, 2, 4, …. The first image has {{ rows }} rows. How many rows are left after {{ levels }} levels?",
    "vi": "Mỗi tầng của kim tự tháp ảnh (image pyramid) làm mờ ảnh, rồi chỉ giữ các hàng 0, 2, 4, … và các cột 0, 2, 4, …. Ảnh đầu tiên có {{ rows }} hàng. Sau {{ levels }} tầng còn lại bao nhiêu hàng?",
}
ANSWER = "answer"
SLIPS = [
    ("down", {"en": "An odd number of rows rounds up: of rows 0, 1, 2 you keep two, 0 and 2.", "vi": "Số hàng lẻ thì làm tròn lên: trong các hàng 0, 1, 2, bạn giữ hai hàng, 0 và 2."}),
    ("early", {"en": "That is one level too few.", "vi": "Như vậy là thiếu một tầng."}),
]
WHY = {
    "en": "Row 0 always stays, so half of an odd number rounds up, at every level: ${{ steps | join(' \\\\to ') }}$.",
    "vi": "Hàng 0 luôn được giữ, nên một nửa của số lẻ thì làm tròn lên, ở tầng nào cũng vậy: ${{ steps | join(' \\\\to ') }}$.",
}
HINTS = [
    {"en": "Is the last row kept? Check every level.", "vi": "Hàng cuối có được giữ không? Xét ở từng tầng."},
]
