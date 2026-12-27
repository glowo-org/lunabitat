## Trung bình có trọng số

Có nhiều bảng như bảng của bạn. Đây là một bảng nữa, cũng do nghĩ ra, với {{ one.all }} trang cho mỗi chương trình:

![Mỗi khung là phép thử của một chương trình. Loại trang nào chiếm càng nhiều trong phép thử thì cột của nó càng rộng, và phần tô màu cao bằng tỉ lệ đúng của chương trình trên loại trang đó.](figure:fooled)

Trước hết hãy so sánh chiều cao. Trên trang in, A đúng {{ A[0] }}% còn B đúng {{ B[0] }}%. Trên trang viết tay, A đúng {{ A[1] }}% còn B đúng {{ B[1] }}%. Vậy A tốt hơn cả hai lần.

Bây giờ hãy so sánh chiều rộng. Trang viết tay khó hơn với cả hai chương trình, mà A được thử trên {{ one.many }} trang viết tay và chỉ {{ one.few }} trang in. Với B thì ngược lại. Bản báo cáo chỉ thấy mỗi khung được tô màu bao nhiêu, và khung của B được tô nhiều hơn.

Hãy lấy tỉ lệ đúng chung của A, và tách nó theo hai loại trang:

$$
\frac{ {{- one.a_right[0] }} + {{ one.a_right[1] -}} }{ {{- one.all -}} } = {{ one.light }} \cdot {{ one.a1 }} + {{ one.heavy }} \cdot {{ one.a2 }} = {{ one.a }}
$$

Đây là một **trung bình có trọng số (weighted average)**. Hai tỉ lệ đúng {{ one.a1 }} và {{ one.a2 }} cho biết A tốt đến đâu. Hai **trọng số (weight)** {{ one.light }} và {{ one.heavy }} cho biết mỗi loại trang chiếm bao nhiêu phần của phép thử, và chúng cộng lại là 1. Các trọng số không nói gì về A: nhóm của A đã chọn chúng khi chọn các trang. Nhưng con số trong bản báo cáo cũng phụ thuộc vào chúng.

Trung bình cộng đơn giản cho cả hai loại trang trọng số một nửa, và như vậy chỉ đúng với một phép thử có số trang của hai loại bằng nhau.

Khi một trong hai bên tốt hơn trên từng phần mà vẫn kém hơn trên toàn bộ, người ta gọi đó là **nghịch lý Simpson (Simpson's paradox)**. Nó cũng xảy ra ngoài các bài tập. Một nghiên cứu năm 1986 so sánh các cách điều trị sỏi thận. Hãy lấy hai cách trong số đó. Với sỏi nhỏ, một cách có tỉ lệ thành công cao hơn cách kia, và với sỏi lớn cũng vậy. Nhưng tính trên tất cả bệnh nhân thì tỉ lệ thành công của nó lại thấp hơn, vì phần lớn bệnh nhân của nó có sỏi lớn, loại khó chữa hơn.

## Tiếp theo

Với hai chương trình này, chính các trọng số quyết định bản báo cáo chọn chương trình nào. Trong phép thử của A, phần trang viết tay phải lớn đến đâu thì bản báo cáo mới chọn B?
