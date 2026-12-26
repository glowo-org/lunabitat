Một người đang gán nhãn cho một video. Ở một khung hình (frame), họ vẽ một **hộp (box)** quanh một chiếc xe, rồi dừng lại. Hộp nằm yên ở đó. Chiếc xe thì chạy tiếp.

![Cùng một hộp (xanh dương) trên ba khung hình, và hộp vừa khít chiếc xe ở từng khung hình (cam). Dưới mỗi hình là IoU và khoảng cách giữa hai tâm.](figure:left_behind)

Hai con số cho biết hộp cũ còn tốt đến đâu. [IoU](concept:intersection-over-union) là diện tích phần giao (intersection) của hai hộp, chia cho diện tích phần hợp (union), tức là toàn bộ vùng mà hai hộp phủ khi gộp lại. Nó bằng 1 khi hai hộp trùng khít, và bằng 0 khi chúng không chạm nhau. **Khoảng cách tâm (centre distance)** là số điểm ảnh (pixel) nằm giữa hai tâm của chúng. Những chương trình bám theo một vật trong video, gọi là **bộ theo dõi (tracker)**, thường được so sánh bằng cả hai con số này.

Khi chiếc xe chạy tiếp, cả hai con số đều xấu đi. Nhưng nhanh đến mức nào? Lệch thêm một điểm ảnh thì mất bao nhiêu? Đó là một độ dốc (slope), và bạn đã biết cách tìm độ dốc bằng một bước nhỏ. Cái khó nằm ở công thức: IoU là một phân số có diện tích ở cả tử số lẫn mẫu số, còn khoảng cách là một căn bậc hai. Khi có thêm một bước trong đó, công thức như vậy trở nên rất dài.

Mục tiêu của bài này là biết một hộp xấu đi nhanh đến đâu, theo mỗi con số trên, mà không phải tính toán dài dòng. Một công thức dài là vài công thức đơn giản ghép lại với nhau. Khi bạn biết độ dốc của các công thức đơn giản, mỗi cách ghép có một quy tắc, và quy tắc đó cho bạn độ dốc của cả công thức.

Việc huấn luyện cũng làm như vậy. Một mạng là một công thức rất dài. Chương trình tách nó thành những công thức đơn giản, và nhờ vậy biết mỗi trọng số (weight) nên thay đổi thế nào.

Bạn cần hiểu [đạo hàm (derivative)](concept:derivative-as-slope) là một độ dốc, như trong *Contrast Is a Slope*. Bạn làm bằng giấy bút, có máy tính bỏ túi thì đỡ công hơn, rồi gõ các con số vào một biểu mẫu. Mỗi lượt làm bài nhận những hộp khác.

Từ đây trở đi, "hộp" là hộp xanh dương, không bao giờ di chuyển. "Vật (object)" là hộp cam, vừa khít chiếc xe ở khung hình mà bạn đang xét. Độ dài tính bằng điểm ảnh. Thời gian tính bằng khung hình, kể từ khung hình mà hộp được vẽ. Vật di chuyển với tốc độ không đổi, kể cả ở giữa hai khung hình. Gõ phân số như `7/3`. Số thập phân cũng được, nếu đúng đến bốn chữ số thập phân.
