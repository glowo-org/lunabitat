---
title: Sương mù và trời quang
label_both: "Trong 1 000 người đi bộ, trung bình cả hai camera cùng bỏ sót bao nhiêu người"
label_naive: "Trong 1 000 người đi bộ, số người mà kỹ sư dự đoán cả hai camera cùng bỏ sót: kỹ sư chỉ biết mỗi camera bỏ sót tổng cộng bao nhiêu, và tin rằng các lần bỏ sót độc lập khi xét tất cả người đi bộ"
---
Hai camera khác, cũng gọi là A và B, theo dõi một lối sang đường khác. Nhật ký (log) ở đây còn ghi cả thời tiết. {{ fog }}% số người đi bộ sang đường trong sương mù, những người còn lại sang đường khi trời quang:

![Mỗi camera bỏ sót bao nhiêu, trong sương mù và khi trời quang.](figure:by_weather)

Đọc hàng đầu tiên như sau: trong số những người sang đường trong sương mù, A bỏ sót {{ a_fog }}%, và B bỏ sót {{ b_fog }}%.

Chỉ xét những người sang đường trong sương mù: trong nhóm này, các lần bỏ sót của A và B độc lập (independent) với nhau. Chỉ xét những người sang đường khi trời quang: trong nhóm này, các lần bỏ sót cũng độc lập.

## Cần nộp

Hãy hình dung 1 000 người đi bộ ở lối sang đường này.

- Trung bình cả hai camera cùng bỏ sót bao nhiêu người trong số họ?
- Một kỹ sư biết mỗi camera bỏ sót tổng cộng bao nhiêu trong 1 000 người, nhưng không biết gì về thời tiết. Kỹ sư tin rằng các lần bỏ sót độc lập khi xét tất cả người đi bộ. Kỹ sư dự đoán cả hai camera cùng bỏ sót bao nhiêu người?

Cả hai đáp án đều là số người đi bộ, và không nhất thiết là số nguyên.

<!-- hints -->
Hình dung 1 000 người đi bộ thành hai đám đông riêng.

<!-- hint -->
Kỹ sư thấy mấy đám đông?
<!-- /hints -->
