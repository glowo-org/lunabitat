---
title: Một nhãn đáng ngờ
label_labelled: "Tỉ lệ ảnh có nhãn “cáo” trong tất cả các ảnh"
label_trust: "Xác suất để một ảnh có nhãn “cáo” đúng là ảnh chụp cáo"
label_mislabelled: "Tỉ lệ ảnh có nhãn sai trong tất cả các ảnh"
---
{% set s = photos.shares %}{% set t = photos.table -%}
Tập dữ liệu này dùng để huấn luyện một mạng nhận ra các con vật. Các ảnh được chụp ban đêm, trong vườn, và mỗi ảnh chụp một con vật: {{ s[0] }}% là ảnh mèo, {{ s[1] }}% là ảnh chó, và chỉ {{ s[2] }}% là ảnh cáo.

Người ta đã viết một nhãn (label) dưới mỗi ảnh. Họ làm nhanh, và nhiều ảnh bị tối, nên một số nhãn sai. Sau đó, các chuyên gia xem lại từng ảnh, và đếm xem mỗi con vật nhận mỗi nhãn bao nhiêu lần:

![Mỗi hàng ứng với các ảnh của một con vật, và cho biết chúng nhận những nhãn nào. Mỗi hàng cộng lại là 100%.](figure:label_table)

Số cuối cùng của hàng thứ nhất đọc như sau: {{ t[0][2] }}% số ảnh mèo có nhãn "cáo".

## Cần nộp

- Tỉ lệ ảnh có nhãn "cáo" trong tất cả các ảnh.
- Xác suất để một ảnh có nhãn "cáo" đúng là ảnh chụp cáo.
- Tỉ lệ ảnh có nhãn sai trong tất cả các ảnh, dù nhãn đó ghi gì.

Mỗi đáp án là một số từ 0 đến 1, không phải phần trăm.

<!-- hints -->
Trong 10 000 ảnh, mỗi con vật có bao nhiêu ảnh?

<!-- hint -->
Ảnh mèo bị gán sai nhãn chiếm bao nhiêu phần trong tất cả các ảnh?
<!-- /hints -->
