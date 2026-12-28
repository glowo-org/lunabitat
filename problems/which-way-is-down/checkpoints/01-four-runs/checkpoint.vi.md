---
title: Bốn lượt huấn luyện
label_down: "Tại mỗi điểm, hãy xoay mũi tên theo hướng xuống nhanh nhất từ điểm đó. Xuống nghĩa là tới chỗ có mất mát nhỏ hơn. Mũi tên lệch nhiều nhất 15° thì đạt."
---
Đây là bản đồ mất mát (loss) của mô hình của bạn. Có người huấn luyện mô hình này bốn lần. Mỗi lượt huấn luyện bắt đầu với các trọng số (weight) riêng, chọn ngẫu nhiên: các điểm từ 1 đến 4.

![Mất mát của mô hình của bạn, và bốn điểm mà các lượt huấn luyện bắt đầu.](figure:four_places)

Từ mỗi điểm, có hướng đi xuống, có hướng đi lên. Mỗi hướng có độ dốc riêng. Có một hướng mà mất mát giảm nhanh nhất, và đó là **hướng xuống nhanh nhất**. Chỉ đoạn đầu của đường đi là đáng kể, ngay sát điểm, chứ không phải nơi mà cuối cùng nó dẫn tới.

## Cần nộp

Ở trang sau, tại mỗi điểm trong bốn điểm có một mũi tên đang chờ. Hãy xoay nó theo hướng xuống nhanh nhất từ điểm đó. Mọi mũi tên đều dài bằng nhau, vì ở đây chỉ có hướng là quan trọng.

Mũi tên lệch nhiều nhất 15° thì đạt. Trên mặt đồng hồ, đó là một nửa khoảng từ giờ này sang giờ kế tiếp.

<!-- hints -->
Từ điểm đó, đi hướng nào thì mất mát giữ nguyên?

<!-- hint -->
Đi một bước nhỏ theo hướng nào thì ra xa đường mức nhất?
<!-- /hints -->
