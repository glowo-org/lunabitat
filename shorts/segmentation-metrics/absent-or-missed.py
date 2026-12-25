"""Tell an absent class from a missed class with the same zero on the diagonal."""
KIND = "multi"
SECONDS = 20
SEED = "confusion-matrix/absent-or-missed"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"
ALSO = ["confusion-matrix"]

ASK = {
    "en": "A true and a predicted label map give the confusion matrix $M = {{ [[4, 0, 0], [2, 0, 0], [0, 0, 0]] | tex }}$. Rows are the true classes A, B, C, columns the predicted ones. A class in neither map gets IoU 1. Which scores are right? Tick all.",
    "vi": "So bản đồ nhãn thật với bản đồ dự đoán được ma trận nhầm lẫn $M = {{ [[4, 0, 0], [2, 0, 0], [0, 0, 0]] | tex }}$. Hàng là lớp thật A, B, C, cột là lớp dự đoán theo cùng thứ tự. Lớp vắng ở cả hai bản đồ có IoU bằng 1. Những giá trị IoU nào đúng? Chọn tất cả.",
}
RIGHT = ["$\\mathrm{IoU}_B = 0$", "$\\mathrm{IoU}_C = 1$"]
WRONG = [
    ("$\\mathrm{IoU}_B = 1$", {"en": "B is missing only from the predictions. Its true row contains two pixels.",
                             "vi": "B chỉ vắng trong dự đoán. Hàng nhãn thật của B có hai điểm ảnh."}),
    ("$\\mathrm{IoU}_C = 0$", {"en": "C has no true or predicted pixels, so the stated missing-class rule applies.",
                             "vi": "C không có điểm ảnh thật hay dự đoán, nên áp dụng quy ước cho lớp vắng mặt."}),
]
WHY = {
    "en": "B has zero matches among two true pixels, so its IoU is $0/2 = 0$. C has zero pixels in both maps and gets 1.",
    "vi": "B có hai điểm ảnh thật, không điểm nào được đoán đúng, nên IoU là $0/2 = 0$. C vắng ở cả hai bản đồ nên nhận 1.",
}
HINTS = [
    {"en": "For B and C: look at row and column.", "vi": "Lớp B và C: xem cả hàng lẫn cột."},
    {"en": "No hits: is the union empty too?", "vi": "Không đoán đúng điểm nào: phần hợp có rỗng không?"},
]
