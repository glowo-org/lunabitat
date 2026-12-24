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

**Không gian null (null space)** của một ma trận $A$ là tập mọi vectơ $x$ có $Ax = 0$: tất cả những gì $A$ đưa về 0. Đó là phần tự do mà các phương trình còn để lại.

Mọi tổ hợp của các vectơ trong không gian null cũng nằm trong đó. Vậy nó chỉ gồm vectơ không, hoặc là cả một đường thẳng qua gốc toạ độ, hoặc cả một mặt phẳng qua gốc toạ độ, hoặc một thứ lớn hơn khi có nhiều chiều hơn.

![Những hình dạng mà một không gian null có thể có, trong không gian của ba ẩn. Một đường thẳng qua gốc là mọi bội của một vectơ; một mặt phẳng qua gốc là mọi tổ hợp của hai vectơ.](figure:null_shapes)

Bạn mô tả nó bằng một **cơ sở (basis)**: vài vectơ của nó, không vectơ nào là tổ hợp của các vectơ còn lại, và các tổ hợp của chúng cho ra cả không gian. Số vectơ trong một cơ sở là **số chiều (dimension)** của không gian null.

Một ma trận và dạng bậc thang rút gọn của nó có cùng không gian null, mà dạng rút gọn thì dễ đọc hơn. Ẩn nào có cột không chứa phần tử trụ thì gọi là **biến tự do (free variable)**: nó nhận giá trị nào cũng được, rồi các hàng cho bạn các ẩn có phần tử trụ. Vậy mỗi cách chọn giá trị cho các biến tự do cho ra một vectơ của không gian null.

## Ba không gian null

**Ba đường thẳng.** Không gian null của $A$ chứa mọi vectơ $p$ có $l_1 \cdot p = 0$, $l_2 \cdot p = 0$ và $l_3 \cdot p = 0$.

**Một đường thẳng.** Lấy riêng $l_1$, coi nó là một ma trận chỉ có một hàng:

$$
\begin{bmatrix} {{ A[0] | join(' & ') }} \end{bmatrix}
$$

Không gian null của nó chứa mọi vectơ $p$ có $l_1 \cdot p = 0$.

**Ba điểm trong không gian.** Một camera độ sâu đã đo được ba điểm $(X, Y, Z)$:

$$
P_1 = ({{ pts[0] | join(', ') }}) \qquad P_2 = ({{ pts[1] | join(', ') }}) \qquad P_3 = ({{ pts[2] | join(', ') }})
$$

Một mặt phẳng trong không gian được viết giống một đường thẳng trong ảnh, thêm một số hạng: ${a X + b Y + c Z + d = 0}$. Hãy viết mặt phẳng thành $\pi = (a, b, c, d)$ và mỗi điểm thành $(X, Y, Z, 1)$. Điểm nằm trên mặt phẳng khi và chỉ khi tích vô hướng của hai vectơ này bằng 0. Xếp ba điểm thành các hàng:

$$
M = {{ M | tex }}
$$

Không gian null của $M$ chứa mọi mặt phẳng $\pi$ đi qua cả ba điểm. Ma trận này chưa được rút gọn.

## Cần nộp

Một cơ sở cho mỗi không gian null trong ba không gian trên. Trong mỗi ô, mỗi vectơ nằm trên một hàng riêng, các thành phần cách nhau bằng dấu cách. Một cơ sở có bao nhiêu vectơ cũng là một phần của đáp án.

Mọi cơ sở của đúng không gian null đều được chấp nhận. Vì vậy bạn có thể nhân một vectơ với một số để khử mẫu.

<!-- hints -->
Viết các hàng của $R$ thành phương trình ba ẩn?

<!-- hint -->
Hai biến tự do: mọi bội của một vectơ đã đủ chưa?
<!-- /hints -->
