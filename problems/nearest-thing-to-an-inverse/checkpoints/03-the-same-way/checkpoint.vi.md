---
title: Ba máy ảnh nhìn cùng một hướng
label_Ap: "Giả nghịch đảo $A^+$ của $A = {{ S | tex }}$: hai hàng, mỗi hàng ba phần tử"
label_X: "Điểm $A^+ b$ với $b = {{ r | tex }}$: $x$ ở ô trên, $y$ ở ô dưới"
label_d: "Một hướng $d$ của cảnh, khác vectơ không, vuông góc với $A^+ b$ dù các số đọc $b$ là gì: $x$ ở ô trên, $y$ ở ô dưới. Độ dài nào cũng được chấp nhận"
---
Ta trở lại với cảnh nhìn từ trên xuống, và với ba máy ảnh. Lần này chúng đứng cạnh nhau và đều nhìn cùng một hướng. Máy ảnh có độ phóng (zoom) lớn hơn thì có hàng dài hơn: số đọc (reading) của nó thay đổi nhanh hơn khi đi từ đường ngắm (line of sight) này sang đường ngắm khác.

$$
A = {{ S | tex }} \qquad b = {{ r | tex }}
$$

![Ba máy ảnh của bạn: máy ảnh 1 xanh dương, máy ảnh 2 cam, máy ảnh 3 xanh mòng két. Mỗi đường thẳng chứa những điểm mà máy ảnh của nó sẽ cho đúng số đọc đã có. Ba đường thẳng song song với nhau.](figure:same_way)

Hãy tìm giả nghịch đảo (pseudo-inverse) của ma trận $A$ này, và điểm mà nó cho ra từ các số đọc của bạn.

## Giả nghịch đảo của một ma trận bất kỳ

Nó đến từ phân tích trị kỳ dị (singular value decomposition, SVD), $A = U\,\Sigma\,V^\top$. Ma trận $A$ đưa mỗi $v_i$ tới $\sigma_i u_i$. Giả nghịch đảo dẫn ngược về, ở chỗ nào có thể:

- với mỗi trị kỳ dị (singular value) $\sigma_i$ khác 0, $A^+$ đưa $u_i$ tới $\frac{1}{\sigma_i} v_i$;
- mọi vectơ vuông góc với tất cả các $u_i$ này được đưa về 0.

Viết thành một tích, đó là $A^+ = V\,\Sigma^+ U^\top$. Để có $\Sigma^+$ từ $\Sigma$, hãy chuyển vị (transpose) nó rồi đặt $\frac{1}{\sigma_i}$ vào chỗ của mỗi $\sigma_i$ khác 0. Số 0 thì vẫn là 0. Ví dụ:

$$
\Sigma = \begin{bmatrix} 4 & 0 \\ 0 & 0 \\ 0 & 0 \end{bmatrix} \qquad \text{cho} \qquad \Sigma^+ = \begin{bmatrix} \tfrac14 & 0 & 0 \\ 0 & 0 & 0 \end{bmatrix}
$$

## Cần nộp

- $A^+$: hai hàng, mỗi hàng ba phần tử. Phần tử nào cũng là phân số, không có căn bậc hai: gõ phân số như `3/70`.
- Điểm $A^+ b$: $x$ ở ô trên, $y$ ở ô dưới.
- Một hướng $d$ của cảnh mà $A^+$ không bao giờ trả lời theo: một vectơ $d$ khác vectơ không, có $d \cdot (A^+ b) = 0$ với mọi $b$. Độ dài nào và dấu nào cũng được chấp nhận.

<!-- hints -->
$A$ có mấy trị kỳ dị khác 0?

<!-- hint -->
$A$ là một cột nhân với một hàng.
<!-- /hints -->
