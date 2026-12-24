"""Choose updates by label to avoid rereading the entire map for every box."""
KIND = "choice"
SECONDS = 15
COMPOSER = "GPT-6.2 Sol"

ASK = {
    "en": "You need boxes for 20 labels. Your code scans every pixel once for each label. Which change finds all 20 boxes in a single scan?",
    "vi": "Bạn cần tìm hộp cho 20 nhãn. Đoạn mã hiện quét hết ảnh một lần cho mỗi nhãn. Đổi thế nào để chỉ quét một lần mà tìm được cả 20 hộp?",
}
RIGHT = {"en": "At each pixel, update the bounds for its label.",
         "vi": "Tại mỗi điểm ảnh, cập nhật các biên của nhãn ở điểm đó."}
WRONG = [
    ({"en": "For each label, find its first pixel and stop.",
      "vi": "Với mỗi nhãn, tìm điểm ảnh đầu tiên rồi dừng."},
     {"en": "A later pixel of the same label may extend the box.",
      "vi": "Một điểm cùng nhãn xuất hiện sau có thể làm hộp rộng thêm."}),
    ({"en": "At each pixel with a label, update one shared box.",
      "vi": "Tại mỗi điểm ảnh có nhãn, cập nhật một hộp chung."},
     {"en": "One scan is enough for that, but the shared box surrounds all the labels together.",
      "vi": "Chỉ cần quét một lần, nhưng hộp chung đó bao lấy mọi nhãn cùng lúc."}),
]
WHY = {
    "en": "Keep 20 boxes. A pixel of label 7 updates box 7 alone, so one scan fills all 20 boxes.",
    "vi": "Giữ riêng 20 hộp. Một điểm nhãn 7 chỉ cập nhật hộp của nhãn 7, nên một lượt quét đủ để tìm cả 20 hộp.",
}
HINTS = [
    {"en": "What does each pixel already tell you?", "vi": "Mỗi điểm ảnh cho biết sẵn điều gì?"},
]
