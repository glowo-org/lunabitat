---
title: Bị đưa về 0
label_point: "Một cơ sở của không gian null của $A = {{ A | tex }}$, ba đường thẳng của checkpoint 1: mỗi vectơ trên một hàng riêng, ba thành phần"
label_line: "Một cơ sở của không gian null của $\begin{bmatrix} {{ A[0] | join(' & ') }} \end{bmatrix}$, ma trận chỉ có một hàng là $l_1$: mỗi vectơ trên một hàng riêng, ba thành phần"
label_planes: "Một cơ sở của không gian null của $M = {{ M | tex }}$, ba điểm trong không gian: mỗi vectơ trên một hàng riêng, bốn thành phần"
---
Từ checkpoint 1 bạn có

$$
A = {{ A | tex }} \qquad R = {{ show.R | tex }}
$$

## Không gian null

**Không gian null (null space)** của một ma trận $A$ là tập mọi vectơ $x$ có $Ax = 0$: tất cả những gì $A$ đưa về 0.

Vectơ không luôn nằm trong đó. Và nếu $x$ và $x'$ nằm trong đó thì tổng của chúng và mọi bội của chúng cũng vậy, vì $A(x + x') = Ax + Ax'$ và $A(t\,x) = t\,Ax$. Vậy một không gian null không bao giờ chỉ là "vài vectơ". Nó là riêng vectơ không, hoặc cả một đường thẳng qua gốc toạ độ, hoặc cả một mặt phẳng qua gốc toạ độ, hoặc một thứ lớn hơn trong nhiều chiều hơn.

![Những hình dạng mà một không gian null có thể có, trong không gian của ba ẩn. Một đường thẳng qua gốc là mọi bội của một vectơ; một mặt phẳng qua gốc là mọi tổ hợp của hai vectơ.](figure:null_shapes)

Bạn mô tả một tập như vậy bằng một **cơ sở (basis)**: vài vectơ của nó, không vectơ nào là tổ hợp của các vectơ còn lại, mà các tổ hợp của chúng cho ra cả tập. Số vectơ trong một cơ sở là **số chiều (dimension)** của không gian null. Một đường thẳng qua gốc có cơ sở gồm một vectơ, và một mặt phẳng có cơ sở gồm hai vectơ.

Các phép biến đổi hàng không làm thay đổi tập nghiệm của $Ax = 0$. Vậy một ma trận và dạng bậc thang rút gọn của nó có cùng không gian null, và dạng rút gọn cho bạn đọc thẳng ra không gian đó.

## Đọc ra

Lấy $R$ của ví dụ ở checkpoint 1, và gọi bốn ẩn là $x_1$ tới $x_4$:

$$
\begin{bmatrix} 1 & 2 & 0 & 3 \\ 0 & 0 & 1 & 1 \\ 0 & 0 & 0 & 0 \end{bmatrix}
$$

**Biến trụ và biến tự do.** Cột 1 và cột 3 có phần tử trụ, nên $x_1$ và $x_3$ là các biến trụ (pivot variable). Các cột còn lại thuộc về các biến tự do (free variable), $x_2$ và $x_4$.

**Một phương trình cho mỗi biến trụ.** Một hàng có phần tử trụ chứa đúng một biến trụ. Giải hàng đó theo biến này:

$$
x_1 = -2\,x_2 - 3\,x_4 \qquad x_3 = -x_4
$$

Các biến tự do nhận giá trị nào cũng được, và các biến trụ được suy ra từ chúng.

**Một nghiệm đặc biệt cho mỗi biến tự do.** Cho biến tự do đó bằng 1 và các biến tự do khác bằng 0:

$$
(x_2, x_4) = (1, 0) \ \text{cho} \ \begin{bmatrix} -2 \\ 1 \\ 0 \\ 0 \end{bmatrix} \qquad (x_2, x_4) = (0, 1) \ \text{cho} \ \begin{bmatrix} -3 \\ 0 \\ -1 \\ 1 \end{bmatrix}
$$

Mọi nghiệm đều bằng $x_2$ lần vectơ thứ nhất cộng $x_4$ lần vectơ thứ hai, và không vectơ nào là bội của vectơ kia. Vậy các nghiệm đặc biệt (special solution) là một cơ sở của không gian null, mà ở đây có số chiều bằng 2.

Một ma trận có phần tử trụ ở mọi cột thì không có biến tự do nào, và không gian null của nó chỉ có vectơ không. Không ma trận nào trong ba ma trận dưới đây như vậy.

<!-- page -->

## Ba không gian null

**Ba đường thẳng.** Một vectơ $p$ có $Ap = 0$ nằm trên cả ba vạch kẻ làn đường. Không gian null của $A$ chứa mọi vectơ như vậy.

![Ba đường thẳng của bạn, giống như ở checkpoint 1.](figure:your_lines)

**Một đường thẳng.** Lấy riêng $l_1$, coi nó là một ma trận chỉ có một hàng:

$$
\begin{bmatrix} {{ A[0] | join(' & ') }} \end{bmatrix}
$$

Không gian null của nó chứa mọi vectơ $p$ có $l_1 \cdot p = 0$.

**Ba điểm trong không gian.** Một camera độ sâu đã hiệu chỉnh cho biết, với mỗi điểm ảnh nó đo được, điểm trong không gian mà điểm ảnh đó nhìn thấy: ba toạ độ $(X, Y, Z)$. Trong ảnh, một đường thẳng là $a x + b y + c = 0$. Trong không gian, một mặt phẳng được viết theo cùng cách đó, thêm một số hạng:

$$
a X + b Y + c Z + d = 0
$$

Viết mặt phẳng thành vectơ $\pi = (a, b, c, d)$ và điểm thành $(X, Y, Z, 1)$. Điểm nằm trên mặt phẳng khi và chỉ khi tích vô hướng của hai vectơ này bằng 0, và mọi bội khác không của $\pi$ đều là cùng một mặt phẳng. Camera của bạn cho ba điểm như vậy:

$$
P_1 = ({{ pts[0] | join(', ') }}) \qquad P_2 = ({{ pts[1] | join(', ') }}) \qquad P_3 = ({{ pts[2] | join(', ') }})
$$

Xếp chúng, mỗi điểm kèm số 1 của nó, thành các hàng của một ma trận:

$$
M = {{ M | tex }}
$$

Khi đó $M \pi = 0$ nói rằng mặt phẳng $\pi$ đi qua cả ba điểm, và không gian null của $M$ chứa mọi $\pi$ như vậy. Chưa ai rút gọn ma trận này: đó là một phần việc của bạn.

## Nhiệm vụ

Tìm một cơ sở cho mỗi không gian null trong ba không gian trên.

## Cần nộp

Ba cơ sở. Trong mỗi ô, mỗi vectơ nằm trên một hàng riêng, các thành phần cách nhau bằng dấu cách. Một cơ sở có bao nhiêu vectơ cũng là một phần của đáp án.

Mọi cơ sở của đúng không gian null đều được chấp nhận. Vì vậy bạn có thể nhân một vectơ với một số để khử mẫu, và các vectơ không nhất thiết phải là các nghiệm đặc biệt.
