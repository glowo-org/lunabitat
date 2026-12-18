"""What nearest-neighbour resizing does to an image."""
KIND = "multi"
SECONDS = 20
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

ASK = {
    "en": "You enlarge an image by nearest neighbour. What is true of the result? Tick all.",
    "vi": "Bạn phóng to ảnh theo điểm gần nhất (nearest). Điều gì đúng với kết quả? Chọn tất cả.",
}
RIGHT = [
    {"en": "every value in it was in the input", "vi": "mọi giá trị trong đó đều có sẵn ở ảnh vào"},
    {"en": "slanted edges look like stairs", "vi": "các cạnh chéo trông như bậc thang"},
]
WRONG = [
    ({"en": "there are new in-between gray levels", "vi": "có thêm các mức xám ở giữa"}, {"en": "In-between levels come from averaging, as in bilinear resizing.", "vi": "Các mức ở giữa đến từ việc lấy trung bình, như ở bilinear."}),
    ({"en": "the scale has to be a whole number", "vi": "tỉ lệ phải là số nguyên"}, {"en": "Any scale works: some pixels then get one copy more than others.", "vi": "Tỉ lệ nào cũng được: khi đó vài điểm được nhiều hơn một bản sao so với các điểm khác."}),
    ({"en": "small details become sharper than before", "vi": "các chi tiết nhỏ sắc nét hơn trước"}, {"en": "Copying adds no detail, only larger pixels.", "vi": "Chép lại không thêm chi tiết nào, chỉ làm điểm ảnh to ra."}),
]
WHY = {
    "en": "Nearest neighbour only copies. That is why it is blocky on photos, and the right choice where in-between values make no sense.",
    "vi": "Nearest chỉ chép lại. Vì vậy ảnh chụp bị vỡ khối, nhưng nó đúng là lựa chọn cho những nơi mà giá trị ở giữa không có nghĩa.",
}
HINTS = [
    {"en": "Each output pixel copies the one input pixel nearest to its centre. What can copying create, and what can it not?", "vi": "Mỗi điểm ảnh ra chép một điểm ảnh vào gần tâm của nó nhất. Việc chép tạo ra được gì, và không tạo ra được gì?"},
    {"en": "Picture a slanted black and white edge, with every pixel copied into a small block. Then ask of each sentence: does copying the nearest pixel need this, or cause it?", "vi": "Hình dung một cạnh chéo đen trắng, mỗi điểm ảnh được chép thành một khối nhỏ. Rồi với từng câu, hãy hỏi: việc chép điểm gần nhất có đòi hỏi hay tạo ra điều đó không?"},
]
