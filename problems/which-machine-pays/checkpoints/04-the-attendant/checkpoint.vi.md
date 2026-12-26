---
title: Người trông máy
label_knows: "Người trông máy biết giải thưởng ở đâu: xác suất để nó ở trong máy 1"
label_blind: "Người trông máy không biết giải thưởng ở đâu: xác suất để nó ở trong máy 1"
---
Phòng bên cạnh có ba chiếc máy khác, cũng trông giống hệt nhau. Mỗi tối, một trong ba máy có giải thưởng bên trong, và hai máy còn lại trống. Giải thưởng ở trong máy 1 vào {{ prize[0] }}% số buổi tối, trong máy 2 vào {{ prize[1] }}%, và trong máy 3 vào {{ prize[2] }}%.

Bạn được mở một máy. Bạn chọn máy 1. Nhưng trước khi bạn mở nó, một người trông máy mở cho bạn xem một trong hai máy còn lại. Đó là máy 3, và nó trống.

![Những gì bạn thấy: máy 3 đang mở. Dưới mỗi máy: nó có giải thưởng vào bao nhiêu phần trăm số buổi tối.](figure:third_is_open)

Có hai người trông máy làm việc ở đây, vào những buổi tối khác nhau. Cả hai luôn mở một trong hai máy mà người chơi không chọn. Nhưng họ chọn máy để mở theo hai cách khác nhau:

- **Một người biết giải thưởng ở đâu.** Người này không bao giờ mở máy có giải thưởng. Nếu giải thưởng ở trong máy của bạn, người này được mở máy nào trong hai máy kia cũng được, và tung một đồng xu cân đối để quyết định.
- **Một người không biết giải thưởng ở đâu.** Người này luôn tung một đồng xu cân đối. Vì vậy người này có thể tình cờ mở đúng máy có giải thưởng, nhưng tối nay thì không.

Với cả hai người, bạn thấy cùng một điều: máy 3 đang mở, và nó trống.

## Cần nộp

- Xác suất để giải thưởng ở trong máy 1, nếu người trông máy biết nó ở đâu.
- Cũng xác suất đó, nếu người trông máy không biết.

Mỗi đáp án là một số từ 0 đến 1.

<!-- hints -->
Hình dung buổi tối đó từ phía từng người trông máy.

<!-- hint -->
Nếu giải thưởng ở trong máy 2 thì sao?
<!-- /hints -->

## Kiểm tra bằng một chương trình, nếu bạn thích

Bạn có thể kiểm tra hai con số của mình trước khi nộp. Với khoảng mười dòng Python, hãy chơi 100 000 buổi tối: đặt giải thưởng vào một máy, cho người trông máy làm theo quy tắc của mình, và bỏ đi mọi buổi tối không khớp với những gì bạn đã thấy. Chương trình chỉ cho kết quả gần đúng, đến khoảng hai chữ số thập phân. Hãy nộp những con số mà bạn đã tính bằng tay.
