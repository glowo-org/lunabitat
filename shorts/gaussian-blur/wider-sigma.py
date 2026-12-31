"""What a larger sigma does to a normalised kernel."""
KIND = "choice"
SECONDS = 15
SEED = "gaussian-kernel/wider-sigma"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

ASK = {
    "en": "Keep a centred Gaussian kernel at the same odd size, at least $3 \\times 3$. Increase $\\sigma$ and normalise it again. What happens to its centre weight?",
    "vi": "Giữ nguyên kích thước lẻ của kernel Gauss đặt tâm ở giữa, ít nhất $3 \\times 3$. Tăng $\\sigma$ rồi chuẩn hoá lại. Hệ số ở tâm của nó thay đổi thế nào?",
}
RIGHT = {"en": "it gets smaller", "vi": "nó nhỏ đi"}
WRONG = [
    ({"en": "it stays the same", "vi": "nó giữ nguyên"}, {"en": "If you start with centre weight 1, the other weights grow with sigma, making the sum you divide by larger.", "vi": "Nếu lấy trọng số ở tâm bằng 1 trước khi chuẩn hoá, các trọng số khác tăng theo sigma, làm tổng dùng để chia lớn hơn."}),
    ({"en": "it gets larger", "vi": "nó lớn lên"}, {"en": "A wider bell is a flatter one: more weight goes to the neighbours.", "vi": "Quả chuông rộng hơn thì bẹt hơn: các điểm lân cận nhận thêm trọng số."}),
]
WHY = {
    "en": "The weights always add up to 1. With a wider bell, more of that goes to the neighbours and less to the centre. That is a stronger blur.",
    "vi": "Các hệ số luôn cộng lại bằng 1. Chuông rộng hơn thì các điểm lân cận nhận nhiều hơn và tâm nhận ít đi. Đó là mờ mạnh hơn.",
}

HINTS = [
    {"en": "What changes away from the centre?", "vi": "Các trọng số xa tâm thay đổi ra sao?"},
]
