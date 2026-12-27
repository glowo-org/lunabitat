---
title: Ba ngưỡng
label_cuts: "**A**: không bỏ sót vết nứt nào, rồi báo nhầm càng ít càng tốt. **B**: không báo nhầm lần nào, rồi tìm được càng nhiều vết nứt càng tốt. **C**: ít nhất hai phần ba số báo động là đúng, rồi tìm được càng nhiều vết nứt càng tốt."
---
Drone đã chụp {{ photos }} bức ảnh của một cây cầu cũ. Một người kiểm định đã xem hết các ảnh này, nên ở đây bạn biết ảnh nào có vết nứt. Mỗi ảnh có một vết nứt hoặc không có vết nào.

![{{ photos }} bức ảnh của bạn, mỗi ảnh nằm ở điểm số mà mạng cho nó. Chấm đặc: có vết nứt. Chấm rỗng: không có.](figure:your_photos)

Một ảnh gây ra báo động nếu điểm số của nó từ ngưỡng (threshold) trở lên. Báo động là đúng nếu ảnh có vết nứt, và là báo nhầm nếu ảnh không có. Vết nứt không được báo động là vết nứt bị bỏ sót.

Có ba nhóm người muốn dùng mạng này, và mỗi nhóm cần một ngưỡng riêng:

- **A, các kỹ sư**, sợ cầu sập. Họ muốn không vết nứt nào bị bỏ sót. Trong tất cả các ngưỡng đáp ứng được điều này, họ lấy ngưỡng có ít báo nhầm nhất.
- **B, sở giao thông**, phải đóng cầu một ngày sau mỗi báo động. Họ muốn không có lần báo nhầm nào. Trong tất cả các ngưỡng đáp ứng được điều này, họ lấy ngưỡng tìm được nhiều vết nứt nhất.
- **C, đội sửa chữa**, phải leo tới chỗ của từng báo động. Họ muốn ít nhất hai phần ba số báo động là đúng: có 12 báo động thì 8 trở lên phải đúng. Trong tất cả các ngưỡng đáp ứng được điều này, họ lấy ngưỡng tìm được nhiều vết nứt nhất.

## Cần nộp

Ở trang sau, hãy kéo các ngưỡng A, B và C vào đúng chỗ. Ở đó mỗi ngưỡng có một làn riêng bên dưới các ảnh, và một đường thẳng đi lên xuyên qua chúng, để bạn thấy ngưỡng nằm giữa hai ảnh nào.

Với mỗi ngưỡng, chỉ có một cặp ảnh cạnh nhau là đúng. Đặt ở đâu giữa hai ảnh đó cũng được.

<!-- hints -->
Ngưỡng C: thử đi từ đầu bên trái?
<!-- /hints -->
