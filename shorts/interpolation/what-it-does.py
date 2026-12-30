"""What nearest-neighbour resizing does to an image."""
KIND = "multi"
SECONDS = 20
SEED = "nearest-interpolation/what-it-does"
COMPOSER = "GPT-6.2 Sol"

ASK = {
    "en": "You enlarge an image by nearest neighbour. Which statements are true? Tick all.",
    "vi": "Bạn phóng to ảnh theo điểm gần nhất (nearest). Những nhận xét nào đúng? Chọn tất cả.",
}
RIGHT = [
    {"en": "every value in it was in the input", "vi": "mọi giá trị trong đó đều có sẵn ở ảnh vào"},
    {"en": "slanted edges can look like stairs", "vi": "các cạnh chéo có thể trông như bậc thang"},
]
WRONG = [
    ({"en": "there are new in-between gray levels", "vi": "có thêm các mức xám ở giữa"}, {"en": "In-between levels come from averaging, as in bilinear resizing.", "vi": "Các mức ở giữa đến từ việc lấy trung bình, như ở bilinear."}),
    ({"en": "the scale has to be a whole number", "vi": "tỉ lệ phải là số nguyên"}, {"en": "A fractional scale works too. Different input pixels can get different numbers of copies.", "vi": "Tỉ lệ không nguyên vẫn dùng được. Các điểm ảnh vào có thể được chép số lần khác nhau."}),
    ({"en": "missing fine detail can be recovered", "vi": "có thể khôi phục chi tiết nhỏ đã mất"}, {"en": "Copying adds no detail, only larger pixels.", "vi": "Chép lại không thêm chi tiết nào, chỉ làm điểm ảnh to ra."}),
]
WHY = {
    "en": "Nearest neighbour only copies. That is why it is blocky on photos, and the right choice where in-between values make no sense.",
    "vi": "Nearest chỉ chép lại. Vì vậy ảnh chụp bị vỡ khối, nhưng nó đúng là lựa chọn cho những nơi mà giá trị ở giữa không có nghĩa.",
}


HINTS = [
    {"en": "Where does each output value come from?", "vi": "Giá trị của mỗi điểm ảnh ra đến từ đâu?"},
    {"en": "A slanted edge on a larger grid.", "vi": "Một cạnh chéo trên lưới ảnh lớn hơn."},
]
