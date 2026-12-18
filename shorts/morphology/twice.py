"""Opening a mask that was already opened."""
KIND = "choice"
SECONDS = 15
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

ASK = {
    "en": "You open a mask with a square, then open the result again with the same square. What does the second opening do?",
    "vi": "Bạn mở (opening) một mask bằng một hình vuông, rồi mở kết quả lần nữa bằng chính hình vuông đó. Lần thứ hai làm gì?",
}
RIGHT = {"en": "nothing", "vi": "không làm gì cả"}
WRONG = [
    ({"en": "it removes larger specks", "vi": "xoá các đốm to hơn"}, {"en": "For larger specks you need a larger square, not a second pass.", "vi": "Muốn xoá đốm to hơn thì cần hình vuông lớn hơn, không phải làm thêm lượt."}),
    ({"en": "it shrinks the objects a little more", "vi": "làm các vật nhỏ thêm một chút"}, {"en": "That happens when you repeat an erosion alone.", "vi": "Điều đó xảy ra khi bạn chỉ lặp lại phép co."}),
    ({"en": "it brings back what the first removed", "vi": "khôi phục những gì lần đầu đã xoá"}, {"en": "What is gone is gone: nothing is left to grow back.", "vi": "Đã mất là mất: không còn gì để nở lại."}),
]
WHY = {
    "en": "After the first opening, every pixel that is left lies in some place where the whole square fits. So the second finds nothing to remove.",
    "vi": "Sau lần mở đầu tiên, mọi điểm còn lại đều nằm ở chỗ mà cả hình vuông lọt vào được. Nên lần thứ hai không còn gì để xoá.",
}
