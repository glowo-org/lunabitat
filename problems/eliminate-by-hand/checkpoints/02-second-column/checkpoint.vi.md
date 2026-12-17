---
title: Cột thứ hai
label_l32: "Hệ số nhân $\ell_{32}$: số mà hàng 2 của $M_1 = {{ show.M1 | tex }}$ được nhân với trước khi bị trừ khỏi hàng 3"
label_U: "Ma trận tam giác trên $U$ mà phép khử dừng lại ở đó, từng phần tử như khi bạn viết trên giấy"
---
Sau bước đầu, ma trận của bạn là

$$
M_1 = {{ show.M1 | tex }}
$$

Hàng 1 đã xong, cột 1 cũng vậy. Bước thứ hai chỉ làm việc với hàng 2 và hàng 3.

## Bước thứ hai

![$M_1$ của bạn. Hàng 1 và cột 1 đã xong (xám). Phần tử trụ của bước thứ hai màu xanh dương, và phần tử nó khử màu cam.](figure:your_second_step)

Hãy nhìn hình. Bước thứ hai khử phần tử màu cam: hàng 3, cột 2. Phần tử trụ (pivot) của nó là phần tử xanh dương ngay phía trên: hàng 2, cột 2. Hệ số nhân (multiplier) $\ell_{32}$ là phần tử cần khử chia cho phần tử trụ đó, cả hai đều đọc từ $M_1$. Trừ $\ell_{32}$ lần hàng 2 khỏi hàng 3.

Sau bước này, mọi phần tử bên dưới đường chéo đều bằng không. Các số nằm trên đường chéo và phía trên nó, thành một hình tam giác, nên ma trận như vậy được gọi là **tam giác trên (upper triangular)**. Ma trận mà phép khử dừng lại ở đó được đặt tên là $U$.

## Phần tử trụ

Mỗi hàng của $U$ có một **phần tử trụ**: phần tử khác không đầu tiên của hàng. Trong $U$, ba phần tử trụ nằm trên đường chéo. Bạn đã chia cho hai phần tử trụ đầu để có các hệ số nhân. Bạn sẽ chia cho phần tử thứ ba khi giải ra ánh xạ.

Phép khử theo cách bạn làm ở đây cần mọi phần tử trụ đều khác không. Khi một số không xuất hiện ở chỗ lẽ ra là phần tử trụ, phải đổi chỗ các hàng. Một bài sau trong nhóm này nói về điều đó. Các cặp điểm ghép của bạn được liệt kê theo một thứ tự mà chuyện ấy không xảy ra.

## Nhiệm vụ

Làm xong phép khử $M$ theo các quy ước của checkpoint 1: không đổi chỗ hàng nào, không co giãn hàng nào, và $\ell_{ij}$ là số mà hàng $j$ được nhân với trước khi bị trừ khỏi hàng $i$.

## Cần nộp

- $\ell_{32}$, hệ số nhân của bước thứ hai.
- $U$, từng phần tử như khi bạn viết trên giấy: ba hàng, mỗi hàng ba ô.
