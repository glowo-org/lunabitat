---
title: Cảnh mới, nhiệm vụ cũ
---
Vẫn những cảnh đó, nhưng có thêm hai loại nữa:

- **dây (wire)**, lớp `4`: những nét mảnh gồm một đến ba đoạn thẳng, rộng từ 1 đến 2 điểm ảnh;
- **chấm (speck)**, lớp `5`: những chấm rộng từ 2 đến 4 điểm ảnh.

Chúng nằm trên mọi thứ khác, và cũng như các hình, chúng sáng hơn hoặc tối hơn những gì chúng đè lên ít nhất 20% dải mức xám. Một cảnh có nhiều nhất 3 dây (cứ hai mươi cảnh thì có một cảnh không có dây nào) và từ 3 đến 7 chấm. Tất cả cộng lại chiếm 2.6% số điểm ảnh.

Bộ chấm vẫn dùng IoU trung bình, giờ tính trên sáu lớp. Riêng dây chiếm một phần sáu điểm số, đúng bằng phần của nền, dù nền có số điểm ảnh gấp bốn mươi lần.

## Thử những gì bạn đã có

Trước khi thay đổi gì, hãy xem mạng bạn vừa nộp đạt xử lý những cảnh này ra sao. Tải test mẫu của checkpoint này về: tệp `.npz` có 800 cảnh huấn luyện kèm mặt nạ (mask), 200 cảnh kiểm tra, và mặt nạ thật của các cảnh kiểm tra đó trong `_test_masks`. Sửa lời giải checkpoint 1 của bạn cho có sáu đầu ra thay vì bốn, giữ nguyên mọi thứ khác, huấn luyện nó trên test mẫu, rồi:

1. tính IoU của từng lớp trong sáu lớp trên các cảnh kiểm tra;
2. vẽ vài mặt nạ của nó cạnh mặt nạ thật, và nhìn vào các dây.

Một dây rộng 1 hoặc 2 điểm ảnh. Còn một ô ở nút cổ chai (bottleneck) của bạn rộng bao nhiêu?

<!-- page -->

Nếu đã chạy thí nghiệm, bạn đã thấy. Huấn luyện trên những cảnh này, lời giải mẫu của checkpoint 1 vẫn đạt IoU 0.95 với hình tròn. Nhưng với dây nó chỉ được 0.59, với chấm 0.48, và trung bình là 0.80. Dây của nó lượn sóng và đứt đoạn, còn nhiều chấm thì mất hẳn.

Decoder phải vẽ một nét rộng một điểm ảnh đi qua một mảng 8×8 điểm ảnh, chỉ từ một lời mô tả. Phần lớn trường hợp nó biết là có dây; nó không còn biết *chính xác ở đâu*. Gộp (pooling) ít đi không phải là cách hay: bỏ một phép gộp thì lấy lại được một phần *ở đâu*, nhưng mất đi một phần *cái gì*.

Vậy hãy giữ nguyên encoder, với cả ba phép gộp. Thông tin *ở đâu* chính xác chưa bao giờ thiếu trong mạng của bạn: khối đầu tiên của encoder tính ra nó, ở 64×64, trước khi có phép gộp nào. Chỉ là khối đó không hề biết mình đang nhìn cái gì. Nút cổ chai biết cái gì, còn khối đầu tiên biết ở đâu. **Hãy sửa mạng để decoder có cả hai.**

## Nhiệm vụ

```python
def solve(train_images: np.ndarray, train_masks: np.ndarray, test_images: np.ndarray) -> np.ndarray
```

- `train_images` có kích thước `(800, 64, 64)`, kiểu `uint8`; `train_masks` có kích thước `(800, 64, 64)`, kiểu `uint8`: các lớp `0` nền, `1` hình tròn, `2` hình vuông, `3` ngôi sao, `4` dây, `5` chấm, nên $K = 6$.
- `test_images` có kích thước `(200, 64, 64)`, kiểu `uint8`, được tạo theo cùng một cách.
- Huấn luyện một mạng ngay trong `solve` và trả về một mảng số nguyên kích thước `(200, 64, 64)`: lớp của từng điểm ảnh trong từng cảnh kiểm tra.

Như trước, mỗi điểm ảnh thuộc trọn về một thứ, và thứ vẽ sau cùng nằm trên: chấm trên dây, dây trên các hình. Dây nằm trọn trong ảnh từ đầu này đến đầu kia.

## Cách chấm

IoU của mỗi lớp được tính gộp trên cả 200 cảnh kiểm tra của một test, như ở checkpoint 1. Một test đạt khi **trung bình của sáu IoU ít nhất là 0.96**; điểm trên trang kết quả là giá trị trung bình đó theo phần nghìn, hiện giống như ở checkpoint 1.

`solve` có **180 giây** cho mỗi test, tính theo thời gian thực, và 6 GB RAM. Có 3 test, chạy lần lượt trong cùng một tiến trình.

## Ghi chú

- Không phải tính lại gì để đưa cho decoder một bản đồ mịn hơn: trên đường đi xuống, encoder đã tạo ra bản đồ ở mọi kích thước. `torch.cat([a, b], dim=1)` ghép hai bản đồ có cùng chiều cao và chiều rộng theo chiều kênh; phép tích chập (convolution) nhận kết quả đó cần số kênh vào bằng tổng số kênh của `a` và `b`.
- Lời giải mẫu là lời giải mẫu của checkpoint 1 thêm ba dòng như thế, huấn luyện 60 epoch thay vì 40: khoảng 25 giây cho mỗi test khi GPU rảnh. Nó đạt khoảng 0.985. Với 30 epoch, nó đạt khoảng 0.97; với 20 epoch, khoảng 0.95, dưới ngưỡng.
- Các chấm chiếm chưa tới một phần trăm số điểm ảnh, nên chúng đóng góp rất ít vào hàm mất mát (loss) và được học sau cùng: nếu mạng quá nhỏ hoặc huấn luyện quá ngắn, IoU của chúng có thể vẫn bằng 0 trong khi mọi thứ khác trông như đã xong. Nếu thông báo của bộ chấm cho thấy điều đó, hãy huấn luyện lâu hơn trước khi nghi ngờ thiết kế.
- Khi một bài nộp chưa đạt, thông báo của bộ chấm liệt kê IoU của từng lớp, và trang kết quả cho xem các điểm ảnh sai trong những cảnh kiểm tra bạn sai nhiều nhất.
