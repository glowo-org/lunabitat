---
id: D-023
kind: decision
title: Kỹ năng mà bài chỉ dùng, không dạy, có tính là đã học không
summary: Chín bài dùng một kỹ năng do bài khác dạy; hiện giải xong thì kỹ năng đó được tính là đã học, nên Shorts hỏi cả những từ người học chưa gặp.
level: owner
status: rejected
area: web
links: [D-017, M-009, F-012]
updated: 2026-12-24
---
**Vấn đề**: bạn giải `split-along-a-line` thì `dot-product` được tính là đã học. Bài đó chỉ dùng tích vô hướng; dạy nó là `descriptor-angles`, bạn chưa làm. Vì vậy Shorts hỏi bạn về "bộ mô tả" và độ tương đồng cosin. Có chín bài như vậy.

**Story**: phục vụ "kiến thức cũ được dùng lại đủ thường để không quên" và "biết kỹ năng nào đã vững": điều kiện là thứ được hỏi đúng là thứ đã học.

**Phương án**:
- A. Kỹ năng chỉ dùng thì không thành "đã học"; nếu bạn đã học nó ở bài khác thì lượt giải vẫn tính là một lần ôn. Hệ quả ngay với bạn: `dot-product` trở về chưa học tới khi bạn giải `descriptor-angles`, và Shorts tạm không hỏi nó.
- B. Giữ như hiện nay. Câu hỏi Shorts phải tự giải thích những từ mà chỉ một số bài dạy.

**Owner chọn** (2026-12-24): không đổi gì, vì đề xuất đặt sai vấn đề. Bạn đã biết tích vô hướng thì mới giải được `split-along-a-line`, nên tính là đã học là đúng. Câu hỏi hỏng vì dùng một khái niệm bạn chưa học ("bộ mô tả") mà đề và "See why" đều không giải thích; cách sửa nằm ở câu hỏi (W-017).

**Khuyến nghị lúc đề xuất**: A, vì đúng với nghĩa "đã học", giống cách bạn đã chọn cho bài gate. Quy tắc viết câu hỏi của B đã thêm vào hướng dẫn, và giữ cả khi chọn A.
