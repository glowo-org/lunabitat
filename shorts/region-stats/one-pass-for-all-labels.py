"""Choose updates by label to avoid rereading the entire map for every box."""
KIND = "choice"
SECONDS = 15
COMPOSER = "GPT-6.2 Sol"

ASK = {
    "en": "You need boxes for 20 labels. Your code scans every pixel once for each label. Which change lets you scan the map only once?",
    "vi": "Bạn cần tìm hộp cho 20 nhãn. Code đang quét hết ảnh một lần cho mỗi nhãn. Đổi cách làm thế nào để chỉ quét ảnh một lần?",
}
RIGHT = {"en": "At each pixel, update the bounds for its label.",
         "vi": "Tại mỗi điểm ảnh, cập nhật các biên của nhãn ở điểm đó."}
WRONG = [
    ({"en": "For each label, find its first pixel and stop.",
      "vi": "Với mỗi nhãn, tìm điểm ảnh đầu tiên rồi dừng."},
     {"en": "A later pixel of the same label may extend the box.",
      "vi": "Một điểm cùng nhãn xuất hiện sau có thể làm hộp rộng thêm."}),
    ({"en": "For each label, scan all rows, then all columns.",
      "vi": "Với mỗi nhãn, quét hết các hàng rồi quét hết các cột."},
     {"en": "This still revisits the map for each label.",
      "vi": "Cách này vẫn phải quay lại quét ảnh cho từng nhãn."}),
]
WHY = {
    "en": "Keep 20 boxes. A pixel of label 7 updates box 7 alone, so one scan fills all 20 boxes.",
    "vi": "Giữ riêng 20 hộp. Một điểm nhãn 7 chỉ cập nhật hộp của nhãn 7, nên một lượt quét đủ để tìm cả 20 hộp.",
}
HINTS = [
    {"en": "What does each pixel already tell you?", "vi": "Mỗi điểm ảnh cho biết sẵn điều gì?"},
]
