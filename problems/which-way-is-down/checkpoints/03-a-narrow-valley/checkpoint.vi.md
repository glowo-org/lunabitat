---
title: Một thung lũng hẹp
label_walk: "Mất mát là $L = {{ show.loss }}$, và lượt huấn luyện bắt đầu tại S $= {{ show.start }}$. Mỗi bước là $w - \eta\,\nabla L(w)$ với $\eta = {{ show.valley_rate }}$. Hãy kéo 1, 2 và 3 tới chỗ đứng của lượt huấn luyện sau bước thứ nhất, thứ hai và thứ ba. Một điểm cách chỗ đúng nhiều nhất 0.25 thì đạt. Với 2 và 3, chỗ tính tiếp từ điểm ngay trước mà bạn đã đặt cũng được coi là đúng. Nếu bạn dời một điểm, hãy tính lại các điểm sau nó."
---
Đây là một mô hình khác, cũng có hai trọng số (weight). Lần này bạn biết công thức của mất mát (loss):

$$
L = {{ show.loss }}
$$

![Bản đồ của mất mát này, với điểm thấp nhất tại $(0, 0)$. Lượt huấn luyện bắt đầu tại S.](figure:your_valley)

Các đường mức (level line) dài và hẹp. Một mất mát như vậy gọi là một **thung lũng (valley)**.

Một lượt huấn luyện bắt đầu tại S $= {{ show.start }}$. Tốc độ học (learning rate) là $\eta = {{ show.valley_rate }}$, và mỗi bước là một bước hạ gradient (gradient descent), như trước:

$$
w_\text{mới} = w - \eta\,\nabla L(w)
$$

Sau mỗi bước, lượt huấn luyện đứng ở một điểm khác. Ở đó nó tính lại gradient, rồi đi bước tiếp theo.

## Cần nộp

Chỗ đứng của lượt huấn luyện sau bước thứ nhất, thứ hai và thứ ba. Ở trang sau, hãy kéo các điểm 1, 2 và 3 tới những chỗ này. Các con số bên dưới bản đồ cho biết mỗi điểm đang ở đâu, $w_1$ đứng trước.

Một điểm cách chỗ đúng nhiều nhất 0.25, tức một phần tư ô lưới, thì đạt. Với 2 và 3, chỗ tính tiếp từ điểm ngay trước mà bạn đã đặt cũng được coi là đúng. Vậy nếu bạn dời một điểm, hãy tính lại các điểm sau nó.
