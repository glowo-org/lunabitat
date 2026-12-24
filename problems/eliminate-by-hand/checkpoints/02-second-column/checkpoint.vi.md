---
title: Cột thứ hai
label_l32: "Hệ số nhân $\ell_{32}$: số nhân vào hàng 2 của $M_1 = {{ show.M1 | tex }}$ trước khi trừ hàng đó khỏi hàng 3"
label_U: "Ma trận tam giác trên $U$ có được khi khử xong, từng phần tử như khi bạn viết trên giấy"
---
Bước thứ hai cũng làm như vậy với hàng 2 và hàng 3, ${\text{hàng 3} - \ell_{32} \cdot \text{hàng 2}}$. Nó khử phần tử cuối cùng còn lại bên dưới đường chéo.

![$M_1$ của bạn. Hàng 1 và cột 1 đã xong (xám). Phần tử trụ của bước thứ hai màu xanh dương, và phần tử cần khử màu cam.](figure:your_second_step)

Đọc phần tử trụ (pivot) và phần tử cần khử từ $M_1$. Sau bước này, mọi phần tử bên dưới đường chéo đều bằng 0. Ma trận như vậy được gọi là **tam giác trên (upper triangular)**, và ma trận có được khi khử xong gọi là $U$. Phần tử khác 0 đầu tiên của mỗi hàng là **phần tử trụ** của hàng đó, nên $U$ có ba phần tử trụ, nằm trên đường chéo.

Khử mà không đổi chỗ các hàng thì mọi phần tử trụ phải khác 0. Các cặp điểm ghép của bạn được xếp theo một thứ tự bảo đảm điều đó.

## Cần nộp

Làm nốt phép khử trên $M$, theo các quy ước của checkpoint 1.

- $\ell_{32}$, hệ số nhân (multiplier) của bước thứ hai.
- $U$, từng phần tử như khi bạn viết trên giấy.
