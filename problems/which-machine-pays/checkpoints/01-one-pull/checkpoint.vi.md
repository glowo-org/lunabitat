---
title: Một lần kéo
label_good: "Xác suất để máy A là máy tốt hơn, khi lần kéo đầu tiên của nó đã trúng"
label_again: "Xác suất để lần kéo tiếp theo ở máy A cũng trúng"
---
Có hai chiếc máy đặt cạnh nhau, máy A và máy B. Một trong hai máy tốt hơn:

- mỗi lần kéo ở máy tốt hơn trúng với xác suất {{ better }};
- mỗi lần kéo ở máy kém hơn trúng với xác suất {{ worse }}.

Bạn biết hai con số này, nhưng không biết máy nào là máy nào. Trước lần kéo đầu tiên, khả năng máy tốt hơn là A hay là B đều như nhau.

Các lần kéo không ảnh hưởng đến nhau. Máy không nhớ những gì đã xảy ra: ngay cả khi vừa trúng xong, máy tốt hơn vẫn trúng với xác suất {{ better }}.

Bạn bỏ một đồng xu vào máy A rồi kéo cần. Trúng.

![Hai máy của bạn. Đồng xu đặc: lần kéo duy nhất của bạn đến giờ, và nó đã trúng.](figure:one_pull)

Có thể bạn đã tìm được máy tốt hơn. Cũng có thể bạn đã kéo máy kém hơn, và gặp may. Bạn có thể chắc chắn đến đâu?

## Cần nộp

- Xác suất để máy A là máy tốt hơn, khi bạn đã thấy lần trúng này.
- Bạn kéo máy A thêm một lần nữa. Xác suất để nó lại trúng.

Mỗi đáp án là một số từ 0 đến 1.

<!-- hints -->
Hình dung 200 người chơi: với một nửa, A là máy tốt hơn.

<!-- hint -->
Chỉ những người vừa trúng kéo tiếp: bao nhiêu người trong số họ lại trúng?
<!-- /hints -->
