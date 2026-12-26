Một cạnh (edge) trong ảnh hiếm khi rõ như nhau ở mọi chỗ. Một chiếc cốc sẫm màu đứng trước bức tường sáng, và đường viền của nó sắc nét. Xuống dưới một chút, trong bóng râm, vẫn đường viền đó lại mờ.

Vì vậy một bộ dò cạnh (edge detector) kinh điển, bộ dò **Canny**, dùng hai ngưỡng (threshold). Nó gọi một điểm ảnh là **mạnh (strong)** khi bức ảnh thay đổi nhiều ở đó, và là **yếu (weak)** khi bức ảnh thay đổi ít hơn, nhưng vẫn rõ. Các điểm còn lại bị bỏ. Điểm mạnh luôn được giữ lại. Điểm yếu có thể là một đoạn mờ của cạnh, hoặc chỉ là nhiễu (noise). Bước cuối của Canny quyết định: một điểm yếu được giữ lại nếu có một chuỗi (chain) điểm yếu nối nó với một điểm mạnh.

![Trước mũi tên: một mảnh nhỏ của bức ảnh sau khi dùng hai ngưỡng. Màu đen là điểm mạnh, vòng tròn là điểm yếu. Sau mũi tên: những gì bước cuối của Canny giữ lại. Xanh lá: các điểm yếu được giữ.](figure:two_thresholds)

Muốn chắc chắn, chương trình phải đi theo mọi chuỗi đến tận cùng. Nhưng có một cách đơn giản hơn, trông rất hấp dẫn: đi qua cả bức ảnh, hết điểm ảnh này đến điểm ảnh khác, và ở mỗi điểm hỏi cùng một câu hỏi ngắn. Một chương trình như vậy viết năm phút là xong, và nó có thể đúng trên mọi bức ảnh mà tác giả của nó đem ra thử. Vậy mà vẫn có những bức ảnh khiến nó làm mất một đoạn cạnh. Không có thông báo lỗi nào. Chỉ là các điểm ảnh đó không còn nữa.

Mục tiêu của bài này là vẽ ra cái cạnh mà một chương trình như vậy làm mất, vì nó ngừng tìm quá sớm. Muốn thế, bạn phải thấy được một lần đi qua bức ảnh có thể theo một chuỗi đến đâu.

Điều này đáng học không chỉ vì các cạnh. Trong nghiên cứu, những lỗi gây thiệt hại nhiều nhất thường là lỗi im lặng: chương trình vẫn chạy, và các con số trông vẫn ổn. Khi đó, một đầu vào nhỏ làm lộ ra lỗi đáng giá hơn mười nghìn đầu vào ngẫu nhiên không làm lộ ra gì.

Bạn nên biết [thành phần liên thông (connected components)](concept:connected-components) với 8 điểm ảnh kề là gì. Phần code phải viết rất ít: một hàm trả về một bản đồ nhỏ. Bạn có thể tự gõ bản đồ đó bằng tay.
