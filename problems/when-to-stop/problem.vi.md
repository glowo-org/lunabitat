Một mạng học từ các bức ảnh. Nó đi qua tất cả các ảnh hết lần này đến lần khác, và một lượt đi qua toàn bộ ảnh gọi là một **epoch**. **Mất mát (loss)** là một con số cho biết các câu trả lời của mạng tệ đến đâu, nên việc huấn luyện phải làm cho nó nhỏ.

Nhưng nhỏ trên những ảnh nào? Bạn muốn một mạng làm tốt trên ảnh mới. Vì vậy bạn để riêng ra một số ảnh, gọi là tập kiểm định (validation set). **Mất mát trên tập kiểm định (validation loss)** là mất mát trên những ảnh mà mạng không học.

![Một lượt huấn luyện. Xám: mất mát trên những ảnh mà mạng học. Xanh dương: mất mát trên tập kiểm định.](figure:one_run)

Trên những ảnh mà nó học, mạng ngày càng tốt hơn. Trên những ảnh kia, lúc đầu nó tốt lên, rồi lại kém đi, vì nó bắt đầu học thuộc lòng những ảnh mà nó học. Hiện tượng này gọi là **[quá khớp (overfitting)](concept:overfitting)**.

Vậy một lượt huấn luyện có thể quá ngắn, và cũng có thể quá dài. Mà trong lúc chờ, bạn chỉ thấy được quá khứ. Mất mát trên tập kiểm định đã tăng suốt mấy epoch nay. Thời điểm tốt nhất đã qua rồi, hay vẫn còn một thời điểm tốt hơn ở phía trước?

Mục tiêu của bài này là tìm ra thời điểm tốt nhất để dừng, và chắc chắn rằng không có thời điểm nào tốt hơn. Ở đây, một công thức cho bạn cả đường cong, kể cả phần mà một lượt huấn luyện thật chưa đi tới.

Một lượt huấn luyện dài của một mô hình lớn tốn rất nhiều tiền, nên người ta theo dõi sát mất mát trên tập kiểm định của nó. Câu hỏi này cũng xuất hiện ngay trong học tăng cường (reinforcement learning), nơi một chương trình thường phải chọn: một phần thưởng (reward) ngay bây giờ, hay một phần thưởng lớn hơn về sau?

Bạn cần biết [các quy tắc đạo hàm (differentiation rules)](concept:differentiation-rules), như trong *What One Pixel Costs*, và [$e^x$ cùng logarit](concept:exponentials-and-sigmoid), như trong *Sure and Wrong*. Bạn làm bằng giấy bút, có máy tính bỏ túi thì đỡ công hơn, rồi gõ các con số vào một biểu mẫu. Mỗi lượt làm bài nhận những đường cong khác.

Một thời điểm $t$ có thể nằm giữa hai số nguyên: $t = 7.5$ là giữa epoch thứ tám. Logarit ở đây là logarit tự nhiên (natural logarithm), $\ln$, mà trong code gọi là `log`. Gõ phân số như `7/3`; gõ `3*ln(2)` và `exp(-2)` cũng được. Số thập phân cũng được, nếu đúng đến bốn chữ số thập phân.
