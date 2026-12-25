"""Which operations over a square can be done along rows, then along columns."""
KIND = "multi"
SECONDS = 30
SEED = "separable-filter/rows-then-columns"
COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

ASK = {
    "en": "You need one value for a $3 \\times 3$ square of pixels. You compute it for each of the 3 rows, then compute it again on those 3 results. For which values is this always right? Tick all.",
    "vi": "Bạn cần một giá trị cho hình vuông $3 \\times 3$ điểm ảnh. Bạn tính nó cho từng hàng trong 3 hàng, rồi lại tính nó trên 3 kết quả đó. Với giá trị nào, cách này luôn đúng? Chọn tất cả.",
}
RIGHT = [
    {"en": "the smallest value", "vi": "giá trị nhỏ nhất"},
    {"en": "the largest value", "vi": "giá trị lớn nhất"},
    {"en": "the mean", "vi": "trung bình"},
]
WRONG = [
    ({"en": "the median (the middle value after sorting)", "vi": "trung vị (giá trị đứng giữa sau khi sắp xếp)"},
     {"en": "Median: rows $(0, 0, 1)$, $(0, 0, 1)$, $(1, 1, 1)$ have medians 0, 0, 1, so you get 0. But five of the nine pixels are 1, so the median is 1.", "vi": "Trung vị: các hàng $(0, 0, 1)$, $(0, 0, 1)$, $(1, 1, 1)$ có trung vị 0, 0, 1, nên bạn được 0. Nhưng năm trong chín điểm ảnh bằng 1, nên trung vị là 1."}),
    ({"en": "the largest value minus the smallest", "vi": "giá trị lớn nhất trừ giá trị nhỏ nhất"},
     {"en": "Largest minus smallest: three rows $(0, 1, 1)$ each give 1, and three equal results give 0. The true value is 1.", "vi": "Lớn nhất trừ nhỏ nhất: ba hàng $(0, 1, 1)$ đều cho 1, và ba kết quả bằng nhau cho 0. Giá trị đúng là 1."}),
]
WHY = {
    "en": "The smallest of the row minima is the smallest of all, and the same goes for the largest. The mean works because every row has the same number of pixels.",
    "vi": "Số nhỏ nhất trong các giá trị nhỏ nhất của từng hàng cũng là số nhỏ nhất của cả hình vuông, và giá trị lớn nhất cũng vậy. Trung bình đúng vì hàng nào cũng có số điểm ảnh như nhau.",
}
HINTS = [
    {"en": "Does one number per row keep enough?", "vi": "Mỗi hàng chỉ còn một số, vậy đã đủ chưa?"},
    {"en": "Try to break it with rows of 0s and 1s.", "vi": "Thử tìm phản ví dụ bằng các hàng gồm số 0 và 1."},
]
