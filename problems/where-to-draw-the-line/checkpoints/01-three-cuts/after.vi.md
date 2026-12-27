## Điều gì thay đổi khi hạ ngưỡng

![Ba ngưỡng của bạn. Phần tô màu của mỗi làn phủ lên những ảnh gây ra báo động.](figure:three_cuts)

Hãy bắt đầu với một ngưỡng (threshold) cao hơn mọi điểm số, rồi hạ nó xuống. Các ảnh lần lượt gây ra báo động, và ảnh nào đã báo động rồi thì vẫn báo động mãi. Vì vậy số vết nứt tìm được không bao giờ giảm, và số báo nhầm cũng không bao giờ giảm.

Bạn gặp ngưỡng B trước tiên: nó tìm được {{ B.found }} trong {{ cracks }} vết nứt mà không báo nhầm lần nào. Rồi đến C, với {{ C.found }} vết nứt và {{ C.false }} báo nhầm. Cuối cùng là A. Nó tìm được {% if C.missed == 1 %}vết nứt duy nhất{% else %}{{ C.missed }} vết nứt{% endif %} mà C còn bỏ sót, và phải trả giá bằng {{ A.false - C.false }} báo nhầm nữa. Cái giá đó có đáng không? Điểm số không trả lời được, chỉ những người làm việc với các báo động mới trả lời được.

**Tỉ lệ** báo động đúng thì khác: nó có lúc giảm, có lúc tăng. Nó giảm khi có thêm một ảnh không có vết nứt, và tăng khi có thêm một ảnh có vết nứt. Hãy nhìn dải ảnh của bạn ở đoạn giữa B và C. Khi có {{ dip.alarms }} báo động, chỉ {{ dip.found }} trong số đó là đúng, tức là chưa tới hai phần ba. Nhưng cứ hạ tiếp: trong {{ C.alarms }} báo động có {{ C.found }} là đúng, và thế là lại đủ. Lỗi hay gặp là dừng ở chỗ đầu tiên mà tỉ lệ này quá nhỏ. Vì vậy hãy nhìn hết cả dải trước khi chọn C.

## Tiếp theo

Ba ngưỡng đã chọn xong, và mạng được đem sang một cây cầu khác. Ở đó các ngưỡng này tốt đến đâu?
