---
title: Có giới hạn
label_average: "Tiệm dừng ở ảnh đạt đầu tiên, và không bao giờ tạo quá {{ limit }} ảnh. Mỗi ảnh có xác suất đạt là {{ show.c }}, dù các ảnh trước nó thế nào: số ảnh trung bình được tạo cho một khách"
---
Bây giờ tiệm đặt ra một giới hạn. Tiệm vẫn dừng ở ảnh đạt đầu tiên. Nhưng tiệm không bao giờ tạo quá {{ limit }} ảnh cho một khách. Nếu tất cả các ảnh đó đều hỏng, khách này không có poster.

Đây là sáu khách đầu tiên theo quy tắc mới:

![Xanh lá: ảnh đạt. Xám: ảnh hỏng.](figure:six_customers)

Tiệm đã tạo {{ show.six }} ảnh cho 6 khách. Vậy trung bình mỗi khách có {{ show.six }}/6 ảnh. Với sáu khách khác, con số này sẽ khác. Nhưng khi có ngày càng nhiều khách, trung bình thay đổi ngày càng ít, và nó ổn định ở một con số.

Mỗi lần thử là một ảnh, của cùng chương trình tạo ảnh (image generator) như trước. Ảnh nào cũng có xác suất đạt là {{ show.c }}, dù các ảnh trước nó thế nào.

## Cần nộp

Con số mà trung bình này tiến dần về: tiệm tạo bao nhiêu ảnh cho một khách, tính trung bình trên rất nhiều khách.

Đáp án không nhất thiết là số nguyên, nên đừng làm tròn thành số nguyên.

<!-- hints -->
Tỉ lệ khách mà tiệm chỉ tạo 1 ảnh là bao nhiêu? Đúng 2 ảnh?

<!-- hint -->
Tất cả các tỉ lệ đó cộng lại có bằng 1 không?
<!-- /hints -->
