---
title: Hệ phương trình chuẩn
label_N: "$A^\top A$ cho bốn điểm của bạn, trong đó hàng $i$ của $A$ là $(x_i, 1)$"
label_r: "$A^\top b$, trong đó $b$ chứa bốn giá trị $y_i$ của bạn: thành phần thứ nhất ở ô trên, thành phần thứ hai ở ô dưới"
---
## Bốn điểm cạnh

Một camera nhìn vào một con đường. Một bộ dò cạnh (edge detector) đi xuống theo bốn cột của ảnh. Ở mỗi cột $x_i$, nó báo hàng $y_i$ nơi nó gặp mép của một vạch kẻ làn đường:

{% for q in pts -%}
- ở cột $x = {{ q[0] }}$, mép nằm ở hàng $y = {{ q[1] }}${{ ";" if not loop.last else "." }}
{% endfor %}
![Bốn điểm cạnh của bạn trong ảnh, mỗi điểm kèm $(x, y)$ của nó. Hãy nhớ rằng $y$ tăng khi đi xuống.](figure:edge_points)

Vạch kẻ thẳng, nên mép của nó lẽ ra phải là một đường thẳng

$$
y = m\,x + q
$$

Ở đây $m$ là hệ số góc (slope): mép đi xuống bao nhiêu hàng khi sang một cột kế tiếp. Còn $q$ là tung độ gốc (intercept): hàng mà đường thẳng cắt cột $x = 0$.

Mỗi điểm lẽ ra phải thoả $m\,x_i + q = y_i$. Bốn điểm của bạn cho

$$
\begin{aligned} {{ line.eqs | join(' \\\\ ') }} \end{aligned}
$$

Đó là bốn phương trình cho hai ẩn. Hai điểm là đủ để xác định một đường thẳng, và hai điểm còn lại sẽ không nằm trên nó.

## Mỗi phép đo một hàng, mỗi ẩn một cột

Hãy viết các phương trình thành một phương trình ma trận, $A\,w = b$. Các ẩn được đặt vào vectơ $w = (m, q)$. Mỗi phương trình trở thành một hàng của $A$: trước tiên là số đứng trước $m$, rồi đến số đứng trước $q$, tức là 1. Các hàng đo được đặt vào $b$.

Đây là một trường hợp nhỏ hơn, chỉ với ba điểm: $(0, 1)$, $(1, 1)$ và $(2, 4)$.

![Ba điểm của ví dụ viết thành một hệ. Cột thứ nhất của $A$ nhân với $m$ và chứa các $x_i$ (xanh dương). Cột thứ hai nhân với $q$ và chỉ chứa số 1 (cam). Vectơ $b$ chứa các $y_i$ đo được.](figure:example_system)

Hãy nhìn $A$ từng cột một, như trong bài *Where the Basis Lands*: $A\,w$ là $m$ lần cột thứ nhất cộng $q$ lần cột thứ hai. Ở checkpoint 1 chỉ có một cột, $a$, và bạn chỉ có thể trượt dọc theo nó. Giờ có hai cột, và $A\,w$ có thể là bất kỳ tổ hợp nào của chúng. Nhưng $b$ có nhiều thành phần hơn số cột, và tổ hợp của hai cột không với tới được mọi vectơ như vậy. Nên lại có một phần dư (leftover):

$$
e = b - A\,w
$$

Nó có một thành phần cho mỗi điểm, $e_i = y_i - (m\,x_i + q)$: hàng đo được trừ đi hàng của đường thẳng tại cột đó.

<!-- page -->

## Trực giao với mọi cột

Ở checkpoint 1, phần dư ngắn nhất khi nó trực giao (orthogonal) với $a$. Với hai cột, quy tắc vẫn vậy, một lần cho mỗi cột:

**Phần dư ngắn nhất khi nó trực giao với mọi cột của $A$.**

Lý do như sau. Giả sử phần dư vẫn còn một phần dọc theo một cột nào đó. Khi đó bạn có thể thay đổi ẩn của cột đó một chút, bỏ đi phần ấy, và phần dư sẽ ngắn hơn.

Lấy tích vô hướng (dot product) với mọi cột của $A$ chính là việc $A^\top$ làm: các hàng của $A^\top$ là các cột của $A$. Vậy quy tắc được viết là

$$
A^\top (b - A\,w) = 0
$$

Nhân ra, rồi chuyển số hạng chứa $w$ sang vế kia:

$$
A^\top A\,w = A^\top b
$$

Đây là **hệ phương trình chuẩn (normal equations)**. "Normal" là một từ cũ có nghĩa là "vuông góc". Mỗi ẩn có một phương trình: ở đây là hai, dù có bao nhiêu điểm đi nữa. Với một cột duy nhất $a$, chúng chính là phương trình của checkpoint 1, $(a \cdot a)\,g = a \cdot b$.

Với ví dụ:

$$
A^\top A = \begin{bmatrix} 0 & 1 & 2 \\ 1 & 1 & 1 \end{bmatrix} \begin{bmatrix} 0 & 1 \\ 1 & 1 \\ 2 & 1 \end{bmatrix} = \begin{bmatrix} 5 & 3 \\ 3 & 3 \end{bmatrix} \qquad A^\top b = \begin{bmatrix} 0 & 1 & 2 \\ 1 & 1 & 1 \end{bmatrix} \begin{bmatrix} 1 \\ 1 \\ 4 \end{bmatrix} = \begin{bmatrix} 9 \\ 6 \end{bmatrix}
$$

Mỗi phần tử của $A^\top A$ là tích vô hướng của hai cột của $A$. Số 5 ở góc trên bên trái là cột thứ nhất nhân với chính nó: $0^2 + 1^2 + 2^2$. Mỗi phần tử của $A^\top b$ là một cột của $A$ nhân vô hướng với $b$: số 9 là $0 \cdot 1 + 1 \cdot 1 + 2 \cdot 4$.

## Nhiệm vụ

Hãy viết $A$ và $b$ cho bốn điểm của bạn, với các ẩn theo thứ tự $(m, q)$. Rồi tính hai vế của hệ phương trình chuẩn:

1. ma trận $A^\top A$;
2. vectơ $A^\top b$.

Đừng giải hệ vội.

## Cần nộp

- $A^\top A$, từng phần tử như khi bạn viết trên giấy: biểu mẫu có hai hàng, mỗi hàng hai ô.
- $A^\top b$: thành phần thứ nhất ở ô trên, thành phần thứ hai ở ô dưới.

Thứ tự $(m, q)$ của các ẩn quyết định thứ tự các cột của $A$, và do đó vị trí của mọi con số. Checkpoint được chấp nhận khi cả hai đáp án đều đúng.
