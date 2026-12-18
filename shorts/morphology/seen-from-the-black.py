"""Erosion of the white as dilation of the black."""
KIND = "choice"
SECONDS = 12
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

ASK = {
    "en": "You erode the white pixels of a mask with a square. What happens to the black ones?",
    "vi": "Bạn co (erosion) các điểm trắng của một mask bằng một hình vuông. Các điểm đen thì sao?",
}
RIGHT = {"en": "they are dilated", "vi": "chúng được giãn (dilation)"}
WRONG = [
    ({"en": "they are eroded too", "vi": "chúng cũng bị co"}, {"en": "Both cannot shrink: every pixel is either white or black.", "vi": "Không thể cả hai cùng nhỏ đi: điểm nào cũng hoặc trắng hoặc đen."}),
    ({"en": "nothing", "vi": "không có gì"}, {"en": "The white that is lost turns black.", "vi": "Phần trắng mất đi trở thành đen."}),
    ({"en": "they are opened", "vi": "chúng được mở (opening)"}, {"en": "Opening takes two steps. This is one.", "vi": "Phép mở gồm hai bước. Đây chỉ là một bước."}),
]
WHY = {
    "en": "A pixel turns black as soon as one pixel in its window is black. That is the rule of dilation, read for black. So one function and two inversions give you the other.",
    "vi": "Một điểm thành đen ngay khi trong cửa sổ của nó có một điểm đen. Đó chính là quy tắc của phép giãn, đọc cho màu đen. Nên có một hàm và hai lần đảo màu là có hàm kia.",
}
