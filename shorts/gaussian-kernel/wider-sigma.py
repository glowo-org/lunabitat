"""What a larger sigma does to a normalised kernel."""
KIND = "choice"
SECONDS = 15
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

ASK = {
    "en": "You make $\\sigma$ larger and normalise again. What happens to the centre weight of the kernel?",
    "vi": "Bạn tăng $\\sigma$ rồi chuẩn hoá lại. Hệ số ở tâm của kernel thay đổi thế nào?",
}
RIGHT = {"en": "it gets smaller", "vi": "nó nhỏ đi"}
WRONG = [
    ({"en": "it stays the same", "vi": "nó giữ nguyên"}, {"en": "Before normalising it does stay 1. But the other weights grow, and so does the sum you divide by.", "vi": "Trước khi chuẩn hoá thì đúng là nó vẫn bằng 1. Nhưng các hệ số khác lớn lên, và tổng mà bạn chia cũng vậy."}),
    ({"en": "it gets larger", "vi": "nó lớn lên"}, {"en": "A wider bell is a flatter one: the weight spreads out to the neighbours.", "vi": "Quả chuông rộng hơn thì bẹt hơn: trọng lượng dàn ra các điểm lân cận."}),
]
WHY = {
    "en": "The weights always add up to 1. With a wider bell, more of that goes to the neighbours and less to the centre. That is a stronger blur.",
    "vi": "Các hệ số luôn cộng lại bằng 1. Chuông rộng hơn thì các điểm lân cận nhận nhiều hơn và tâm nhận ít đi. Đó là mờ mạnh hơn.",
}
HINTS = [
    {"en": "The weights must still add up to 1.", "vi": "Các hệ số vẫn phải cộng lại bằng 1."},
    {"en": "A wider bell gives more to the neighbours. Where does that come from?", "vi": "Chuông rộng hơn thì các điểm lân cận được nhiều hơn. Phần đó lấy từ đâu ra?"},
]
