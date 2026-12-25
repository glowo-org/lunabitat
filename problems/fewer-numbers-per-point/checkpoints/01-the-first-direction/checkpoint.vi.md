---
title: Hướng thứ nhất
label_pc1: "Hướng chính thứ nhất $q_1$ của {{ cloud.n }} điểm ảnh của bạn: một vectơ đơn vị, $a$ ở ô trên và $b$ ở ô dưới. Gõ căn bậc hai như `3/sqrt(34)`"
label_var1: "Phương sai của đám điểm của bạn dọc theo $q_1$"
label_share: "Tỉ lệ mà $q_1$ chiếm trong tổng phương sai: một phân số như `5/8`"
---
Hãy bắt đầu trong mặt phẳng, với hai con số cho mỗi điểm ảnh. Bỏ độ sáng của một điểm ảnh đi, phần còn lại là **sắc độ (chroma)** của nó: một điểm $(a, b)$. Số $a$ tăng khi đi từ xanh lá sang đỏ, và $b$ tăng khi đi từ xanh dương sang vàng. Điểm ảnh xám có sắc độ $(0, 0)$. Đây là $a$ và $b$ của không gian màu Lab.

Một máy ảnh nhìn vào một vật chỉ có một màu. Ánh sáng, bóng tối và chính bề mặt của vật làm màu đó thay đổi một chút từ điểm ảnh này sang điểm ảnh khác. Đây là sắc độ của {{ cloud.n }} điểm ảnh của vật, mỗi hàng một điểm ảnh:

$$
P = {{ cloud.P | tex }}
$$

![{{ cloud.n }} điểm ảnh của bạn trong mặt phẳng sắc độ, mỗi điểm được vẽ bằng màu của chính nó, tất cả ở cùng một độ sáng.](figure:chroma_cloud)

Đám điểm dài theo chiều này hơn chiều kia. Hai điều sau mô tả nó.

**Hướng chính thứ nhất (first principal direction)** của một đám điểm là vectơ đơn vị $q_1$ mà dọc theo đó phương sai (variance) của đám điểm là lớn nhất. Vectơ $-q_1$ nằm dọc theo cùng đường thẳng đó và dùng cũng tốt như vậy.

**Tỉ lệ (share) của nó.** Đám điểm có một phương sai dọc theo $a$ và một phương sai dọc theo $b$. Tổng của chúng là **tổng phương sai (total variance)** của đám điểm. Tỉ lệ của $q_1$ là phương sai dọc theo $q_1$ chia cho tổng phương sai. Khi tỉ lệ gần bằng 1, các điểm ảnh gần như chỉ khác nhau dọc theo $q_1$, và mỗi điểm ảnh gần như chỉ cần một con số.

## Nhiệm vụ

1. Tìm hướng chính thứ nhất $q_1$ của đám điểm của bạn.
2. Tìm phương sai của đám điểm của bạn dọc theo $q_1$.
3. Tìm tỉ lệ mà $q_1$ chiếm trong tổng phương sai.

## Cần nộp

- $q_1$: một vectơ đơn vị, $a$ ở ô trên và $b$ ở ô dưới. Dấu nào cũng được chấp nhận. Phần tử có căn bậc hai thì cứ gõ nguyên dạng, chẳng hạn `3/sqrt(34)`.
- Phương sai dọc theo $q_1$: một số.
- Tỉ lệ: một phân số như `5/8`.

Với đám điểm của bạn, trung bình, ma trận hiệp phương sai (covariance matrix) và các trị riêng (eigenvalue) của nó đều là số nguyên.
