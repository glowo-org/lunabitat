"""When a left-right reversal commutes with nearest-neighbour resizing."""
KIND = "multi"
SECONDS = 25
COMPOSER = "GPT-6.2 Sol"
REVIEWER = "GPT-6.2 Sol"

ASK = {
    "en": "Compare reversing a row before or after nearest-neighbour resizing. Use half-pixel centres and take the right pixel at ties. When must both orders give the same row? Tick all.",
    "vi": "So sánh đảo thứ tự một hàng trước và sau khi đổi kích thước bằng láng giềng gần nhất theo tâm. Tâm rơi đúng ranh giới thì lấy bên phải. Khi nào hai thứ tự thao tác chắc chắn cho cùng kết quả? Chọn tất cả.",
}
RIGHT = [
    {"en": "No output centre lands on a border between input pixels.", "vi": "Không tâm đầu ra nào nằm trên ranh giới giữa hai điểm ảnh vào."},
    {"en": "Every input pixel has the same value.", "vi": "Mọi điểm ảnh vào có cùng giá trị."},
]
WRONG = [
    ({"en": "The output has only one pixel.", "vi": "Đầu ra chỉ có một điểm ảnh."},
     {"en": "With two different input pixels, the one output centre can tie and take different values in the two orders.", "vi": "Với hai điểm ảnh vào khác nhau, tâm đầu ra duy nhất nằm đúng ranh giới và hai cách có thể lấy hai giá trị khác nhau."}),
    ({"en": "The input has an even number of pixels.", "vi": "Số điểm ảnh vào là số chẵn."},
     {"en": "An even input has a border at its midpoint, so an output centre there can break the symmetry.", "vi": "Hàng có số điểm ảnh chẵn có ranh giới ngay giữa, nên một tâm đầu ra ở đó có thể phá tính đối xứng."}),
]
WHY = {
    "en": "Without ties, each output centre and its mirror pick mirrored input pixels. At a tie, both centres choose the pixel on the right, which can change the result unless the values match.",
    "vi": "Khi không có tâm trên ranh giới, hai tâm đối xứng sẽ chép hai điểm ảnh vào đối xứng. Tại ranh giới, quy tắc lấy bên phải có thể làm kết quả khác đi nếu các giá trị khác nhau.",
}

HINTS = [
    {"en": "An output centre and its mirror.", "vi": "Một tâm đầu ra và vị trí đối xứng với nó."},
    {"en": "What happens to the side of a tie when you flip the input?", "vi": "Khi lật hàng đầu vào, hai phía của đường biên đổi chỗ thế nào?"},
]
