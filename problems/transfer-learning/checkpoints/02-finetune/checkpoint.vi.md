---
title: Hai mươi rune, lần thứ hai
---
Hai mươi rune mà backbone chưa từng thấy, và lần này **mỗi rune tám ảnh**: 160 ảnh huấn luyện. Có một điều đã thay đổi, và đó không phải là các rune. Đó là cây bút. Ở đây bạn sẽ biết phải làm gì khi các đặc trưng (feature) của backbone không còn hợp với ảnh của mình.

Bây giờ mỗi nét đều **rỗng**: chỗ mà phấn vẽ một nét đặc, cây bút này chỉ vẽ đường viền của nét, một đường sáng mảnh bao quanh phần giữa tối, hai bên viền cách nhau 2.4 đến 3.6 điểm ảnh. Các nét gặp nhau thì chung một đường viền, nên mỗi rune là một hình khép kín duy nhất. Các nét thừa cũng được vẽ bằng cây bút đó. Mọi thứ khác vẫn như trước: độ xê dịch của các điểm, kích thước, góc xoay, ánh sáng và nhiễu.

## Thử những gì bạn đã có

Tải test mẫu của checkpoint này về. Tệp `.npz` có 160 ảnh huấn luyện, và 2000 ảnh kiểm tra kèm nhãn trong `_test_images` và `_test_labels` để bạn đo.

Hãy chạy nguyên lời giải checkpoint 1 của bạn trên dữ liệu này. Nó trả về một lớp tuyến tính cho các đặc trưng của backbone: hãy tự tính đặc trưng của các ảnh kiểm tra rồi đo độ chính xác của lớp đó. Sau đó thử tìm một lớp tốt hơn.

<!-- page -->

Nếu đã chạy thử, bạn thấy đại khái như sau.

- **Backbone bị đóng băng (frozen) vẫn biết được điều gì đó, nhưng chưa đủ.** Lời giải mẫu của checkpoint 1, để nguyên, đạt 75% đến 79%. Với phấn, nó đạt 98% dù có ít ảnh hơn.
- **Một lớp cuối tốt hơn cũng không cứu được.** Huấn luyện trên cả những bản sao đã dịch đi của các ảnh, nó đạt 81% đến 84%, và thử đủ cách cũng không vượt được 85%.

Backbone học từ nét phấn. Một nét rỗng là hai đường sáng mảnh với khoảng tối ở giữa, và nó không gây ra trong mạng những phản hồi mà một nét đặc gây ra. Lớp tuyến tính có thể cho 128 đặc trưng những trọng số khác. Nó không thể thay đổi việc các đặc trưng ấy phản hồi với cái gì.

Dù vậy, phần lớn những gì backbone biết vẫn đúng: một rune vẫn là các nét nối với nhau ở các điểm của một lưới, và một nét thừa vẫn không thuộc về rune. Chỗ sai nằm bên trong mạng, nơi một lớp cuối mới không với tới được.

## Tinh chỉnh (fine-tuning)

Vậy đừng đóng băng nó. Hãy nạp các trọng số bạn được cho, đặt lên trên một lớp tuyến tính mới có 20 đầu ra, rồi **huấn luyện toàn bộ** trên 160 ảnh, với cùng hàm mất mát (loss) và cùng kiểu vòng lặp như mọi mạng khác. Các trọng số huấn luyện sẵn giờ không còn là mạng cuối cùng nữa. Chúng là điểm xuất phát của việc huấn luyện. Cách làm này gọi là **tinh chỉnh (fine-tuning)**.

## Nộp bài thế nào

Mạng của bộ chấm vẫn là mạng của checkpoint 1, backbone ở trang mở đầu rồi đến `z = f @ W + c`, nhưng lần này **mọi con số trong đó đều là của bạn**: bạn nộp lại cả backbone, theo đúng thứ tự lúc nhận, với các giá trị sau khi bạn huấn luyện.

Trong đó có cả các lớp chuẩn hoá đúng như bộ chấm dùng: $\gamma$, $\beta$, cùng trung bình động (running mean) và phương sai động (running variance) trong công thức ở trang mở đầu. Bộ chấm không bao giờ thấy một lô (batch) nào. Bạn nộp trung bình và phương sai nào thì nó chuẩn hoá bằng đúng những số đó.

## Nhiệm vụ

```python
def solve(backbone: np.ndarray, train_images: np.ndarray, train_labels: np.ndarray) -> np.ndarray
```

- `backbone` có kích thước `(97872,)`, kiểu `float32`: vẫn backbone đó, xếp theo thứ tự nêu ở trang mở đầu.
- `train_images` có kích thước `(160, 32, 32)`, kiểu `uint8`: mỗi rune 8 ảnh, đã xáo trộn. `train_labels` có kích thước `(160,)`: số thứ tự lớp (class id) của các ảnh, `0..19`.
- Trả về một mảng số thực phẳng gồm 100 452 số: trước hết là 97 872 số của backbone của bạn, theo thứ tự ở trang mở đầu (với mỗi khối: `K`, $\gamma$, $\beta$, trung bình động, phương sai động), rồi `W` kích thước `(128, 20)` trải phẳng theo từng hàng, rồi `c` kích thước `(20,)`:

