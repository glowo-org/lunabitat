---
title: Chiếu lên một hướng
label_P: "Ma trận $P$ chiếu lên đường thẳng của $a = {{ one.a | tex }}$: ba hàng, mỗi hàng ba ô, từng phần tử như khi bạn viết trên giấy"
label_left: "Phần mà $P$ để lại của mảnh ảnh $b = {{ one.b | tex }}$: phần dư $b - P\,b$, điểm ảnh bên trái ở ô trên cùng"
---
## Một thứ trong mảnh ảnh không nên tính đến

Một mảnh ảnh (patch) thường chứa một thứ không nói gì về cảnh vật. Độ phơi sáng cộng cùng một độ sáng vào mọi điểm ảnh. Một ngọn đèn ở bên cạnh thêm một quầng sáng, mạnh ở điểm ảnh này và yếu ở điểm ảnh kế tiếp. Trước khi so hai mảnh ảnh, phần đó nên được bỏ đi.

Giả sử bạn biết **mẫu** (pattern) của nó: nó hiện ra mạnh đến đâu ở mỗi điểm ảnh. Ở đây một mảnh ảnh có ba điểm ảnh, nên một mẫu cũng là một vectơ có ba thành phần. Gọi nó là $a$. Một mảnh ảnh có thể chứa một lượng bất kỳ của mẫu: $g\,a$, với một số $g$ nào đó. Bạn biết $a$. Bạn không biết $g$.

![Mẫu $a$ của bạn (xanh dương) và mảnh ảnh $b$ của bạn (đen). Mỗi thanh là một điểm ảnh, điểm ảnh bên trái trước. Một thanh chĩa xuống thì tối hơn màu xám ở giữa.](figure:one_given)

Trong mảnh ảnh có bao nhiêu phần của mẫu? Bạn đã gặp câu hỏi này. Đó là phép khớp (fit) một ẩn của bài *The Line Nobody Is On*, $g\,a \approx b$, và lượng tốt nhất là

$$
g = \frac{a \cdot b}{a \cdot a}
$$

Khi đó mảnh ảnh tách thành hai phần. Phần $g\,a$ là tất cả những gì mẫu có thể giải thích. Phần dư (leftover) $b - g\,a$ trực giao với $a$: không còn chút nào của mẫu trong nó. Phần dư chính là mảnh ảnh mà bạn đem so.

<!-- page -->

## Một ma trận cho mọi mảnh ảnh

Một bộ so khớp làm việc này cho hàng nghìn mảnh ảnh, luôn với cùng một mẫu. Vậy hãy nhìn lại phần dọc theo $a$, và sắp xếp lại các thành phần của nó:

$$
g\,a = a\,\frac{a \cdot b}{a \cdot a} = \frac{a\,(a^\top b)}{a^\top a} = \frac{a\,a^\top}{a^\top a}\;b
$$

Tích vô hướng $a \cdot b$ là hàng $a^\top$ nhân với cột $b$, như trong bài *Points as Rows*. Bước cuối chỉ dời dấu ngoặc: $a\,(a^\top b) = (a\,a^\top)\,b$.

Giờ hãy đọc kết quả. Mọi thứ đứng trước $b$ chỉ được tạo từ $a$:

$$
P = \frac{a\,a^\top}{a^\top a}
$$

Hãy để ý thứ tự của hai tích. $a^\top a$ là một hàng nhân một cột: một số. $a\,a^\top$ là một cột nhân một hàng: một ma trận có ba hàng và ba cột. Phần tử ở hàng $i$ và cột $j$ của nó là $a_i\,a_j$.

$P$ là **ma trận chiếu** (projection matrix) lên đường thẳng của $a$. Nhân một mảnh ảnh bất kỳ với nó, và bạn nhận được phần của mảnh ảnh đó dọc theo $a$. Bộ so khớp dựng $P$ một lần, trước khi nó thấy bất kỳ mảnh ảnh nào.

## Một ví dụ: mẫu hằng

Lấy mẫu đơn giản nhất, cùng một độ sáng ở cả ba điểm ảnh: $a = (1, 1, 1)$. Khi đó $a^\top a = 3$, và mọi tích $a_i\,a_j$ đều bằng 1:

$$
P = \frac{1}{3}\begin{bmatrix} 1 & 1 & 1 \\ 1 & 1 & 1 \\ 1 & 1 & 1 \end{bmatrix}
$$

Nhân một mảnh ảnh với ma trận này. Mọi thành phần của $P\,b$ đều là $\tfrac{1}{3}(b_1 + b_2 + b_3)$, trung bình của mảnh ảnh. Với $b = (5, 2, 2)$, trung bình là 3, nên $P\,b = (3, 3, 3)$, và phần dư là $b - P\,b = (2, -1, -1)$.

![Mảnh ảnh $(5, 2, 2)$, được tách bởi mẫu hằng: trung bình của nó ở mọi điểm ảnh (xanh lá) và phần còn lại (tím). Các thanh tím cộng lại bằng 0.](figure:mean_example)

Vậy "trừ trung bình" là một phép chiếu. Ma trận làm trọn bước đó là $I - P$, vì $(I - P)\,b = b - P\,b$.

Mẫu của bạn không phải mẫu hằng, nên $P$ của bạn không phải ma trận này.

## Nhiệm vụ

Mẫu và mảnh ảnh của bạn là

$$
a = {{ one.a | tex }} \qquad b = {{ one.b | tex }}
$$

1. Dựng ma trận $P$ chiếu lên đường thẳng của $a$.
2. Tìm phần dư $b - P\,b$: mảnh ảnh của bạn sau khi đã bỏ mẫu đi.

## Cần nộp

- $P$: ba hàng, mỗi hàng ba ô, từng phần tử như khi bạn viết trên giấy. Gõ phân số ở dạng phân số, chẳng hạn `3/16`. Đừng làm tròn.
- Phần dư $b - P\,b$: điểm ảnh bên trái ở ô trên cùng. Hãy để ý thứ tự của phép trừ: $b$ trừ $P\,b$.

Checkpoint được chấp nhận khi cả hai đều đúng. Hai cách kiểm tra trước khi gửi: $P$ đối xứng, và $P\,a$ phải cho lại $a$.
