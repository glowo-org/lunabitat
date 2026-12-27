---
title: Cây cầu ít vết nứt
label_points: "Cầu thứ nhất: A tìm được {{ A.found }} trong {{ cracks }} vết nứt với {{ A.false }} báo nhầm, B được {{ B.found }} với {{ B.false }}, C được {{ C.found }} với {{ C.false }}. Cầu thứ hai có số vết nứt như vậy, và số ảnh không có vết nứt gấp {{ times }} lần. Kéo A′, B′ và C′ tới điểm của chúng ở cầu thứ hai."
---
Đây là ba ngưỡng (threshold) của bạn trên cây cầu thứ nhất:

![Ba ngưỡng, mỗi ngưỡng tìm được bao nhiêu trong {{ cracks }} vết nứt, và báo nhầm bao nhiêu lần.](figure:three_cuts)

Hai con số cho biết một ngưỡng tốt đến đâu, đó là [recall và precision](concept:precision-and-recall) của nó:

- **recall** là tỉ lệ vết nứt mà ngưỡng tìm được, trong tất cả các vết nứt;
- **precision** là tỉ lệ báo động đúng, trong tất cả các báo động của nó.

Hai số này tạo thành một điểm. Recall đọc theo cạnh dưới, precision đọc theo cạnh bên. Ví dụ, ngưỡng B tìm được {{ B.found }} trong {{ cracks }} vết nứt, và mọi báo động của nó đều đúng. Vậy điểm của nó là $({{ B.found }}/{{ cracks }},\ 1)$.

![Ba ngưỡng trên cây cầu thứ nhất, vẽ thành ba điểm.](figure:first_points)

## Cây cầu thứ hai

Bây giờ vẫn mạng đó được đem sang cây cầu thứ hai, và ba ngưỡng vẫn đặt ở những điểm số như cũ. Cây cầu này mới hơn, và vết nứt hiếm hơn:

- Số ảnh có vết nứt bằng ở cây cầu thứ nhất, là {{ cracks }}, và chúng có cùng những điểm số đó.
- Số ảnh không có vết nứt gấp {{ times }} lần. Ứng với mỗi ảnh như vậy của cây cầu thứ nhất, ở đây có {{ times }} ảnh, tất cả có cùng điểm số với ảnh đó.

## Cần nộp

Điểm của ba ngưỡng trên cây cầu thứ hai: A′ cho ngưỡng A, B′ cho B, và C′ cho C. Ở trang sau, chúng chờ sẵn bên cạnh hình. Hãy kéo từng điểm vào đúng chỗ.

Các con số bên dưới hình cho biết một điểm đang ở đâu, recall trước. Một điểm được tính là đúng nếu cách chỗ của nó không quá 0.025. Khoảng đó chừng bằng cỡ của dấu chấm.

<!-- hints -->
Hình dung các báo động của một ngưỡng trên cầu thứ hai.

<!-- hint -->
Đếm riêng báo động đúng và báo nhầm?
<!-- /hints -->
