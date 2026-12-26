---
title: Đồng xu cuối cùng
label_tried: "Xác suất để máy A trúng, nếu bạn bỏ đồng xu cuối cùng vào nó"
label_other: "Xác suất để máy B trúng, nếu bạn bỏ đồng xu cuối cùng vào nó"
---
Bạn còn một đồng xu. Đến giờ bạn đã kéo máy A {{ run | length }} lần, và chưa kéo máy B lần nào. Nên bỏ đồng xu cuối cùng vào máy nào?

![Các lần kéo của bạn đến giờ. Đồng xu đặc: lần kéo trúng. Đồng xu rỗng: lần kéo không trúng.](figure:your_run)

Vẫn là hai chiếc máy đó. Mỗi lần kéo ở máy tốt hơn trúng với xác suất {{ better }}, ở máy kém hơn với xác suất {{ worse }}, và các lần kéo không ảnh hưởng đến nhau.

Bạn đã tính được chuỗi lần kéo của mình nói gì về máy A:

$$
P(\text{A tốt hơn} \mid \text{chuỗi của bạn}) = {{ two.good }} {{ two.good_value }}
$$

Bây giờ bạn muốn biết khả năng trúng ở mỗi máy là bao nhiêu.

## Cần nộp

- Bạn bỏ đồng xu cuối cùng vào máy A. Xác suất để nó trúng.
- Bạn bỏ đồng xu đó vào máy B thay vì máy A. Xác suất để nó trúng.

Mỗi đáp án là một số từ 0 đến 1.

<!-- hints -->
Trong hai máy, có mấy máy tốt hơn?

<!-- hint -->
Bây giờ, khả năng B là máy tốt hơn là bao nhiêu?
<!-- /hints -->
