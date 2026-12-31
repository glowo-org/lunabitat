"""How many rows are left after some levels of a pyramid."""
KIND = "number"
SECONDS = 20
SEED = "image-pyramid/size-after-levels"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"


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
    "en": "Level 0 of a Gaussian pyramid has {{ rows }} rows. Sampling starts at the top left. How many rows does level {{ levels }} have?",
    "vi": "Mức 0 của kim tự tháp Gauss có {{ rows }} hàng. Lưới lấy mẫu bắt đầu từ góc trên trái. Mức {{ levels }} có bao nhiêu hàng?",
}
ANSWER = "answer"
SLIPS = [
    ("down", {"en": "An odd number of rows rounds up: of rows 0, 1, 2 you keep two, 0 and 2.", "vi": "Số hàng lẻ thì làm tròn lên: trong các hàng 0, 1, 2, bạn giữ hai hàng, 0 và 2."}),
    ("early", {"en": "That is one level too few.", "vi": "Như vậy là thiếu một mức."}),
]
WHY = {
    "en": "Row 0 always stays, so half of an odd number rounds up, at every level: ${{ steps | join(' \\\\to ') }}$.",
    "vi": "Hàng 0 luôn được giữ, nên một nửa của số lẻ thì làm tròn lên, ở mỗi mức: ${{ steps | join(' \\\\to ') }}$.",
}
HINTS = [
    {"en": "Is the last row kept? Check every level.", "vi": "Hàng cuối có được giữ không? Xét ở mỗi mức."},
]
