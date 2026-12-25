"""A pooled value does not give the location or count of its source pixels."""
KIND = "choice"
SECONDS = 15
SEED = "pooling/what-the-maximum-forgets"
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "Opus 5.6"

ASK = {
    "en": "A $2 \\times 2$ window gives 8 after max pooling. Can you tell where its 8s were, or how many there were?",
    "vi": "Một cửa sổ $2 \\times 2$ cho kết quả 8 sau max pooling. Từ đó có biết các ô số 8 nằm ở đâu hoặc có bao nhiêu ô như vậy không?",
}
RIGHT = {"en": "Neither the positions nor the count", "vi": "Không biết được vị trí lẫn số lượng"}
WRONG = [
    ({"en": "The positions only", "vi": "Chỉ biết vị trí"},
     {"en": "A single 8 gives the same output at any of the four positions.",
      "vi": "Một ô số 8 nằm ở vị trí nào trong bốn ô cũng cho cùng kết quả."}),
    ({"en": "The count only", "vi": "Chỉ biết số lượng"},
     {"en": "One 8 and two 8s both give the same maximum.",
      "vi": "Một ô số 8 hay hai ô số 8 đều cho cùng giá trị lớn nhất."}),
]
WHY = {
    "en": "One corner with 8 or two opposite corners with 8 both give the same maximum when the rest are smaller.",
    "vi": "Chỉ một ô góc bằng 8 hay hai ô góc đối diện cùng bằng 8 đều cho cùng kết quả nếu các ô còn lại nhỏ hơn.",
}
HINTS = [
    {"en": "Picture different windows that all give 8.", "vi": "Hình dung vài cửa sổ khác nhau cùng cho ra 8."},
]
