---
title: Một chuỗi lần kéo
label_good: "Xác suất để máy A là máy tốt hơn, khi bạn đã thấy cả {{ run | length }} lần kéo"
---
Bạn ở lại với máy A. Tính cả lần đầu tiên, đến giờ bạn đã kéo nó {{ run | length }} lần. Theo thứ tự: **{{ two.words }}**.

![Tất cả các lần kéo của bạn, lần đầu tiên ở bên trái. Đồng xu đặc: lần kéo trúng. Đồng xu rỗng: lần kéo không trúng.](figure:your_run)

Vẫn là hai chiếc máy đó. Máy tốt hơn trúng với xác suất {{ better }}, máy kém hơn trúng với xác suất {{ worse }}. Các lần kéo không ảnh hưởng đến nhau: máy không nhớ những gì đã xảy ra. Trước lần kéo đầu tiên của bạn, khả năng máy tốt hơn là A hay là B đều như nhau.

Bây giờ bạn có thể chắc chắn đến đâu rằng máy A là máy tốt hơn?

## Cần nộp

Xác suất để máy A là máy tốt hơn, khi bạn đã thấy cả {{ run | length }} lần kéo. Đây là một số từ 0 đến 1.

<!-- hints -->
Có thể coi tất cả các lần kéo là một kết quả duy nhất không?
<!-- /hints -->
