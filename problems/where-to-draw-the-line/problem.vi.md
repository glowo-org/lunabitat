Một chiếc drone bay dọc theo một cây cầu và chụp hàng nghìn bức ảnh mặt bê tông. Trong đó có thể có vài ảnh chụp trúng vết nứt, nhưng không ai muốn xem hết tất cả. Vì vậy một mạng nơ-ron xem trước, và cho mỗi ảnh một **điểm số (score)** từ 0 đến 1. Điểm số càng cao thì mạng càng thấy ảnh đó giống ảnh có vết nứt.

Điểm số chưa cho biết phải làm gì với một bức ảnh. Muốn vậy, phải có người chọn một con số, gọi là **ngưỡng (threshold)**. Ảnh có điểm số từ ngưỡng trở lên thì gây ra một **báo động (alarm)**, và sẽ có người xem ảnh đó. Các ảnh còn lại thì không ai xem.

![Tám bức ảnh, mỗi ảnh nằm ở điểm số của nó. Chấm đặc: ảnh có vết nứt. Chấm rỗng: ảnh không có. Ngưỡng này mắc hai lỗi: nó bỏ sót một vết nứt, và một trong các báo động của nó là báo nhầm.](figure:one_cut)

Bây giờ hãy hình dung bạn dời ngưỡng, xuống thấp hơn hoặc lên cao hơn. Dù đặt ở đâu, nó cũng bỏ sót một vết nứt, hoặc báo nhầm, hoặc cả hai.

Các chương trình tìm vật thể trong ảnh cũng có một ngưỡng như vậy: YOLO, trong phiên bản của công ty Ultralytics, chỉ hiện những gì có điểm số từ 0.25 trở lên, trừ khi bạn chọn một số khác.

Lỗi nào tệ hơn? Mạng không thể biết. Điều đó tuỳ vào những người làm việc với các báo động, nên chính họ phải chọn ngưỡng. Rồi mạng được đem sang cây cầu tiếp theo, với ngưỡng vẫn như cũ. Có thể cây cầu đó còn gần như mới, và ở đó vết nứt hiếm hơn nhiều.

Mục tiêu của bài này là chọn được chỗ mà từ đó mạng bắt đầu báo động, và biết lựa chọn ấy phải trả giá bằng gì, cả trên cây cầu mà bạn đã chọn ngưỡng cho nó lẫn trên một cây cầu có vết nứt hiếm hơn.

Bài này không phải viết code. Bạn đếm, tính với những phân số nhỏ, và kéo các thứ vào đúng chỗ trên hình, bằng chuột, ngón tay hoặc các phím mũi tên. Mỗi lượt làm bài nhận những bức ảnh khác.
