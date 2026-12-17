---
title: Ba đường thẳng
label_R: "Dạng bậc thang rút gọn $R$ của $A = {{ A | tex }}$, từng phần tử như khi bạn viết trên giấy: ba hàng, mỗi hàng ba ô"
---
## Đường thẳng thành hàng

Một bộ dò đường thẳng đã chạy trên một khung hình của camera hành trình, và nó báo về ba vạch kẻ làn đường:

$$
\begin{aligned} l_1 &: \quad {{ eqs[0] }} \\ l_2 &: \quad {{ eqs[1] }} \\ l_3 &: \quad {{ eqs[2] }} \end{aligned}
$$

![Ba đường thẳng của bạn trong ảnh, $y$ hướng xuống. Hình cố ý không có số: chỗ các đường gặp nhau là thứ bạn sẽ tính.](figure:your_lines)

Như trong bài *Normals, Areas and Lines Through Points*, hãy viết một điểm ảnh $(x, y)$ thành vectơ $p = (x, y, 1)$ và đường thẳng $a x + b y + c = 0$ thành vectơ $l = (a, b, c)$. Điểm ảnh nằm trên đường thẳng khi và chỉ khi $l \cdot p = 0$.

Giờ hãy xếp ba vectơ đường thẳng thành các hàng của một ma trận:

$$
A = {{ A | tex }}
$$

Một ma trận nhân với một vectơ là một tích vô hướng cho mỗi hàng (*Where the Basis Lands*). Vậy $A p$ chứa $l_1 \cdot p$, $l_2 \cdot p$ và $l_3 \cdot p$, và phương trình

$$
A p = 0
$$

nói rằng $p$ nằm trên cả ba đường thẳng. Đó là ba phương trình cho ba thành phần của $p$. "Ba phương trình, ba ẩn" nghe như có đúng một nghiệm, nhưng ở phần mở đầu của bài bạn đã thấy cách đếm này quá thô. Điều quan trọng là có bao nhiêu phương trình nói thêm được điều gì mới, và phép khử (elimination) sẽ đếm chúng.

## Phép biến đổi hàng di chuyển đường thẳng, không di chuyển điểm

Trong bài *Three Matches, One Affine Map*, bạn dừng phép khử ở một ma trận tam giác trên: không có hai hàng nào đổi chỗ, và không hàng nào được nhân với một số. Ở đó như vậy là đủ, vì mọi phần tử trụ (pivot) đều khác không. Ở đây, một số 0 nằm ở chỗ lẽ ra là phần tử trụ lại chính là thứ bạn đang tìm. Vì vậy giờ bạn được đổi chỗ và nhân hàng với một số, và bạn luôn kết thúc ở cùng một ma trận.

Bạn được dùng ba **phép biến đổi hàng (row operation)**, theo thứ tự nào và bao nhiêu lần cũng được:

- đổi chỗ hai hàng;
- nhân một hàng với một số khác không;
- lấy một hàng trừ đi một bội của một hàng khác.

Không phép nào làm thay đổi tập nghiệm. Hãy xem chúng làm gì với các đường thẳng. Lấy ba đường thẳng đi qua điểm $(2, 3)$:

$$
x + 2y - 8 = 0 \qquad 2x + y - 7 = 0 \qquad x - 2y + 4 = 0
$$

Lấy hàng thứ hai trừ đi 2 lần hàng thứ nhất: $(2, 1, -7) - 2\,(1, 2, -8) = (0, -3, 9)$. Đó là đường thẳng $-3y + 9 = 0$, tức $y = 3$. Đây là một đường thẳng khác, nhưng nó vẫn đi qua $(2, 3)$. Lấy hàng thứ ba trừ đi hàng thứ nhất, bạn được $(0, -4, 12)$: lại chính là đường $y = 3$.

![Ví dụ. Trái: ba đường thẳng qua $(2, 3)$. Giữa: sau khi khử xong cột 1, hàng 2 và hàng 3 đều là đường $y = 3$. Phải: dạng rút gọn, hai đường $x = 2$ và $y = 3$. Mỗi bước đều giữ lại điểm $(2, 3)$.](figure:row_operations)

