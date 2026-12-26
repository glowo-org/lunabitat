## Đủ xa, và không xa hơn

Dù có lớp cuối tốt nhất tìm được, backbone bị đóng băng (frozen) vẫn không vượt qua 85%. Mạng của bạn đạt ít nhất 87%, còn lời giải mẫu đạt 92% đến 94%, từ cùng 160 ảnh đó. Backbone buộc phải thay đổi. Nó đi xa đến đâu là do tốc độ học (learning rate) của nó quyết định.

Trong hình dưới, backbone học với các tốc độ khác nhau, còn lớp cuối học với tốc độ 0.01 (ở hai điểm cuối thì cùng tốc độ với backbone). Sau khi tinh chỉnh (fine-tuning), backbone lại được đóng băng và đo bằng một lớp tuyến tính trên các rune vẽ bằng **phấn** của checkpoint 1: đó là phần còn lại của những gì nó từng biết.

![Độ chính xác sau khi tinh chỉnh với các tốc độ học khác nhau. Mỗi thanh nối kết quả thấp nhất với kết quả cao nhất trên ba test.](figure:rates)

- **Quá nhỏ thì backbone không đi tới nơi.** Với 0.0001, sau 1000 bước nó gần như chưa nhúc nhích.
- **Quá lớn thì nó quên mất điểm xuất phát.** Với 0.1, gần một nửa số rune phấn bị đoán sai, và kết quả trên các rune nét rỗng không hơn gì khi huấn luyện *từ đầu* theo đúng cách đó với cùng tốc độ (76% đến 86%). Những epoch đầu tiên đã ghi đè lên các trọng số, và 560 000 ảnh kia không còn tác dụng gì.
- **Ở giữa là một sự đánh đổi.** Mỗi bước tăng cho đến 0.01 đều được thêm độ chính xác với cây bút mới, và mất đi một phần với nét phấn cũ.

Vậy hãy để backbone thay đổi một chút: đủ để các ảnh của bạn sửa được nó, nhưng không nhiều đến mức chúng phải thay thế nó.

## Trung bình và phương sai đi liền với trọng số

Lời giải mẫu giữ các lớp `BatchNorm2d` ở chế độ `train()` và nộp trung bình động (running mean) cùng phương sai động (running variance) có được khi huấn luyện xong. Vẫn cách huấn luyện đó nhưng để các lớp này ở chế độ `eval()` thì chỉ đạt 86% đến 91%: trung bình và phương sai ghi lại từ nét phấn không mô tả đúng những gì một nét rỗng gây ra trong mạng.

Chỉ một sơ suất là hỏng tất cả. Tinh chỉnh ở chế độ `train()`, rồi nộp các trọng số đã huấn luyện kèm trung bình và phương sai *của nét phấn*, thì mạng của bộ chấm chỉ đạt 5%, bằng với đoán bừa: mọi trọng số được huấn luyện cho các giá trị chuẩn hoá theo một kiểu, còn bộ chấm lại chuẩn hoá theo kiểu khác. Một mạng chạy tốt ở chế độ `train()` mà vô dụng ở chế độ `eval()` là đang mắc đúng lỗi này.

## Điểm xuất phát đáng giá bao nhiêu

Điều đó tuỳ vào việc bạn có bao nhiêu nhãn. Bảng dưới vẫn là các rune nét rỗng ấy, với ít ảnh hơn và nhiều ảnh hơn. Từ trái sang phải: số ảnh cho mỗi rune, backbone bị đóng băng với một lớp cuối mới, tinh chỉnh, rồi hai cách huấn luyện từ đầu.

```
pictures     frozen backbone,     fine-tuned     from scratch,     from scratch,
per rune     new last layer                      tuned             first try
 2           65% to 70%           66% to 72%     36% to 48%        14% to 22%
 5           78% to 80%           85% to 88%     77% to 84%        49% to 52%
 8           81% to 84%           92% to 94%     88% to 92%        67% to 73%
20           86% to 87%           97%            96%               88% to 91%
50           88% to 90%           98%            98%               96%
```

"First try" là cách huấn luyện trong thí nghiệm ở checkpoint 1, còn "tuned" là cách tốt nhất tìm được.

Càng ít nhãn, backbone càng đáng giá. Khi mỗi rune chỉ có hai ảnh, đóng băng nó cho kết quả gần bằng tinh chỉnh. Với 50 ảnh, huấn luyện từ đầu đã đuổi kịp, và backbone bị đóng băng đứng cuối: các đặc trưng (feature) của nó không thay đổi được, và một lớp tuyến tính chẳng mấy chốc đã dùng hết những gì chúng có.

Với ảnh chụp thật, các mạng tìm vật thể cũng cho thấy như vậy. Trong "Rethinking ImageNet Pre-training" (2019), He và cộng sự huấn luyện chúng từ trọng số ngẫu nhiên và đuổi kịp các mạng có huấn luyện sẵn, miễn là huấn luyện lâu hơn. Chỉ khi tập ảnh có nhãn bị cắt xuống còn khoảng một nghìn ảnh thì huấn luyện sẵn mới thắng rõ ràng.

Khi một paper dùng một backbone, ba câu hỏi cho bạn biết nên đọc nó thế nào: backbone được huấn luyện trên dữ liệu gì, các ảnh mới khác dữ liệu đó bao xa, và bao nhiêu phần của nó được phép thay đổi.
