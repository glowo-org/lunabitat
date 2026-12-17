---
title: Một tam giác trong không gian
label_n: "Vectơ pháp tuyến đơn vị $n$ của tam giác theo thứ tự đỉnh ${{ order | join(', ') }}$, với $A = ({{ A | join(', ') }})$, $B = ({{ B | join(', ') }})$ và $C = ({{ C | join(', ') }})$: các thành phần $x$, $y$, $z$ từ trên xuống dưới"
label_area: "Diện tích tam giác $ABC$"
---
Hãy nhìn hai mũi tên $a$ và $b$ xuất phát từ cùng một điểm. Cùng nhau, chúng tạo thành một hình bình hành. **Tích có hướng** (cross product) $a \times b$ là một mũi tên thứ ba, dựng thẳng đứng lên từ hình bình hành đó.

![Hai mũi tên $a = (1, 2, 0)$ và $b = (0, 2, 1)$, hình bình hành chúng tạo thành (màu tím), và $a \times b = (2, -1, 2)$ dựng đứng trên nó. Đổi chỗ hai vectơ, bạn được $b \times a$ (nét đứt): cùng mũi tên đó nhưng chỉ theo hướng ngược lại.](figure:cross_example)

Bạn tính nó từ các thành phần của $a$ và $b$:

$$
a \times b = \begin{bmatrix} a_2 b_3 - a_3 b_2 \\ a_3 b_1 - a_1 b_3 \\ a_1 b_2 - a_2 b_1 \end{bmatrix}
$$

Hãy để ý các chỉ số đi vòng tròn, $1 \to 2 \to 3 \to 1$. Thành phần thứ nhất dùng thành phần 2 và 3 của $a$ và $b$, thành phần thứ hai dùng 3 và 1, thành phần thứ ba dùng 1 và 2.

Mũi tên bạn nhận được có ba tính chất.

- **Nó vuông góc với $a$ và với $b$.** Nên $(a \times b) \cdot a = 0$ và $(a \times b) \cdot b = 0$. Hai tích vô hướng này kiểm tra được mọi tích có hướng bạn tính. Chúng bắt được lỗi hay gặp nhất: sai dấu ở thành phần giữa.
- **Độ dài của nó là một diện tích.** $\lVert a \times b \rVert$ là diện tích hình bình hành có hai cạnh $a$ và $b$. Hai mũi tên song song không tạo ra diện tích nào, nên tích có hướng của chúng là vectơ không.
- **Hướng của nó phụ thuộc vào thứ tự.** Có hai hướng vuông góc với hình bình hành, mỗi hướng ở một phía. $a \times b$ là hướng làm cho điều này đúng: nhìn xuống từ đầu mũi tên $a \times b$, vòng quay ngắn từ $a$ sang $b$ đi ngược chiều kim đồng hồ. Đổi chỗ hai vectơ, bạn được phía bên kia: $b \times a = -(a \times b)$.

Tính chất thứ ba là **quy tắc bàn tay phải** (right-hand rule). Nó đúng trong một hệ toạ độ thuận (right-handed), hệ thông dụng và cũng là hệ của checkpoint này: vẽ $x$ hướng sang phải và $y$ hướng lên trên một tờ giấy, khi đó $z$ chỉ ra khỏi tờ giấy, về phía bạn.

## Vectơ pháp tuyến của một tam giác

Trong đồ hoạ và trong thị giác 3D, một bề mặt là một lưới tam giác (mesh). Mỗi tam giác phải cho biết nó quay mặt về hướng nào, và nó cho biết điều đó bằng thứ tự các đỉnh. Với thứ tự đỉnh $X, Y, Z$, lấy hai cạnh xuất phát từ $X$ và nhân có hướng chúng theo đúng thứ tự đó. Rồi chia cho độ dài để kết quả dài đúng 1. Đó là **vectơ pháp tuyến** (normal) của tam giác:

$$
n = \frac{(Y - X) \times (Z - X)}{\lVert (Y - X) \times (Z - X) \rVert}
$$

Nhìn từ phía mà $n$ chỉ tới, các đỉnh $X$, $Y$, $Z$ đi vòng ngược chiều kim đồng hồ. Và tam giác là một nửa hình bình hành tạo bởi hai cạnh của nó.

## Tam giác của bạn

$$
A = ({{ A | join(', ') }}) \qquad B = ({{ B | join(', ') }}) \qquad C = ({{ C | join(', ') }})
$$

Thứ tự đỉnh của bạn là **${{ order | join(', ') }}$**, nên trong công thức trên $X = {{ order[0] }}$, $Y = {{ order[1] }}$ và $Z = {{ order[2] }}$.

![Tam giác của bạn. Mũi tên xanh lam và mũi tên cam là hai cạnh xuất phát từ ${{ order[0] }}$: ${{ order[1] }} - {{ order[0] }}$ và ${{ order[2] }} - {{ order[0] }}$.](figure:your_triangle)

## Nhiệm vụ

1. Tính vectơ pháp tuyến đơn vị $n$ của tam giác theo thứ tự đỉnh ${{ order | join(', ') }}$.
2. Tính diện tích tam giác.

## Cần nộp

- $n$: các thành phần $x$, $y$ và $z$, từ trên xuống dưới. Dấu là quan trọng: $-n$ là vectơ pháp tuyến của mặt kia.
- Diện tích tam giác: một con số.

Bạn có thể gõ dạng chính xác, chẳng hạn `2/3` hoặc `sqrt(2)`.

## Ví dụ

Các điểm khác, với thứ tự đỉnh $A, B, C$: $A = (1, 0, 1)$, $B = (2, 2, 1)$, $C = (1, 2, 2)$. Hai cạnh xuất phát từ $A$ là $B - A = (1, 2, 0)$ và $C - A = (0, 2, 1)$, chính là hai mũi tên của hình đầu tiên. (Ở đây chúng được viết thành hàng cho gọn.)

$$
(B - A) \times (C - A) = \begin{bmatrix} 2 \cdot 1 - 0 \cdot 2 \\ 0 \cdot 0 - 1 \cdot 1 \\ 1 \cdot 2 - 2 \cdot 0 \end{bmatrix} = \begin{bmatrix} 2 \\ -1 \\ 2 \end{bmatrix}
$$

Kiểm tra: $(2, -1, 2) \cdot (1, 2, 0) = 0$ và $(2, -1, 2) \cdot (0, 2, 1) = 0$. Độ dài là $\sqrt{4 + 1 + 4} = 3$, nên $n = \left(\tfrac{2}{3}, -\tfrac{1}{3}, \tfrac{2}{3}\right)$, và diện tích là một nửa của 3: $\tfrac{3}{2}$.
