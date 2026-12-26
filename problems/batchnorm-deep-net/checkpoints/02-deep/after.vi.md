## Lớp giúp mạng học được, rồi biến mất

Có thêm lớp của bạn, vẫn hai mươi phép tích chập ấy giờ học được. Vậy mà trong mạng bạn nộp lại không có lớp nào như thế.

![Đầu ra của mỗi lớp khác nhau bao nhiêu giữa ảnh này với ảnh khác, trước bước huấn luyện đầu tiên.](figure:spread)

Khi huấn luyện, lớp này đặt lại độ lớn của mỗi kênh sau từng phép tích chập. Trọng số ban đầu tốt hơn, chẳng hạn [khởi tạo He (He initialisation)](concept:weight-initialization), cũng cho độ lớn phù hợp, nhưng chỉ một lần: sau đó quá trình huấn luyện thay đổi các trọng số, và không còn gì giữ độ lớn ấy lại. Với khởi tạo He, mạng thường đạt trong 8 trên 9 lần chạy khi tốc độ học (learning rate) cao nhất là 0.003, 4 trên 9 lần với 0.01, và không lần nào với 0.03. Có lớp của bạn, cả chín lần đều đạt ở mỗi tốc độ đó.

## Gập lớp vào mạng (folding)

Khi đem mạng ra dùng, mọi thứ trong lớp này đều cố định, trừ $x$, nên chỉ cần tính hệ số nhân và độ dịch một lần:

$$a = \frac{\gamma}{\sqrt{\text{running var} + \varepsilon}} \qquad b = \beta - a \cdot \text{running mean}$$

Việc này gọi là **gập (folding)**. Thêm một bước nữa, nhân luôn `a` vào kernel và lấy `b` làm bias của nó, thì lớp này không tốn thêm phép tính nào. Các công cụ chuẩn bị mạng để đem ra dùng làm đúng như vậy ("fuse conv and bn").

## Trung bình và phương sai phải lấy từ dữ liệu giống thật

Gập được như vậy là vì trung bình động và phương sai động mô tả đúng dữ liệu. Dưới đây, lời giải mẫu được huấn luyện một lần trên mỗi test trong ba test, rồi gập với trung bình và phương sai lấy từ những nguồn khác nhau: các giá trị động đã lưu, một lô 64 ảnh huấn luyện, 8 ảnh, 64 ảnh của cùng một ký hiệu, một ảnh duy nhất, và cuối cùng là chỉ dùng $\gamma$ và $\beta$. Các con số là tỉ lệ ảnh kiểm tra đoán đúng, tính bằng phần trăm:

```
                                                test 1    test 2    test 3
the running statistics, as the reference does     99.3     100.0      99.6
one training batch of 64                          99.2      99.9      99.7
8 pictures                                        98.5      90.0      98.1
64 pictures of one class                          88.8      89.7      81.0
a single picture                                  80.8      43.6      59.3
gamma and beta alone, no statistics               10.0      11.2      10.0
```

Chỉ cần một lô 64 ảnh có lẫn nhiều ký hiệu. Càng ít ảnh thì trung bình và phương sai càng nhiều nhiễu, còn nếu chỉ lấy từ một ký hiệu thì chúng chỉ mô tả ký hiệu đó.

Không gập gì cả mà quên gọi `model.eval()` thì bạn cũng gặp đúng chuyện này: mạng chuẩn hoá mỗi lô ảnh kiểm tra bằng trung bình và phương sai của chính lô đó. Nếu lô lớn và có lẫn nhiều ký hiệu, bạn sẽ không nhận ra lỗi. Khi độ chính xác thay đổi theo kích thước lô, hoặc theo thứ tự của tập kiểm tra, hãy xem chỗ này trước tiên.

Vậy khi một paper vẽ khối "conv, BN, ReLU", ô ở giữa là hai hàm: một hàm cần có lô và giúp mạng sâu học được, một hàm chỉ còn là phép nhân và phép cộng.
