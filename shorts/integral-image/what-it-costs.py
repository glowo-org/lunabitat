"""How many table lookups many rectangle sums take."""
KIND = "number"
SECONDS = 15
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"


def make(rng):
    queries, side = int(rng.choice([10, 20, 50, 100, 200])), int(rng.choice([10, 20, 30, 50]))
    return {"queries": queries, "side": side, "answer": 4 * queries, "pixels": queries * side * side}


def check(p):
    corners = {(y, x) for y in (0, p["side"]) for x in (0, p["side"])}
    assert p["queries"] * len(corners) == p["answer"]


ASK = {
    "en": "The integral image is built. You need the sums of {{ queries }} windows of ${{ side }} \\times {{ side }}$ pixels. How many values do you read from the table in all?",
    "vi": "Ảnh tích phân đã có sẵn. Bạn cần tổng của {{ queries }} cửa sổ ${{ side }} \\times {{ side }}$ điểm ảnh. Tất cả phải đọc bao nhiêu giá trị từ bảng?",
}
ANSWER = "answer"
SLIPS = [
    ("pixels", {"en": "That is adding up every pixel. The table saves you from that.", "vi": "Đó là cộng từng điểm ảnh. Có bảng rồi thì không cần làm vậy."}),
    ("queries", {"en": "One sum needs four corners, not one value.", "vi": "Mỗi tổng cần bốn góc, không phải một giá trị."}),
]
WHY = {
    "en": "Four corners per window, whatever its size: $4 \\cdot {{ queries }} = {{ answer }}$. A window ten times wider costs the same.",
    "vi": "Mỗi cửa sổ cần bốn góc, dù nó to hay nhỏ: $4 \\cdot {{ queries }} = {{ answer }}$. Cửa sổ rộng gấp mười cũng tốn như vậy.",
}
HINTS = [
    {"en": "Which entries of the table does the sum of one window need? Does the size of the window matter?", "vi": "Tổng của một cửa sổ cần những phần tử nào của bảng? Cửa sổ to hay nhỏ có quan trọng không?"},
    {"en": "One window reads the table once at each of its corners.", "vi": "Mỗi cửa sổ đọc bảng một lần tại mỗi góc của nó."},
]
