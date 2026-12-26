## Đưa phần quá lớn ra ngoài

Với ảnh có chim, $-\ln p = \ln\frac{1}{p} = \ln(1 + e^{-z})$. Với ảnh không có chim, $1 - p = \frac{1}{1 + e^z}$, nên mất mát (loss) là $\ln(1 + e^z)$. Cả hai là cùng một công thức:

$$
\text{log-loss} = \ln(1 + e^m), \qquad m = \begin{cases} -z & \text{có chim} \\ z & \text{không có chim} \end{cases}
$$

Hãy hiểu $m$ là điểm số (score) nằm sâu bao nhiêu ở phía sai. Khi $m$ nhỏ hơn 0, điểm số ở phía đúng.

Rắc rối nằm ở những $m$ lớn, vì máy tính không đủ chỗ cho $e^m$. Vậy hãy đưa $e^m$ ra ngoài tổng làm thừa số, rồi để logarit biến tích thành tổng:

$$
\ln(1 + e^m) = \ln\big(e^m \cdot (e^{-m} + 1)\big) = m + \ln(1 + e^{-m})
$$

Bây giờ số mũ nhỏ hơn 0, và không gì có thể bị tràn số (overflow). Dùng công thức này khi $m$ lớn hơn 0, và công thức đầu khi $m$ nhỏ hơn 0:

$$
\begin{array}{c|r|l|r} \text{ảnh} & m & & \text{log-loss} \\ \hline {% for q in show.photos %}\text{ {{- q.name -}} } & {{ q.m }} & {{ q.rule }} & {{ q.value }}{% if not loop.last %} \\ {% endif %}{% endfor %} \end{array}
$$

Các mất mát này đã được làm tròn. Với hai điểm số lớn, phần bị bỏ đi quá nhỏ, không đáng kể.

![Log-loss theo $m$ (tím). Nó bám theo đường nét đứt: đường này bằng 0 cho đến $m = 0$, và bằng $m$ từ đó trở đi. Xanh lá: hai ảnh có điểm số bình thường của bạn, và phần mà logarit cộng thêm vào đường nét đứt ở đó.](figure:line_and_gap)

Vậy ảnh {{ show.lost.name }} phải trả giá {{ show.lost.value }}, không phải `inf`. Một điểm số nằm xa ở phía sai phải trả giá xấp xỉ khoảng cách từ nó đến 0.

Số `inf` gây hại thật khi huấn luyện. Từ nó, chương trình tính ra một độ dốc (slope) là `inf` hoặc `nan` (không phải một con số), và chỉ một bước huấn luyện là ghi nó vào các trọng số (weight).

## Đừng cắt bớt xác suất

Một cách chữa hay gặp là giữ $p$ cách xa 0 và 1, chẳng hạn trong khoảng từ $10^{-7}$ đến $1 - 10^{-7}$. Không còn `inf` nữa. Nhưng khi đó, mọi ảnh có điểm số nằm quá khoảng 16 ở phía sai đều trả giá như nhau, $-\ln(10^{-7}) \approx 16.1$. Khi điểm số của ảnh thay đổi một chút, con số này không đổi: độ dốc bằng 0, và bức ảnh không còn kéo nữa.

Vì vậy các thư viện có một hàm mất mát nhận điểm số, không nhận xác suất, chẳng hạn `binary_cross_entropy_with_logits` trong PyTorch (**logit** là một tên khác của điểm số). Khi có nhiều hơn hai lớp cần phân loại, [softmax và cross-entropy](concept:softmax-and-cross-entropy) làm điều tương tự, với mỗi lớp một điểm số.

## Tiếp theo

Logarit đã giúp hai lần. Nó triệt tiêu đoạn phẳng của hàm sigmoid, và nó đưa một con số quá lớn với máy tính về lại cỡ bình thường. Hãy luyện tiếp $e^x$ và $\ln$ trong *When to Stop*, nơi bạn tìm thời điểm tốt nhất để dừng một lượt huấn luyện.
