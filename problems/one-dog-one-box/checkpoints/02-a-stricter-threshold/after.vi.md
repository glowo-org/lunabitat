## Một hộp có là phát hiện đúng hay không còn tuỳ các hộp bên trên nó

![Danh sách của bạn với cả hai ngưỡng. Xanh lá: IoU mà nhờ đó một hộp nhận được một con chó. Bên dưới ô đó, cột có màu xám.](figure:both_thresholds)

Hộp {{ near.n }} đã nhận con chó {{ near.dog }} với IoU {{ near.iou }}. Ở ngưỡng (threshold) 3/4, như thế không còn đủ nữa.

Nhưng bây giờ hãy nhìn dọc cột của con chó {{ near.dog }} xuống dưới. Hộp {{ near.n }} không nhận con chó, nên khi đến lượt hộp {{ better.n }}, con chó vẫn chưa được nhận. Hộp này khớp với nó, với IoU {{ better.iou }}, và nhận nó. Ở ngưỡng 1/2 hộp này là báo nhầm, còn ở 3/4 nó là phát hiện đúng.{% if also %} Hộp {{ also.n }} cũng vậy, với con chó {{ also.dog }}.{% endif %}

Bản thân hộp {{ better.n }} không có gì thay đổi: vị trí trong danh sách, điểm số và IoU của nó đều như cũ. Thứ đã thay đổi là một hộp bên trên nó. **Vì vậy không thể xét riêng một hộp. Với mỗi ngưỡng, bạn phải làm lại từ đầu danh sách.**

Lỗi hay gặp là giữ nguyên các dấu của ngưỡng 1/2, rồi chỉ đánh dấu thêm những hộp không đạt 3/4. Khi đó hộp {{ better.n }} vẫn bị đánh dấu, và trông như thể mô hình không tìm thấy con chó {{ near.dog }}.

Bộ đánh giá (benchmark) COCO đúng là làm lại từ đầu mỗi lần. Nó dùng mười ngưỡng, 0.50, 0.55 và cứ thế đến 0.95, và với mỗi ngưỡng lại đi hết danh sách một lượt. Rồi nó lấy trung bình của mười kết quả. Vì vậy, ở đó một mô hình chỉ đạt kết quả tốt nếu các hộp của nó thật khớp.

## Tiếp theo

Khi đã xét xong mọi hộp, bạn có thể đếm. Ở ngưỡng 3/4, {{ finds }} trong {{ count }} hộp là phát hiện đúng, và {% if finds == 3 %}cả 3 con chó{% else %}{{ finds }} trong 3 con chó{% endif %} được tìm thấy. Hai tỉ lệ này là [precision và recall](concept:precision-and-recall) của mô hình. Trong *Average Precision*, bạn viết đoạn code áp dụng quy tắc này cho hàng nghìn hộp, rồi gộp các tỉ lệ này thành một con số. Trong *Non-Maximum Suppression*, bạn bỏ các hộp thứ hai trên cùng một con chó trước khi có ai chấm chúng, mà không biết các con chó ở đâu.
