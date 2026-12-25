---
title: Mỗi điểm một con số
label_scores: "Số đo của {{ cloud.n }} điểm ảnh của bạn dọc theo $q_1 = {{ two.q1 }}$, theo thứ tự các hàng của $P$, hàng 1 ở ô trên cùng.{% if not two.rational %} Gõ căn bậc hai như `-7/sqrt(34)`{% else %} Gõ phân số như `23/4`{% endif %}"
label_back: "Điểm ảnh {{ cloud.k }}, tức hàng $({{ two.pk | join(', ') }})$ của $P$, dựng lại từ số đo của nó: $a$ ở ô trên và $b$ ở ô dưới"
label_mse: "Sai số bình phương trung bình của {{ cloud.n }} điểm ảnh dựng lại của bạn"
---
Giờ hãy giữ lại một con số cho mỗi điểm ảnh, là vị trí của nó dọc theo $q_1$, và bỏ chính điểm ảnh đi. Bạn lấy lại được bao nhiêu phần của điểm ảnh?

**Số đo (score).** Hàng $i$ của bảng đã trung tâm hoá (centred) $X$ là điểm ảnh $i$ nhìn từ trung bình; gọi nó là $r_i$. **Số đo** của nó dọc theo $q_1$ là tích vô hướng (dot product) $z_i = q_1 \cdot r_i$, như trong *The Shape of a Cloud*. Đây là con số duy nhất được giữ lại.

**Điểm ảnh dựng lại.** Muốn dựng lại một điểm ảnh từ số đo của nó, hãy bắt đầu ở trung bình và đi $z_i$ lần vectơ $q_1$:

$$
\hat p_i = \mu + z_i\, q_1
$$

Đó là một điểm của đường thẳng qua trung bình dọc theo $q_1$. Nó chỉ trùng với chính điểm ảnh khi điểm ảnh nằm trên đường thẳng đó.

**Sai số.** Sai số của một điểm ảnh dựng lại là khoảng cách từ nó tới điểm ảnh thật. **Sai số bình phương trung bình (mean squared error)** là trung bình của $N$ bình phương sai số. Nó cho biết mất đi bao nhiêu khi một con số đứng thay cho cả điểm ảnh.

## Đám điểm của bạn

Từ checkpoint 1, bạn đã có

$$
\mu = {{ cloud.mean | tex }} \qquad X = {{ cloud.X | tex }} \qquad C = {{ cloud.C | tex }} \qquad q_1 = {{ two.q1 }}
$$

và phương sai (variance) của đám điểm của bạn dọc theo $q_1$ là $\lambda_1 = {{ cloud.lam1 }}$.

![Các điểm ảnh của bạn kèm số thứ tự hàng của chúng, trung bình $\mu$, và đường thẳng qua trung bình dọc theo $q_1$.](figure:principal_line)

## Nhiệm vụ

1. Tìm số đo của cả {{ cloud.n }} điểm ảnh dọc theo $q_1$.
2. Dựng lại điểm ảnh {{ cloud.k }}, tức hàng $({{ two.pk | join(', ') }})$ của $P$, từ số đo của nó.
3. Tìm sai số bình phương trung bình của {{ cloud.n }} điểm ảnh dựng lại của bạn.

## Cần nộp

- Các số đo: {{ cloud.n }} con số, theo thứ tự các hàng của $P$. Dấu của chúng đi theo dấu của $q_1$: với $-q_1$ thì mọi số đo đều đổi dấu, và danh sách đó cũng được chấp nhận. Danh sách chỉ đổi dấu một vài số thì không được.{% if not two.rational %} Phần tử có căn bậc hai thì cứ gõ nguyên dạng, chẳng hạn `-7/sqrt(34)`.{% endif %}
- Điểm ảnh dựng lại: $a$ ở ô trên và $b$ ở ô dưới. Gõ phân số như `23/4`.
- Sai số bình phương trung bình: một số.

<!-- hints -->
Về sai số: $\mu$, một điểm ảnh, điểm ảnh dựng lại của nó. Tam giác gì?

<!-- hint -->
Trung bình của mọi $\lVert r_i \rVert^2$: $C$ có cho bạn biết không?
<!-- /hints -->
