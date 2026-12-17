---
title: Một phần tử còn bỏ ngỏ
label_det: "Định thức của $H = {{ open.H | tex }}$ với $k = {{ open.k0 }}$"
label_k: "Giá trị của $k$ làm $H$ suy biến"
label_v: "Với giá trị đó của $k$ trong $H$: một vectơ $v$, khác vectơ không, có $Hv = 0$, ba phần tử của nó từ trên xuống dưới. Mọi bội khác không đều được chấp nhận"
---
## Ba hàng, ba cột

Một ma trận ba hàng ba cột ánh xạ không gian vào không gian. Trong mặt phẳng, định thức nhân diện tích; trong không gian, nó nhân thể tích. Ma trận đưa khối lập phương đơn vị, với các cạnh $e_1$, $e_2$ và $e_3$, thành một hình hộp xiên có ba cột của ma trận làm cạnh. **Định thức (determinant)** là thể tích của hình hộp đó, kèm theo dấu, và ma trận nhân mọi thể tích với nó.

## Thể tích của một hình hộp xiên

Hãy nhìn một hình hộp có các cạnh $a$, $b$ và $c$: ba vectơ xuất phát từ cùng một đỉnh.

![Hình hộp dựng trên $a$, $b$ và $c$. Đáy của nó là hình bình hành dựng trên $b$ và $c$ (xám). Tích có hướng $b \times c$ (tím) vuông góc với đáy. Chiều cao là khoảng $a$ vươn lên phía trên đáy (nét đứt).](figure:slanted_box)

Thể tích của nó bằng diện tích đáy nhân chiều cao. *Normals, Areas and Lines Through Points* đã tìm ra một vectơ chứa cả hai thứ bạn cần, đó là tích có hướng (cross product)

$$
b \times c = \begin{bmatrix} b_2 c_3 - b_3 c_2 \\ b_3 c_1 - b_1 c_3 \\ b_1 c_2 - b_2 c_1 \end{bmatrix}
$$

Nó vuông góc với đáy, và độ dài của nó là diện tích đáy. Chiều cao là khoảng $a$ vươn theo hướng vuông góc đó. Tích vô hướng (dot product) nhân đúng hai thứ này: độ dài của một vectơ và khoảng vươn của vectơ kia dọc theo nó.

$$
\text{thể tích, kèm dấu} = a \cdot (b \times c)
$$

Con số này là **tích hỗn tạp (triple product)** của $a$, $b$ và $c$. Nó dương khi $a$ nằm về phía của đáy mà $b \times c$ chỉ tới, và âm khi $a$ nằm ở phía bên kia.

Hai sự thật về nó, không chứng minh:

- Mặt nào của hình hộp cũng có thể làm đáy: $a \cdot (b \times c) = b \cdot (c \times a) = c \cdot (a \times b)$. Đổi chỗ hai trong ba vectơ chỉ đổi dấu, không đổi gì khác.
- Ba **hàng** của một ma trận cho cùng con số với ba cột của nó. Trong mặt phẳng bạn thấy được điều này: $ad - bc$ giữ nguyên khi $b$ và $c$ đổi chỗ cho nhau.

Vậy, gọi $r_1$, $r_2$ và $r_3$ là các hàng của một ma trận $H$:

$$
\det H = r_1 \cdot (r_2 \times r_3)
$$

## Suy biến

![Vẫn $b$ và $c$ đó, nhưng giờ $a$ nằm trong mặt phẳng của chúng. Hình hộp dẹt: nó có đáy mà không có chiều cao, và thể tích của nó bằng 0.](figure:flat_box)

Khi định thức bằng 0, hình hộp dẹt. Ma trận ép cả không gian vào một mặt phẳng, hoặc vào thứ còn nhỏ hơn nữa, và mọi thể tích thành 0. Không gì hoàn tác được việc đó, vì nhiều điểm đã rơi vào cùng một chỗ. Ma trận như vậy không có ma trận nghịch đảo, và nó được gọi là **suy biến (singular)**.

## Ma trận của bạn

Hai bức ảnh chụp một cảnh phẳng, chẳng hạn một tấm áp phích hay một mặt tiền, liên hệ với nhau qua một ma trận ba hàng ba cột tác động lên các pixel viết dưới dạng $(x, y, 1)$. *Homography from Point Matches* ước lượng một ma trận như vậy từ các cặp điểm ghép. Giả sử một bộ ước lượng đã chốt được tám trong chín phần tử, nhưng còn một phần tử, $k$, vẫn thay đổi từ vòng lặp này sang vòng lặp khác:

$$
H = {{ open.H | tex }}
$$

Lúc này, $k = {{ open.k0 }}$.

## Nhiệm vụ

1. Tìm định thức của $H$ với $k = {{ open.k0 }}$.
2. Tìm giá trị của $k$ làm $H$ suy biến.
3. Đặt giá trị đó vào $H$. Khi đó ma trận đưa một vectơ nào đó khác vectơ không về không: $Hv = 0$. Tìm một $v$ như vậy.

## Cần nộp

- Định thức với $k = {{ open.k0 }}$, kèm dấu của nó.
- Giá trị của $k$ làm $H$ suy biến.
- $v$, ba phần tử của nó từ trên xuống dưới. Mọi bội khác không của một đáp án đúng đều đúng, và đều được chấp nhận. Vectơ không thì không.

## Ghi chú

Theo *Where the Basis Lands*, các phần tử của $Hv$ là tích vô hướng của $v$ với ba hàng của $H$. Vậy $Hv = 0$ đòi hỏi gì ở $v$? Có một phép toán trên trang này tạo ra đúng loại vectơ đó.
