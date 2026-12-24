---
title: Ba đường thẳng
label_R: "Dạng bậc thang rút gọn $R$ của $A = {{ A | tex }}$, từng phần tử như khi bạn viết trên giấy: ba hàng, mỗi hàng ba ô"
---
Một bộ dò đường thẳng đã chạy trên một khung hình của một camera quan sát mặt đường, và nó báo về ba vạch kẻ làn đường:

$$
\begin{aligned} l_1 &: \quad {{ eqs[0] }} \\ l_2 &: \quad {{ eqs[1] }} \\ l_3 &: \quad {{ eqs[2] }} \end{aligned}
$$

![Ba đường thẳng của bạn trong ảnh, $y$ hướng xuống. Hình cố ý không có số: chỗ các đường gặp nhau là thứ bạn sẽ tính.](figure:your_lines)

Hãy viết điểm ảnh $(x, y)$ thành vectơ $p = (x, y, 1)$ và đường thẳng $a x + b y + c = 0$ thành vectơ $l = (a, b, c)$. Điểm ảnh nằm trên đường thẳng khi và chỉ khi $l \cdot p = 0$. Giờ hãy xếp ba đường thẳng thành các hàng của một ma trận:

$$
A = {{ A | tex }}
$$

Khi đó phương trình $A p = 0$ nói rằng $p$ nằm trên cả ba đường. "Ba phương trình, ba ẩn" nghe như có đúng một nghiệm. Nhưng điều quan trọng là có bao nhiêu phương trình nói thêm được điều gì mới, và phép khử sẽ đếm chúng.

## Dạng bậc thang rút gọn

Bài *Three Matches, One Affine Map* dừng phép khử ở một ma trận tam giác trên. Ở đây bạn khử tới cùng. Bạn được dùng ba **phép biến đổi hàng (row operation)**, theo thứ tự nào và bao nhiêu lần cũng được:

- đổi chỗ hai hàng;
- nhân một hàng với một số khác không;
- lấy một hàng trừ đi một bội của một hàng khác.

Không phép nào làm thay đổi các nghiệm của $A p = 0$. Đích đến là **dạng bậc thang rút gọn (reduced row echelon form)** $R$, trong đó

1. các hàng toàn số 0, nếu có, nằm ở dưới cùng;
2. trong mỗi hàng còn lại, phần tử khác không đầu tiên là số 1: đó là **phần tử trụ (pivot)** của hàng;
3. mỗi phần tử trụ nằm lệch về bên phải so với phần tử trụ của hàng phía trên;
4. phần tử trụ là phần tử khác không duy nhất trong cột của nó.

Dù làm theo thứ tự nào, bạn cũng kết thúc ở cùng một $R$. Đây là một ma trận có kích thước khác, cùng với $R$ của nó:

$$
\begin{bmatrix} 0 & 0 & 1 & 1 \\ 2 & 4 & 2 & 8 \\ 4 & 8 & 0 & 12 \end{bmatrix} \quad \longrightarrow \quad \begin{bmatrix} 1 & 2 & 0 & 3 \\ 0 & 0 & 1 & 1 \\ 0 & 0 & 0 & 0 \end{bmatrix}
$$

Một cột có thể không có phần tử trụ nào, như cột 2 và cột 4 ở đây. Khi đó phần tử trụ tiếp theo nằm ở một cột xa hơn về bên phải.

## Cần nộp

Dạng bậc thang rút gọn $R$ của ma trận $A$ của bạn, từng phần tử như khi bạn viết trên giấy: biểu mẫu có ba hàng, mỗi hàng ba ô, và ô nào cũng phải điền, kể cả số 0.
