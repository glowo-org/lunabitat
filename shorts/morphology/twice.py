"""Opening a mask that was already opened."""
KIND = "choice"
SECONDS = 15
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

ASK = {
    "en": "You apply an **opening** to a mask with a $3 \\times 3$ square, and the white specks are gone. You apply the same opening again to the result. What changes?",
    "vi": "Bạn dùng **phép mở (opening)** với hình vuông $3 \\times 3$ cho một mask, và các đốm trắng biến mất. Bạn dùng đúng phép đó thêm lần nữa cho kết quả. Điều gì thay đổi?",
}
RIGHT = {"en": "nothing", "vi": "không gì cả"}
WRONG = [
    ({"en": "the objects lose their corners", "vi": "các vật mất góc"}, {"en": "Corners that the square does not fit into went the first time. Those left stay.", "vi": "Góc nào hình vuông không lọt vào thì đã mất từ lần đầu. Góc còn lại thì giữ nguyên."}),
    ({"en": "the objects shrink by one layer", "vi": "các vật mất một lớp"}, {"en": "That is erosion alone. The dilation after it puts the layer back.", "vi": "Đó là khi chỉ co. Phép giãn theo sau trả lại lớp đó."}),
    ({"en": "the specks come back", "vi": "các đốm xuất hiện lại"}, {"en": "What is gone is gone: nothing is left to grow back.", "vi": "Đã mất là mất: không còn gì để nở lại."}),
]
WHY = {
    "en": "After the first opening, every white pixel lies somewhere the whole square fits. So the second one finds nothing to remove.",
    "vi": "Sau lần mở đầu tiên, điểm ảnh trắng nào cũng nằm ở chỗ mà cả hình vuông lọt vào được. Nên lần thứ hai không còn gì để xoá.",
}
HINTS = [
    {"en": "An opening removes the white pixels that the square cannot cover from inside the white. Which white pixels are left after the first one?", "vi": "Phép mở xoá những điểm trắng mà hình vuông không phủ được khi nằm trong phần trắng. Sau lần đầu, còn lại những điểm trắng nào?"},
]
