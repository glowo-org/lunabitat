---
title: Bộ phát hiện đọc gì
label_mins: "Trị riêng nhỏ hơn của $M_A = {{ MA | tex }}$ ở ô trên, và trị riêng nhỏ hơn của $M_B = {{ MB | tex }}$ ở ô dưới"
label_R: "Đáp ứng Harris $R = \lambda_1 \lambda_2 - \frac{1}{20} (\lambda_1 + \lambda_2)^2$ của cửa sổ $A$"
---
Một bộ phát hiện (detector) tìm khắp bức ảnh những cửa sổ mà bộ theo dõi (tracker) bám theo được. Đây là hai cửa sổ mà nó phải đánh giá.

![Cửa sổ $A$ và cửa sổ $B$, mỗi cửa sổ với gradient của ba điểm ảnh.](figure:two_windows)

Tensor cấu trúc (structure tensor) của chúng là

$$
M_A = {{ MA | tex }} \qquad\qquad M_B = {{ MB | tex }}
$$

Có hai bộ phát hiện nổi tiếng chấm điểm cho cửa sổ. Cả hai đều tính điểm từ các trị riêng (eigenvalue) $\lambda_1 \ge \lambda_2$ của tensor cấu trúc.

- **Shi–Tomasi** (`cv2.goodFeaturesToTrack`): điểm số là trị riêng nhỏ hơn, $\lambda_2$.
- **Harris**: điểm số là **đáp ứng (response)** $R = \lambda_1 \lambda_2 - k\,(\lambda_1 + \lambda_2)^2$, với một hằng số nhỏ $k$. Ở đây $k = \frac{1}{20}$.

## Cần nộp

- Trị riêng nhỏ hơn của $M_A$, và ở ô dưới là trị riêng nhỏ hơn của $M_B$.
- Đáp ứng Harris $R$ của cửa sổ $A$, với $k = \frac{1}{20}$: một số, viết dạng phân số hoặc số thập phân (`61/20` hoặc `3.05`).
