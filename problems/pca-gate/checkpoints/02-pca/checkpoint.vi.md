---
title: "Thành phần chính: một con số cho một điểm ảnh"
label_pc1: "Hướng chính thứ nhất $q_1$ của cụm có $C = {{ sh.C }}$: một vectơ đơn vị, $a$ ở ô trên và $b$ ở ô dưới. Dấu nào cũng được chấp nhận"
label_share: "Tỉ lệ mà $q_1$ chiếm trong tổng phương sai của cụm"
label_back: "Điểm ảnh $p = ({{ pix | join(', ') }})$, dựng lại từ số đo của nó dọc theo $q_1$: $a$ ở ô trên, $b$ ở ô dưới"
---
Từ checkpoint 1, bạn đã có trung bình và ma trận hiệp phương sai (covariance matrix) của cụm của bạn:

$$
\mu = {{ sh.mean }} \qquad C = {{ sh.C }}
$$

Bộ theo dõi (tracker) muốn giữ một con số cho mỗi điểm ảnh của vật.

- **Hướng chính thứ nhất (first principal direction)** $q_1$ của cụm là vectơ đơn vị mà dọc theo đó phương sai (variance) của các mẫu (sample) là lớn nhất.
- **Tỉ lệ (share)** của $q_1$ là phương sai đó, chia cho **tổng phương sai (total variance)**: phương sai của $a$ cộng với phương sai của $b$.
- **Số đo (score)** của một điểm ảnh dọc theo $q_1$ cho biết điểm ảnh nằm cách trung bình $\mu$ bao xa, chỉ tính dọc theo $q_1$: dương ở phía mà $q_1$ chỉ tới, âm ở phía kia.
- Điểm ảnh **dựng lại (rebuilt)** từ số đo của nó dọc theo $q_1$ là điểm có số đo này trên đường thẳng qua $\mu$ dọc theo $q_1$.

Ở một khung hình sau, một điểm ảnh của vật có sắc độ (chroma)

$$
p = {{ pix | tex }}
$$

![Các mẫu của bạn cùng trung bình $\mu$ của chúng, và điểm ảnh $p$ của khung hình sau (hình vuông).](figure:new_pixel)

## Cần nộp

- $q_1$: $a$ ở ô trên và $b$ ở ô dưới. Dấu nào cũng được chấp nhận. Căn bậc hai thì cứ gõ nguyên dạng, chẳng hạn `3/sqrt(34)`.
- Tỉ lệ của $q_1$: một số.
- Điểm ảnh $p$, dựng lại từ số đo của nó dọc theo $q_1$: $a$ ở ô trên và $b$ ở ô dưới.
