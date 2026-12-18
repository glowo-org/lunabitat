"""What NMS depends on, and what it does not."""
KIND = "multi"
SECONDS = 25
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

ASK = {
    "en": "All scores are different. Which of these can change which boxes NMS keeps? Tick all.",
    "vi": "Mọi điểm số đều khác nhau. Việc nào có thể làm thay đổi các hộp mà NMS giữ lại? Chọn tất cả.",
}
RIGHT = [
    {"en": "swapping the scores of two overlapping boxes", "vi": "đổi điểm của hai hộp chồng nhau"},
    {"en": "lowering the IoU threshold", "vi": "hạ ngưỡng IoU"},
]
WRONG = [
    ({"en": "listing the boxes in another order", "vi": "liệt kê các hộp theo thứ tự khác"}, {"en": "The order of the list: NMS sorts by score first.", "vi": "Thứ tự liệt kê: NMS xếp theo điểm trước đã."}),
    ({"en": "halving every score", "vi": "chia đôi mọi điểm số"}, {"en": "Halving the scores: only their order counts, and it stays.", "vi": "Chia đôi điểm: chỉ thứ tự của chúng là quan trọng, và nó không đổi."}),
    ({"en": "moving all boxes 10 pixels to the right", "vi": "dịch mọi hộp sang phải 10 điểm ảnh"}, {"en": "Moving everything together leaves every IoU as it was.", "vi": "Dịch tất cả cùng nhau thì mọi IoU vẫn như cũ."}),
]
WHY = {
    "en": "NMS sees two things only: the order of the scores, and which pairs overlap by more than the threshold.",
    "vi": "NMS chỉ nhìn hai thứ: thứ tự của các điểm số, và những cặp nào chồng nhau quá ngưỡng.",
}
HINTS = [
    {"en": "What does NMS use the scores for? And what does it use the positions of the boxes for?", "vi": "NMS dùng các điểm số để làm gì? Và nó dùng vị trí của các hộp để làm gì?"},
    {"en": "Scores only decide who comes first. Positions only decide which pairs have an IoU above the threshold. Check each change against these two.", "vi": "Điểm số chỉ quyết định hộp nào đứng trước. Vị trí chỉ quyết định cặp nào có IoU vượt ngưỡng. Hãy xét từng việc theo hai điều này."},
]
