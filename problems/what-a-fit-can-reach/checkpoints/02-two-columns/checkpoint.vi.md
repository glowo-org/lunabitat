---
title: Chiếu lên hai cột
label_P: "Ma trận $P$ chiếu lên mặt phẳng của các cột của $A = {{ two.A | tex }}$: ba hàng, mỗi hàng ba ô"
label_p: "Mảnh ảnh khớp $p = P\,b$ với $b = {{ two.b | tex }}$: điểm ảnh bên trái ở ô trên cùng"
label_e: "Phần dư $e = b - p$: điểm ảnh bên trái ở ô trên cùng"
---
Giờ cần bỏ hai mẫu (pattern) cùng lúc, $a_1$ và $a_2$: hãy nghĩ đến một độ sáng chung và quầng sáng của một ngọn đèn. Đặt chúng cạnh nhau làm các cột của một ma trận $A$. Một mảnh ảnh (patch) chỉ gồm hai mẫu này, không có gì khác, là một tổ hợp của chúng: $w_1\,a_1 + w_2\,a_2 = A\,w$.

$$
A = {{ two.A | tex }} \qquad b = {{ two.b | tex }}
$$

![Hai mẫu $a_1$ (xanh dương) và $a_2$ (cam) của bạn, một mảnh của mặt phẳng chứa mọi tổ hợp của chúng (xám), và mảnh ảnh $b$ của bạn (đen), không nằm trong mặt phẳng đó. Từ mỗi đầu mũi tên có một đường nét đứt hạ xuống mặt sàn.](figure:two_given)

Mặt phẳng chứa mọi tổ hợp đó gọi là **không gian cột (column space)** của $A$. Phép khớp (fit) lấy điểm của mặt phẳng gần $b$ nhất, gọi là **mảnh ảnh khớp (fitted patch)** $p = A\,w$, và để lại phần dư (leftover) $e = b - p$. Hệ phương trình chuẩn (normal equations) $A^\top A\,w = A^\top b$ cho các lượng $w$ của một mảnh ảnh.

Lần này bạn cũng cần một ma trận $P$ duy nhất, chỉ tạo từ các mẫu, sao cho $P\,b$ là mảnh ảnh khớp **với mọi $b$**. Đó là ma trận chiếu (projection matrix) lên mặt phẳng của các cột.

## Cần nộp

- $P$: ba hàng, mỗi hàng ba ô. Bạn không cần rút gọn phân số: biểu mẫu đọc `12/16` và `3/4` là cùng một số.
- Mảnh ảnh khớp $p = P\,b$: điểm ảnh bên trái ở ô trên cùng.
- Phần dư $e = b - p$: điểm ảnh bên trái ở ô trên cùng.

<!-- hints -->
Cứ để $b$ ở dạng chữ. Khi đó $w$ bằng gì?

<!-- hint -->
Phép chia cho định thức: để đến cuối được không?
<!-- /hints -->

## Ghi chú

Một cách kiểm tra trước khi gửi: mỗi mẫu đã nằm sẵn trong mặt phẳng, nên $P\,A$ phải cho lại đúng $A$.
