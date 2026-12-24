---
title: Một phần tử còn bỏ ngỏ
label_det: "Định thức của $H = {{ open.H | tex }}$ với $k = {{ open.k0 }}$"
label_k: "Giá trị của $k$ làm $H$ suy biến"
label_v: "Với giá trị đó của $k$ trong $H$: một vectơ $v$, khác vectơ không, có $Hv = 0$, ba phần tử của nó từ trên xuống dưới. Mọi bội khác không đều được chấp nhận"
---
Một ma trận ba hàng ba cột ánh xạ không gian vào không gian. Nó biến khối lập phương đơn vị thành hình hộp xiên dựng trên ba cột của nó. **Định thức (determinant)** của nó là thể tích của hình hộp đó, kèm dấu, và ma trận nhân mọi thể tích với con số này.

## Thể tích của một hình hộp xiên

![Hình hộp dựng trên $a$, $b$ và $c$. Tích có hướng $b \times c$ (tím) vuông góc với đáy (xám), và đường nét đứt là chiều cao.](figure:slanted_box)

Thể tích bằng diện tích đáy nhân chiều cao. [Tích có hướng (cross product)](concept:cross-product) $b \times c$ vuông góc với đáy, và độ dài của nó bằng diện tích đáy. Lấy tích vô hướng (dot product) với $a$ là nhân diện tích đó với khoảng mà $a$ vươn theo hướng $b \times c$, tức chiều cao:

$$
\text{thể tích, kèm dấu} = a \cdot (b \times c)
$$

Con số này là **tích hỗn tạp (triple product)** của $a$, $b$ và $c$. Có hai điều cần biết về nó, ở đây không chứng minh:

- Mặt nào của hình hộp cũng có thể làm đáy: $a \cdot (b \times c) = b \cdot (c \times a) = c \cdot (a \times b)$. Đổi chỗ hai trong ba vectơ thì chỉ đổi dấu, ngoài ra không đổi gì.
- Ba **hàng** của một ma trận cho cùng một con số như ba cột của nó.

Vậy, gọi $r_1$, $r_2$ và $r_3$ là các hàng của một ma trận $H$:

$$
\det H = r_1 \cdot (r_2 \times r_3)
$$

Khi định thức bằng 0, hình hộp bị dẹt. Ma trận ép cả không gian vào một mặt phẳng, hoặc còn nhỏ hơn nữa, và nhiều điểm rơi vào cùng một chỗ. Ma trận như vậy không có ma trận nghịch đảo, và được gọi là ma trận **suy biến (singular)**.

## Ma trận của bạn

Hai bức ảnh chụp cùng một cảnh phẳng, chẳng hạn một tấm áp phích, liên hệ với nhau qua một ma trận ba hàng ba cột. *Homography from Point Matches* ước lượng ma trận đó từ các cặp điểm ghép. Giả sử chương trình ước lượng đã chốt được tám trong chín phần tử, nhưng còn một phần tử, $k$, vẫn thay đổi sau mỗi vòng lặp:

$$
H = {{ open.H | tex }}
$$

Lúc này, $k = {{ open.k0 }}$.

## Cần nộp

- Định thức của $H$ với $k = {{ open.k0 }}$, kèm dấu của nó.
- Giá trị của $k$ làm $H$ suy biến.
- Khi bạn đặt giá trị đó vào $H$, ma trận đưa một vectơ nào đó khác vectơ không về vectơ không: $Hv = 0$. Cho một $v$ như vậy, ba phần tử của nó từ trên xuống dưới. Mọi bội khác không của một đáp án đúng đều được chấp nhận.

## Ghi chú

Các phần tử của $Hv$ là tích vô hướng của $v$ với ba hàng của $H$. Vậy $Hv = 0$ đòi hỏi gì ở $v$? Có một phép toán trên trang này tạo ra đúng loại vectơ đó.
