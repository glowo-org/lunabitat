Một robot giao hàng nhỏ chạy dọc vỉa hè. Nó có một máy ảnh, và một mô hình phát hiện vật (detector) vẽ một hộp quanh mỗi người trong ảnh. Muốn đi qua một người một cách an toàn, robot phải biết thêm một điều: người này ở cách nó bao xa?

![Cùng một người, vẽ hai lần. Ở khoảng cách gấp đôi, hộp chỉ cao bằng một nửa.](figure:near_and_far)

Chính cái hộp cho bạn biết điều đó. Người ở càng xa thì hộp quanh người đó càng nhỏ. Vì vậy bạn có thể khớp một mô hình với những hộp đã có người đo khoảng cách, và nó cho bạn khoảng cách của mọi hộp mới.

Bạn tham gia dự án này khi nó đang được làm dở. Dữ liệu đã có, mô hình đã được khớp, và nó tệ: trung bình, khoảng cách mà nó cho ra lệch hơn năm mét. Đã có người thử một mô hình có nhiều đầu vào hơn. Cách đó không giúp được gì.

Rất dễ cứ thế làm tiếp, với một mô hình lớn hơn, rồi một mô hình lớn hơn nữa. Nhưng hãy nhìn các sai số (error) trước. Chúng chỉ do ngẫu nhiên thôi sao? Nếu vậy, bạn không học thêm được gì từ chúng. Hay chúng có điểm gì chung? Nếu vậy, điểm chung đó cho bạn biết chỗ nào sai.

Mục tiêu của bài này là đưa sai số từ hơn năm mét xuống dưới 60 cm, bằng cách tìm ra điểm chung của các sai số. Mô hình nào bạn huấn luyện cũng sẽ có sai số, dù nó tìm vật trong ảnh, viết văn bản hay tạo ra ảnh, và đây là cách để tìm ra vì sao.

Bạn cần biết [bình phương tối thiểu (least squares)](concept:least-squares), như trong *The Line Nobody Is On*. *Pinhole Camera Projection* cho thấy vì sao vật ở xa trông nhỏ, nhưng công thức duy nhất bạn cần từ bài đó đã có sẵn trong đề.

Ở bài này bạn không viết hàm `solve`. Bạn tải một tệp về và làm việc trên máy tính của mình, bằng Python với numpy, và vẽ những hình nào bạn muốn (chẳng hạn bằng matplotlib). Rồi bạn nộp những gì mình tìm được. Dữ liệu không đến từ một robot thật: chúng do một chương trình tạo ra. Lượt làm bài nào cũng nhận cùng những dữ liệu này.
