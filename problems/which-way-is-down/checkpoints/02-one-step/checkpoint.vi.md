---
title: Một bước
label_land: "Mỗi lượt huấn luyện đi một bước, $w - \eta\,\nabla L(w)$, với $\eta = {{ show.rate }}$. Từ một đường mức sang đường kế tiếp, mất mát thay đổi {{ gap }}. Hãy kéo A′, B′ và C′ tới nơi mà các bước từ A, B và C kết thúc. Một điểm lệch nhiều nhất 0.5, tức nửa ô lưới, thì đạt."
---
Ba lượt huấn luyện khác của cùng mô hình đã đi tới các điểm A, B và C. Bây giờ mỗi lượt đi một bước.

![Vẫn bản đồ đó, với ba lượt huấn luyện. Từ một đường mức sang đường kế tiếp, mất mát thay đổi {{ gap }}.](figure:three_starts)

Mỗi bước huấn luyện đi ngược hướng gradient $\nabla L$ của mất mát (loss):

$$
w_\text{mới} = w - \eta\,\nabla L(w)
$$

Ở đây $w = (w_1, w_2)$ là điểm mà lượt huấn luyện đang đứng. Số $\eta$ (eta) là **tốc độ học (learning rate)**. Người ta chọn nó trước khi bắt đầu huấn luyện, và nó làm cho mọi bước dài ra hay ngắn lại. Huấn luyện bằng những bước như vậy gọi là **hạ gradient (gradient descent)**.

Vậy bước đi là một mũi tên, và nó dài gấp $\eta$ lần gradient. Độ dài của gradient cho biết mất mát dốc đến đâu tại điểm này: đi một đơn vị khoảng cách theo hướng dốc nhất thì mất mát thay đổi bao nhiêu.

Không ai cho bạn gradient. Nhưng bạn có bản đồ.

## Cần nộp

Chỗ đứng của mỗi lượt trong ba lượt huấn luyện sau một bước với $\eta = {{ show.rate }}$. Ở trang sau, các điểm A′, B′ và C′ đang chờ tại A, B và C. Hãy kéo mỗi điểm tới chỗ của nó.

Một điểm cách chỗ đúng nhiều nhất 0.5, tức nửa ô lưới, thì đạt. Bên dưới bản đồ, biểu mẫu cho biết mỗi bước của bạn dài bao nhiêu. Mọi thứ khác bạn ước lượng bằng mắt được.

<!-- hints -->
Các đường mức quanh A cho bạn biết gì về độ dốc?

<!-- hint -->
Đi qua A, từ một đường mức sang đường kế tiếp: bao xa, và đo theo hướng nào?
<!-- /hints -->
