"""Which changes to a blur in two passes change its result."""
KIND = "multi"
SECONDS = 30
SEED = "separable-filter/what-changes-the-blur"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

ASK = {
    "en": "A Gaussian blur, the same in both directions, runs as two 1D passes: along the rows, then along the columns of that result. Use exact arithmetic and the same zero padding at the image edges. Which of these can give a **different** image? Tick all.",
    "vi": "Một phép làm mờ Gauss, như nhau theo cả hai hướng, chạy thành hai lượt 1D: theo hàng, rồi theo cột trên kết quả đó. Tính chính xác và dùng cùng quy ước đệm 0 ở biên ảnh. Cách làm nào dưới đây có thể cho ra ảnh **khác**? Chọn tất cả.",
}
RIGHT = [
    {"en": "running both passes along the rows", "vi": "chạy cả hai lượt theo hàng"},
    {"en": "discarding the first pass and using only the column blur", "vi": "bỏ kết quả lượt đầu và chỉ làm mờ ảnh gốc theo cột"},
]
WRONG = [
    ({"en": "doing the columns first, then the rows", "vi": "làm theo cột trước, rồi mới theo hàng"},
     {"en": "Columns first: each pixel still meets the same products of weights, so the order does not matter.", "vi": "Theo cột trước: mỗi điểm ảnh vẫn nhân với đúng các tích trọng số đó, nên thứ tự không quan trọng."}),
    ({"en": "one pass with the 2D kernel, column weights times row weights", "vi": "một lượt với kernel 2D, bằng cột trọng số nhân hàng trọng số"},
     {"en": "Each 2D weight is the product of the two 1D weights at that offset.", "vi": "Mỗi trọng số 2D là tích của hai trọng số 1D tại độ lệch tương ứng."}),
    ({"en": "blur the rows, transpose, blur the rows, transpose back", "vi": "làm mờ theo hàng, chuyển vị, làm mờ theo hàng, chuyển vị lại"},
     {"en": "Transposing: the rows of the transposed image are the old columns, so both directions get their pass.", "vi": "Chuyển vị: hàng của ảnh chuyển vị chính là cột cũ, nên hướng nào cũng được làm mờ một lượt."}),
]
WHY = {
    "en": "Each direction needs one pass, and the second must build on the first. Both passes along the rows never mix pixels of different rows; a second pass on the original loses the first.",
    "vi": "Mỗi hướng cần một lượt, và lượt sau phải làm tiếp trên kết quả của lượt đầu. Chạy cả hai lượt theo hàng thì các hàng không bao giờ trộn vào nhau; quay lại ảnh gốc thì lượt đầu mất tác dụng.",
}

HINTS = [
    {"en": "Which axis does each pass reach?", "vi": "Mỗi lượt làm mờ theo trục nào?"},
    {"en": "Which result does the second pass use?", "vi": "Lượt sau dùng kết quả nào?"},
]
