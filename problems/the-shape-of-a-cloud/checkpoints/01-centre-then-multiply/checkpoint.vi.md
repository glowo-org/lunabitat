---
title: Trung tâm hoá, rồi nhân
label_mean: "Trung bình $\mu$ của {{ n }} điểm đặc trưng của bạn: $x$ ở ô trên, $y$ ở ô dưới"
label_C: "Ma trận hiệp phương sai $C = \frac{1}{ {{ n }} } X^\top X$ của các điểm đặc trưng của bạn, với $X$ là bảng đã trung tâm hoá"
---
Đây là các điểm đặc trưng (keypoint) mà bộ theo dõi (tracker) khớp được trên vật ở một khung hình: một bảng $P$, mỗi hàng một điểm.

$$
P = {{ P | tex }}
$$

![{{ n }} điểm đặc trưng của bạn trong ảnh, với $y$ hướng xuống.](figure:keypoints)

Hai bước biến bảng này thành năm con số.

**Trung tâm hoá.** Với cả đám điểm, **trung bình** $\mu = (\mu_x, \mu_y)$ là trung bình của từng cột của $P$: trung bình của mọi $x$, và trung bình của mọi $y$. Hãy trừ $\mu$ khỏi mọi hàng của $P$. Bảng mới $X$ là bảng **đã trung tâm hoá (centred)**: mỗi hàng là một điểm nhìn từ trung bình.

**Nhân.** Với một đám $N$ điểm, **ma trận hiệp phương sai (covariance matrix)** là

$$
C = \frac{1}{N}\, X^\top X
$$

$X^\top X$ là tích trong bài *Points as Rows*: chuyển vị (transpose) của bảng, nhân với chính bảng đó.

Ví dụ, ba điểm $(0, 0)$, $(2, 1)$ và $(4, 5)$ có trung bình là $(2, 2)$, và

$$
X = \begin{bmatrix} -2 & -2 \\ 0 & -1 \\ 2 & 3 \end{bmatrix} \qquad X^\top X = \begin{bmatrix} 8 & 10 \\ 10 & 14 \end{bmatrix} \qquad C = \frac{1}{3} \begin{bmatrix} 8 & 10 \\ 10 & 14 \end{bmatrix}
$$

## Nhiệm vụ

Tìm trung bình $\mu$ và ma trận hiệp phương sai $C$ của {{ n }} điểm đặc trưng của bạn.

## Cần nộp

- $\mu$: $x$ ở ô trên và $y$ ở ô dưới.
- $C$: hai hàng, mỗi hàng hai ô. Chia cho $N = {{ n }}$.

Với đám điểm của bạn, trung bình và mọi phần tử của $C$ đều là số nguyên, và phải chính xác.
