---
title: Một tam giác trong không gian
label_n: "Vectơ pháp tuyến đơn vị $n$ của tam giác theo thứ tự đỉnh ${{ order | join(', ') }}$, với $A = ({{ A | join(', ') }})$, $B = ({{ B | join(', ') }})$ và $C = ({{ C | join(', ') }})$: các thành phần $x$, $y$, $z$ từ trên xuống dưới"
label_area: "Diện tích tam giác $ABC$"
---
Hai mũi tên $a$ và $b$ xuất phát từ cùng một điểm tạo thành một hình bình hành. **Tích có hướng (cross product)** $a \times b$ của chúng là mũi tên thứ ba, dựng vuông góc trên hình bình hành đó:

$$
a \times b = \begin{bmatrix} a_2 b_3 - a_3 b_2 \\ a_3 b_1 - a_1 b_3 \\ a_1 b_2 - a_2 b_1 \end{bmatrix}
\qquad \qquad
\begin{bmatrix} 1 \\ 2 \\ 0 \end{bmatrix} \times \begin{bmatrix} 0 \\ 2 \\ 1 \end{bmatrix} = \begin{bmatrix} 2 \cdot 1 - 0 \cdot 2 \\ 0 \cdot 0 - 1 \cdot 1 \\ 1 \cdot 2 - 2 \cdot 0 \end{bmatrix} = \begin{bmatrix} 2 \\ -1 \\ 2 \end{bmatrix}
$$

![Ví dụ trên: $a = (1, 2, 0)$ và $b = (0, 2, 1)$, hình bình hành của chúng (tím), và $a \times b = (2, -1, 2)$ dựng trên đó. Đổi chỗ hai vectơ, bạn được $b \times a$ (nét đứt).](figure:cross_example)

- **Nó vuông góc với $a$ và với $b$.** Vì thế tích vô hướng của nó với mỗi vectơ đều bằng 0. Lần nào tính xong bạn cũng nên thử lại như vậy: phép thử này bắt được lỗi hay gặp nhất, sai dấu ở thành phần giữa.
- **Độ dài của nó là một diện tích**: $\lVert a \times b \rVert$ là diện tích của hình bình hành.
- **Hướng của nó phụ thuộc vào thứ tự.** Nhìn từ đầu mũi tên $a \times b$ xuống, vòng quay ngắn từ $a$ sang $b$ ngược chiều kim đồng hồ. Đổi chỗ hai vectơ, bạn được hướng ngược lại: $b \times a = -(a \times b)$.

Tính chất thứ ba là **quy tắc bàn tay phải (right-hand rule)**. Nó đúng trong hệ toạ độ thuận (right-handed), như ở đây: vẽ $x$ sang phải và $y$ lên trên một tờ giấy, thì $z$ chỉ ra khỏi tờ giấy, về phía bạn.

## Vectơ pháp tuyến của một tam giác

Một mô hình 3D lưu bề mặt thành nhiều tam giác, và thứ tự các đỉnh của mỗi tam giác cho biết nó quay mặt về hướng nào. Với thứ tự đỉnh $X, Y, Z$, lấy tích có hướng của hai cạnh xuất phát từ $X$, theo đúng thứ tự đó, rồi chia kết quả cho độ dài của nó để được một vectơ dài đúng 1. Đó là **vectơ pháp tuyến đơn vị (unit normal)** của tam giác:

$$
n = \frac{(Y - X) \times (Z - X)}{\lVert (Y - X) \times (Z - X) \rVert}
$$

## Tam giác của bạn

$$
A = ({{ A | join(', ') }}) \qquad B = ({{ B | join(', ') }}) \qquad C = ({{ C | join(', ') }})
$$

Thứ tự đỉnh của bạn là **${{ order | join(', ') }}$**, nên $X = {{ order[0] }}$, $Y = {{ order[1] }}$ và $Z = {{ order[2] }}$.

![Tam giác của bạn. Mũi tên xanh dương và mũi tên cam là hai cạnh xuất phát từ ${{ order[0] }}$: ${{ order[1] }} - {{ order[0] }}$ và ${{ order[2] }} - {{ order[0] }}$.](figure:your_triangle)

## Cần nộp

- Vectơ pháp tuyến đơn vị $n$ của tam giác theo thứ tự đỉnh ${{ order | join(', ') }}$: các thành phần $x$, $y$ và $z$, từ trên xuống dưới. Phải đúng cả dấu: $-n$ là vectơ pháp tuyến của mặt bên kia.
- Diện tích của tam giác: một số.

Bạn có thể gõ dạng chính xác, chẳng hạn `2/3` hoặc `sqrt(2)`.
