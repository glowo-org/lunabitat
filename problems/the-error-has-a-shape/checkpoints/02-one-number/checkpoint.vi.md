---
title: Một con số
label_factor: "Con số dùng để chia các nhãn không khớp"
label_factor_accepted: "lệch không quá 2% so với con số chính xác"
---
Bây giờ dự đoán của bạn đã tốt, nhưng tệp dữ liệu thì chưa. Người tiếp theo khớp một mô hình với nó sẽ gặp đúng rắc rối này. Vì vậy phải sửa tệp.

Đây là sai số (error) của cả 600 nhãn một lần nữa, lần này với $c$ đúng:

![Các sai số của 600 nhãn với $c = 1517$. Sai số là nhãn trừ đi khoảng cách mà mô hình cho ra.](figure:errors_now)

Các nhãn có sai số gần 0 (xanh dương) thì ổn. Tất cả các nhãn còn lại (cam) đều sai theo cùng một kiểu. Kiểu sai này đều đặn đến mức chỉ một con số là sửa được tất cả: chia mỗi nhãn trong số đó cho nó, và chúng khớp với mô hình tốt như các nhãn kia.

Đó là những nhãn nào, và chuyện gì đã xảy ra với chúng? Con số này sẽ cho bạn biết.

## Cần nộp

Con số dùng để chia các nhãn này. Bạn có thể tính nó từ dữ liệu: đáp án lệch không quá 2% so với con số chính xác thì đạt.

<!-- hints -->
Với $c$ đúng, một nhãn cam đáng ra phải là bao nhiêu?

<!-- hint -->
Mọi nhãn cam có cho ra cùng một con số không?
<!-- /hints -->