Một phép biến đổi hàng đổi một đường thẳng lấy một đường thẳng khác đi qua cùng những điểm đó. Một điểm nằm trên mọi đường cũ thì nằm trên mọi đường mới. Và mỗi phép biến đổi đều có thể được hoàn tác bằng một phép biến đổi hàng khác, nên cũng không có điểm mới nào chen vào.

<!-- page -->

## Phép khử kết thúc ở đâu

Một ma trận ở **dạng bậc thang rút gọn (reduced row echelon form)** khi

1. các hàng toàn số 0 của nó, nếu có, nằm ở dưới cùng;
2. trong mỗi hàng còn lại, phần tử khác không đầu tiên là số 1: đó là **phần tử trụ (pivot)** của hàng;
3. mỗi phần tử trụ nằm lệch về bên phải so với phần tử trụ của hàng phía trên;
4. phần tử trụ là phần tử khác không duy nhất trong cột của nó.

Các phép biến đổi hàng đưa mọi ma trận về một dạng như vậy, và chỉ về đúng một dạng: dù bạn làm theo thứ tự nào, bạn cũng kết thúc ở cùng một ma trận. Nó được gọi là dạng bậc thang rút gọn *của* ma trận đó, và được ký hiệu là $R$.

Một cách để đi tới đó là đi qua các cột từ trái sang phải. Bắt đầu ở hàng 1 và cột 1.

- Nhìn dọc xuống cột hiện tại, từ hàng hiện tại tới hàng cuối, để tìm một phần tử khác không.
- Nếu không có, cột này không có phần tử trụ. Sang cột tiếp theo, và vẫn ở hàng đó.
- Nếu có, đưa nó lên hàng hiện tại bằng một phép đổi chỗ, trừ khi nó đã ở đó rồi. Chia hàng cho phần tử đó, để phần tử trụ bằng 1. Rồi lấy mọi hàng khác, cả bên trên lẫn bên dưới, trừ đi các bội của hàng này cho tới khi phần còn lại của cột bằng 0. Sang hàng tiếp theo và cột tiếp theo.

## Ví dụ

Đây là một ma trận với các số khác và một kích thước khác:

$$
\begin{bmatrix} 0 & 0 & 1 & 1 \\ 2 & 4 & 2 & 8 \\ 4 & 8 & 0 & 12 \end{bmatrix}
$$

Cột 1. Hàng 1 có số 0 ở đó, còn hàng 2 có số 2, nên đổi chỗ hàng 1 và hàng 2. Chia hàng 1 mới cho 2, rồi lấy hàng 3 trừ đi 4 lần hàng đó:

$$
\begin{bmatrix} 1 & 2 & 1 & 4 \\ 0 & 0 & 1 & 1 \\ 0 & 0 & -4 & -4 \end{bmatrix}
$$

Cột 2, từ hàng 2 trở xuống: cả hai phần tử đều bằng 0, nên cột này không có phần tử trụ. Cột 3, vẫn từ hàng 2: phần tử ở đó đã là 1. Lấy hàng 1 trừ đi hàng 2, và cộng 4 lần hàng 2 vào hàng 3:

$$
\begin{bmatrix} 1 & 2 & 0 & 3 \\ 0 & 0 & 1 & 1 \\ 0 & 0 & 0 & 0 \end{bmatrix}
$$

Không còn hàng nào để làm, và cả bốn điều kiện đều thoả. Các phần tử trụ nằm ở cột 1 và cột 3.

## Nhiệm vụ

Đưa ma trận của bạn

$$
A = {{ A | tex }}
$$

về dạng bậc thang rút gọn $R$ của nó.

## Cần nộp

$R$, từng phần tử như khi bạn viết trên giấy: biểu mẫu có ba hàng, mỗi hàng ba ô, và ô nào cũng phải điền, kể cả số 0.
