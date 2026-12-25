---
title: Cách làm trắng thứ hai, và điều không đổi
label_y: "Phát hiện ${{ which }} = ({{ sh.x | join(', ') }})$ của bạn, làm trắng theo cách thứ hai (làm trắng kiểu PCA): vectơ $u$, với phần tử dọc theo $q_1 = {{ sh.q1 }}$ ở ô trên và phần tử dọc theo $q_2 = {{ sh.q2 }}$ ở ô dưới"
label_m2_new: "Bình phương khoảng cách Mahalanobis từ đám điểm sau khi zoom tới phát hiện mới $g = ({{ g | join(', ') }})$. Mọi điểm $p$ của ảnh cũ đã dời tới ${{ sh.k }}\,p$; $g$ thì đã là một vị trí của ảnh sau khi zoom"
---
Checkpoint 2 đã làm cho đám điểm của bạn tròn theo một cách. Còn lại hai câu hỏi. Một cách làm trắng (whitening) khác có cho một khoảng cách khác không? Và khoảng cách có thay đổi khi máy ảnh zoom không?

$$
\mu = {{ mu | tex }} \qquad C = {{ C | tex }} \qquad {{ which }} = {{ sh.x | tex }}
$$

## Một cách làm trắng khác

Ma trận $W$ của bạn ở checkpoint 2 không làm xoay gì cả: các trục của đám điểm giữ nguyên hướng. Cách làm trắng này gọi là **làm trắng kiểu ZCA (ZCA whitening)**.

Cách thứ hai đi tiếp từ *Fewer Numbers per Point*: lấy hai toạ độ của $p - \mu$ dọc theo hai trục $q_1$ và $q_2$ của đám điểm, rồi chia mỗi toạ độ cho độ lệch chuẩn (standard deviation) dọc theo trục của nó. Hai con số này là các phần tử của một vectơ mới $u$. Đây là **làm trắng kiểu PCA (PCA whitening)**.

Hai trục đó là các vectơ riêng (eigenvector) đơn vị của $C$, vectơ ứng với trị riêng (eigenvalue) lớn hơn đứng trước:

$$
\lambda_1 = {{ sh.lam1 }}, \ q_1 = {{ sh.q1 }} \qquad\qquad \lambda_2 = {{ sh.lam2 }}, \ q_2 = {{ sh.q2 }}
$$

Một vectơ riêng có thể chỉ về phía nào dọc theo đường thẳng của nó cũng được. Hãy lấy hai vectơ này với đúng dấu như ở đây.

![Hình elip của đám điểm và phát hiện ${{ which }}$ của bạn. Hai mũi tên nằm dọc theo $q_1$ và $q_2$, mỗi mũi tên dài bằng một độ lệch chuẩn.](figure:own_axes)

## Máy ảnh zoom

Rồi máy ảnh {{ sh.zoom_how }} (zoom), và mọi thứ trong ảnh {{ sh.zoom_size }}. Các vị trí được tính từ tâm của ảnh, nên mọi điểm dời từ $p$ tới

$$
p' = {{ sh.k }}\,p
$$

Vị trí dự đoán dời đi như vậy, và mọi vị trí của đám điểm cũng thế. Trong ảnh sau khi zoom, bộ phát hiện (detector) tìm thấy thêm một người, ở $g = ({{ g | join(', ') }})$. Vị trí này đã được tính theo toạ độ của ảnh sau khi zoom.

## Nhiệm vụ

1. Làm trắng phát hiện (detection) ${{ which }}$ của bạn theo cách thứ hai: tìm $u$ với $p = {{ which }}$.
2. Tìm bình phương khoảng cách Mahalanobis (Mahalanobis distance) từ đám điểm sau khi zoom tới $g$.

## Cần nộp

- $u$: phần tử dọc theo $q_1$ ở ô trên, phần tử dọc theo $q_2$ ở ô dưới. Gõ một phần tử như $\frac{3}{\sqrt{13}}$ là `3/sqrt(13)`.
- Bình phương khoảng cách của $g$: một số.

<!-- hints -->
Trước khi máy ảnh zoom, $g$ nằm ở đâu?

<!-- hint -->
Phép zoom làm gì với hai bán trục của hình elip của đám điểm?
<!-- /hints -->
