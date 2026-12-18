"""Which filter suits which noise."""
KIND = "choice"
SECONDS = 15
COMPOSER = "Opus 5.5"
REVIEWER = "Opus 5.5"

ASK = {
    "en": "A scan has sharp black text and about 5% of its pixels jumped to pure white or pure black. Which filter cleans it best?",
    "vi": "Một bản quét có chữ đen sắc nét, và khoảng 5% điểm ảnh bị nhảy thành trắng hẳn hoặc đen hẳn. Bộ lọc nào làm sạch tốt nhất?",
}
RIGHT = {"en": "a small median filter", "vi": "bộ lọc trung vị nhỏ"}
WRONG = [
    ({"en": "a Gaussian blur", "vi": "làm mờ Gauss"}, {"en": "It spreads each bad pixel over its neighbours and softens the letters.", "vi": "Nó dàn mỗi điểm hỏng ra các điểm lân cận và làm nhoè chữ."}),
    ({"en": "a mean filter", "vi": "bộ lọc trung bình"}, {"en": "One pixel of 255 among nine moves the mean by up to 28 gray levels.", "vi": "Một điểm 255 trong chín điểm đã kéo trung bình lệch tới 28 mức xám."}),
    ({"en": "a maximum filter", "vi": "bộ lọc lớn nhất"}, {"en": "It removes the black specks, but makes every white one nine times larger and eats the letters.", "vi": "Nó xoá các đốm đen, nhưng làm mỗi đốm trắng to gấp chín và ăn mòn chữ."}),
]
WHY = {
    "en": "The bad pixels are extreme values. Sorting sends them to the ends, so the middle value is almost always a good one, and edges stay sharp.",
    "vi": "Các điểm hỏng là giá trị cực trị. Sắp xếp đẩy chúng về hai đầu, nên giá trị đứng giữa gần như luôn là điểm tốt, và các cạnh vẫn sắc.",
}
HINTS = [
    {"en": "The bad pixels are extreme, and there are few of them.", "vi": "Các điểm hỏng có giá trị cực trị, và chúng không nhiều."},
    {"en": "Averaging lets each of them leak into its neighbours.", "vi": "Lấy trung bình thì mỗi điểm hỏng lại lan sang các điểm lân cận."},
]
