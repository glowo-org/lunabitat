---
title: Một bước biết uốn cong
label_adds: "Số hạng cuối của parabol, $a\,h^2$, cộng thêm bao nhiêu vào giá trị xám với bước của bạn, kèm dấu"
label_miss2: "Phần lệch còn lại tại $t = {{ t1 }}$: giá trị xám trên đường cong trừ giá trị xám trên parabol, kèm dấu"
---
Đây là điểm ảnh của checkpoint 1, với $x(t) = {{ show.curve }}$. Với bước theo đường thẳng, từ $t = {{ t0 }}$ đến $t = {{ t1 }}$, phần lệch (miss) là ${{ show.miss }}$.

Đường thẳng bị lệch vì độ dốc (slope) của đường cong không như nhau ở mọi nơi. Nó thay đổi theo $t$, nên bản thân độ dốc cũng có một độ dốc:

![Trái: đường cong của bạn. Phải: độ dốc của nó tại mọi mức nhiễu. Đó lại là một đường cong. Điểm màu cam là độ dốc mà đường thẳng đã dùng.](figure:slope_everywhere)

Độ dốc của độ dốc gọi là **đạo hàm cấp hai (second derivative)**, và được viết là $x''(t)$. Nó cho biết độ dốc thay đổi bao nhiêu mỗi khi $t$ tăng thêm 1.

Đường thẳng có độ dốc như nhau ở mọi nơi. Parabol thì không, nên nó có thể làm tốt hơn. Gọi $h$ là bước, tức là thay đổi của $t$ kể từ ${{ t0 }}$. Parabol là đường thẳng cộng thêm một số hạng:

$$
x({{ t0 }}) + x'({{ t0 }}) \cdot h + a\,h^2
$$

Số $a$ được chọn sao cho tại $t = {{ t0 }}$, parabol khớp với đường cong ở ba điều: giá trị, độ dốc, và độ dốc của độ dốc.

## Cần nộp

- Số hạng cuối, $a\,h^2$, cộng thêm bao nhiêu vào giá trị xám khi bạn bước tới $t = {{ t1 }}$.
- Phần lệch còn lại khi đó: giá trị xám trên đường cong tại $t = {{ t1 }}$, trừ giá trị xám trên parabol.

Ghi cả hai kèm dấu. Đừng làm tròn: cả hai đều là số thập phân ngắn. Đạo hàm cấp hai là một số nhỏ: hãy để nó ở dạng phân số, hoặc giữ đủ mọi chữ số của nó.

<!-- hints -->
Riêng $a\,h^2$: độ dốc của độ dốc là bao nhiêu?

<!-- hint -->
Để có $x''$: độ dốc tại $t$ bất kỳ, viết thành công thức?
<!-- /hints -->
