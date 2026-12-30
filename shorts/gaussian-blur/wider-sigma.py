"""What a larger sigma does to a normalised kernel."""
KIND = "choice"
SECONDS = 15
SEED = "gaussian-kernel/wider-sigma"
COMPOSER = "GPT-6.2 Sol"

ASK = {
    "en": "Keep a Gaussian kernel at the same size, at least $3 \\times 3$. Increase $\\sigma$ and normalise it again. What happens to its centre weight?",
    "vi": "Giữ nguyên kích thước kernel Gauss, ít nhất $3 \\times 3$. Tăng $\\sigma$ rồi chuẩn hoá lại. Hệ số ở tâm của nó thay đổi thế nào?",
}
RIGHT = {"en": "it gets smaller", "vi": "nó nhỏ đi"}
WRONG = [
    ({"en": "it stays the same", "vi": "nó giữ nguyên"}, {"en": "Before normalising it does stay 1. But the other weights grow, and so does the sum you divide by.", "vi": "Trước khi chuẩn hoá thì đúng là nó vẫn bằng 1. Nhưng các hệ số khác lớn lên, và tổng mà bạn chia cũng vậy."}),
    ({"en": "it gets larger", "vi": "nó lớn lên"}, {"en": "A wider bell is a flatter one: more weight goes to the neighbours.", "vi": "Quả chuông rộng hơn thì bẹt hơn: các điểm lân cận nhận thêm trọng số."}),
]
WHY = {
    "en": "The weights always add up to 1. With a wider bell, more of that goes to the neighbours and less to the centre. That is a stronger blur.",
    "vi": "Các hệ số luôn cộng lại bằng 1. Chuông rộng hơn thì các điểm lân cận nhận nhiều hơn và tâm nhận ít đi. Đó là mờ mạnh hơn.",
}

HINTS = [
    {"en": "A wider bell with the same total weight.", "vi": "Chuông rộng hơn, tổng các hệ số vẫn như cũ."},
]
