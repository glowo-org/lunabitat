---
title: Cuốn nhật ký
label_given: "Trong số những người đi bộ mà A bỏ sót, tỉ lệ người mà B cũng bỏ sót: một số từ 0 đến 1"
label_expected: "Số người đi bộ mà cả hai sẽ cùng bỏ sót, nếu các lần bỏ sót độc lập và mỗi camera bỏ sót tổng cộng đúng bằng số người trong nhật ký của bạn"
---
Có người đã xem lại video của một lối sang đường và ghi lại từng người đi bộ: camera A có thấy người đó không, và camera B có thấy không? Đây là nhật ký (log) của bạn, với {{ log.n }} người đi bộ:

![Nhật ký của bạn. Mỗi người đi bộ được đếm trong đúng một trong bốn ô.](figure:your_log)

Đọc hàng đầu tiên như sau: A thấy tất cả những người này, nhưng B bỏ sót {{ one.only_b }} người trong số họ.

Cả hai camera cùng bỏ sót {{ log.both }} người. Như vậy là nhiều, hay đó là con số bạn nên chờ đợi từ hai camera hay bỏ sót đến mức này? Để trả lời, bạn cần một con số để so sánh.

Hãy chia những người đi bộ thành hai nhóm: nhóm mà A thấy, và nhóm mà A bỏ sót. Các lần bỏ sót của B gọi là **độc lập (independent)** với các lần bỏ sót của A nếu việc biết một người thuộc nhóm nào không cho bạn biết gì về B. Khi đó B bỏ sót cùng một tỉ lệ ở cả hai nhóm.

## Cần nộp

- Chỉ xét những người đi bộ mà A bỏ sót. B cũng bỏ sót tỉ lệ bao nhiêu trong số họ? Đây là một số từ 0 đến 1.
- Bây giờ hãy hình dung vẫn {{ log.n }} người đi bộ đó, và hai camera có các lần bỏ sót độc lập với nhau. Một camera bỏ sót tổng cộng nhiều bằng A, camera kia nhiều bằng B. Cả hai sẽ cùng bỏ sót bao nhiêu người?

<!-- hints -->
Hai nhóm cùng một tỉ lệ: vậy tính trên tất cả mọi người thì tỉ lệ là bao nhiêu?
<!-- /hints -->