```python
np.concatenate([your_backbone, W.ravel(), c])
```

Có thể dùng numpy và PyTorch (`torch`, không có torchvision). Hãy huấn luyện trên `torch.device("cuda")`.

## Cách chấm

Mỗi test có 2000 ảnh kiểm tra được giấu đi, mỗi rune 100 ảnh, vẽ theo cùng một cách với các ảnh huấn luyện của test đó. Bộ chấm chạy mạng trên những ảnh này với các số của bạn, bằng numpy và float64: ảnh được đổi thang giá trị thành `image / 51 - 1`, bốn khối đúng như định nghĩa ở trang mở đầu, rồi `z = f @ W + c` và `argmax(z)`. Một test đạt khi đúng ít nhất **87%** trong 2000 ảnh.

`solve` có **20 giây** cho mỗi test, tính theo thời gian thực, cho mọi việc: nạp trọng số, chuyển dữ liệu lên GPU, huấn luyện và đóng gói. Giới hạn bộ nhớ là 6 GB RAM. Có 3 test, chạy lần lượt trong cùng một tiến trình.

Huấn luyện trên GPU không lặp lại được chính xác: cùng một đoạn mã, mỗi lần chạy có thể chênh nhau đến một phần trăm. Hãy chừa cho mình một khoảng dư.

Ngoài các ảnh kiểm tra và nhãn của chúng, tệp `.npz` của test mẫu còn có `_frozen_pred`: với mỗi ảnh kiểm tra của test đó, lớp mà backbone để nguyên trả lời, khi có thêm một lớp tuyến tính huấn luyện trên các đặc trưng của nó. Trang kết quả so mạng của bạn với các câu trả lời này.

## Ghi chú

- **Hai loại trọng số.** Lớp cuối mới bắt đầu từ con số không và phải học mọi thứ. Các trọng số của backbone chỉ nên dịch đi vừa đủ cho cây bút mới. Hoặc một [tốc độ học (learning rate)](concept:stochastic-gradient-descent) phải hợp với cả hai, hoặc mỗi bên có tốc độ riêng: bộ tối ưu (optimiser) nhận được một danh sách các nhóm, `[{"params": head.parameters(), "lr": ...}, {"params": body.parameters(), "lr": ...}]`. Cách nào cũng có thể đạt. Trước khi chọn hẳn, hãy đo xem tốc độ lớn gấp mười và nhỏ đi mười lần so với tốc độ của bạn cho kết quả gì.
- Có điểm xuất phát huấn luyện sẵn thì 160 ảnh vẫn là ít, và giờ mọi trọng số đều được tự do khớp theo chúng. Những gì giúp một mạng huấn luyện từ đầu không học thuộc lòng các ảnh của nó thì ở đây vẫn có ích.
- Trong lúc tinh chỉnh, một `BatchNorm2d` có thể ở chế độ `train()`, khi đó trung bình động và phương sai động của nó dịch dần về phía các ảnh mới, hoặc ở chế độ `eval()`, khi đó nó giữ nguyên những số đi kèm backbone. Hãy thử cả hai.
- Trung bình động và phương sai động là **buffer**, không phải tham số: `model.parameters()` không liệt kê chúng, còn `model.state_dict()` thì có.
- **Kiểm tra trước khi nộp.** Tự chạy lượt tính xuôi (forward pass) của bộ chấm với mảng phẳng của bạn, trên các ảnh kiểm tra của test mẫu, rồi so với điểm số của mô hình bạn đã huấn luyện, ở chế độ `eval()`. Chúng phải khớp nhau đến khoảng ba chữ số. Nếu mô hình ấy có độ chính xác tốt ở chế độ `train()` mà kém ở chế độ `eval()`, hãy xem lại trung bình động và phương sai động.
- Lời giải mẫu huấn luyện mọi thứ với một tốc độ học duy nhất, trên các bản sao đã dịch đi của các ảnh, trong 100 epoch. Mỗi test mất một đến ba giây và đạt 92% đến 94%.
- Bộ chấm chỉ thấy 100 452 số chứ không biết bạn làm ra chúng bằng cách nào. Chỉ tinh chỉnh khối cuối cùng cũng đạt (88% đến 91%), và huấn luyện từ đầu cũng vậy, trong gần như mọi lần chạy, khi đã chọn kỹ cách huấn luyện. Trong tất cả những cách đã thử, một backbone nộp lại với các phép tích chập giữ nguyên luôn nằm dưới ngưỡng.
- Trang kết quả vẽ những ảnh kiểm tra mà mạng của bạn đoán sai, bên cạnh kết quả của backbone bị đóng băng với một lớp tuyến tính trên cùng những ảnh đó.
