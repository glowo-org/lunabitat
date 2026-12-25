---
title: Trục của một phép quay
label_axis: "Một vectơ dọc theo trục của phép quay $R = \tfrac{1}{ {{ den }} } {{ N | tex }}$: một mũi tên bất kỳ trên trục, trừ vectơ không"
label_cos: "$\cos\theta$ với $\theta$ là góc của phép quay đó: một số, phân số gõ như 3/4"
---
Giữa hai khung hình, một máy ảnh quay đi. Phép quay (rotation) đó là một ma trận quay $R$ có ba hàng và ba cột: một mũi tên $x$ của không gian trở thành $Rx$, và các cột của $R$ là nơi các mũi tên đơn vị $e_1$, $e_2$ và $e_3$ được đưa tới.

Chín con số là quá nhiều cho một phép quay. Có một cách nói ngắn hơn: không gian quay quanh một đường thẳng, gọi là **trục (axis)**, một góc nào đó. OpenCV cũng lưu phép quay ở dạng này, và `cv2.Rodrigues` chuyển qua lại giữa hai dạng.

Trục là đường thẳng mà phép quay để yên tại chỗ. Mọi mũi tên $v$ trên trục đều đứng yên, $Rv = v$. Vậy nó là một vectơ riêng (eigenvector) của $R$ với trị riêng (eigenvalue) 1.

## Phép quay của bạn

$$
R = \frac{1}{ {{ den }} } {{ N | tex }}
$$

![Nét đứt: các mũi tên đơn vị $e_1$, $e_2$ và $e_3$. Có màu: $Re_1$, $Re_2$ và $Re_3$, nơi phép quay của bạn đưa chúng tới. Đây là ba cột của $R$.](figure:your_turn)

Để tìm góc, có một điều giúp được bạn. **Vết (trace)** của một ma trận vuông là tổng các phần tử trên đường chéo của nó, và nó không phụ thuộc vào cơ sở (basis). Hãy viết cùng một ánh xạ (map) trong một cơ sở khác, như trong *Same Map, Other Axes*: ma trận của nó có các phần tử khác, nhưng vết thì vẫn vậy.

## Nhiệm vụ

1. Tìm một vectơ dọc theo trục của phép quay của bạn.
2. Tìm $\cos\theta$, trong đó $\theta$ là góc mà không gian quay quanh trục đó.

## Cần nộp

- Trục: ba phần tử, toạ độ thứ nhất ở ô trên cùng. Mọi mũi tên trên trục đều được chấp nhận, theo chiều nào cũng được, trừ vectơ không.
- $\cos\theta$: một số, chính xác. Gõ phân số như `3/4`.

<!-- hints -->
Phép quay một góc $\theta$ quanh $e_3$: vết của nó là gì?
<!-- /hints -->
