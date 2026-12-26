---
title: Vì sao cách đó hiệu quả
---
Checkpoint này không có mã. Bạn viết một lời giải thích, và một mô hình AI chấm nó theo bảng tiêu chí (rubric) hiện trên trang nộp bài.

## Bạn cần giải thích điều gì

Hai mạng, huấn luyện trên cùng những cảnh, cùng 60 epoch:

- **Không có kết nối tắt (skip connection)**: lời giải mẫu của checkpoint 1 với sáu đầu ra. Encoder của nó có ba khối, sau mỗi khối là một phép gộp lấy giá trị lớn nhất (max pooling) 2×2, nên bản đồ đi từ 64 → 32 → 16 → 8. Một khối ở nút cổ chai (bottleneck) làm việc ở 8×8. Decoder của nó tăng kích thước bản đồ rồi tích chập (convolution), ba lần, 8 → 16 → 32 → 64.
- **Có kết nối tắt**: lời giải mẫu của checkpoint 2. Vẫn là mạng đó, chỉ khác là mỗi khối của decoder nhận thêm bản đồ cùng kích thước của encoder, ghép với bản đồ vừa tăng kích thước bằng `torch.cat`. Có ba kết nối tắt, ở 16×16, 32×32 và 64×64.

Khối nào cũng gồm hai phép tích chập 3×3. Một dây (wire) rộng 1 đến 2 điểm ảnh, một chấm (speck) rộng 2 đến 4 điểm ảnh, còn một hình tròn (disc), hình vuông hay ngôi sao (star) rộng 13 đến 30. Trong bảng dưới đây, cột trái là không có kết nối tắt, cột phải là có, và hàng cuối là tỉ lệ điểm ảnh đúng dọc theo các đường viền.

```
                                         without skips   with skips
mean IoU                                     0.846          0.984
disc                                         0.959          0.993
star                                         0.907          0.992
wire                                         0.687          0.978
speck                                        0.593          0.951
pixels along an outline that are right       87.2%          99.4%
```

## Câu hỏi

**Vì sao các kết nối tắt biến những sợi dây đứt đoạn thành liền mạch, khi mạng không thay đổi gì khác?**

Hãy viết cho một người đã xây mạng của checkpoint 1 và đã thấy dây của nó đứt đoạn, nhưng chưa từng biết đến kết nối tắt. Đọc xong câu trả lời của bạn, họ phải nói được vì sao cách này hiệu quả, chứ không chỉ là nó hiệu quả. Một câu trả lời tốt:

- bắt đầu từ chỗ hỏng: mạng không có kết nối tắt làm mất điều gì của một sợi dây, và mất ở bước nào;
- xét hai bản đồ mà một khối của decoder giờ nhận được, và nói rõ mỗi bản đồ biết gì về cảnh, không biết gì, và vì sao;
- cho biết khi đã có cả hai thì decoder còn phải làm gì, so với trước đây;
- đưa ra một dự đoán và bảo vệ nó. Trong ba kết nối tắt, dây phụ thuộc nhiều nhất vào kết nối nào? Bạn đoán một mạng chỉ giữ kết nối tắt 16×16 sẽ ra sao? Bạn có thể thử cả hai trên test mẫu của checkpoint 2, và số đo được thì càng hay, nhưng phần được chấm là lập luận;
- cho biết vì sao lựa chọn hiển nhiên khác, gộp ít đi, không tốt bằng: mỗi phép gộp bị bỏ trả lại điều gì, và lấy đi điều gì.

Hãy lập luận từ các kích thước ở bất cứ chỗ nào có thể: một ô của bản đồ phủ bao nhiêu điểm ảnh, một giá trị của bản đồ đã nhìn được bao xa, một sợi dây rộng bao nhiêu. Câu trả lời nói rằng kết nối tắt "thêm thông tin" hay "kết hợp các đặc trưng" thì vẫn chưa giải thích được gì.

## Hình thức

Văn xuôi bình thường, bằng lời của bạn, khoảng 150 đến 400 từ. Không cần viết mã. Trang kết quả trích lại đoạn trong câu trả lời đã giúp bạn được từng điểm.
