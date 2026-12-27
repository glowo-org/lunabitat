## Vào ngày 4, có người đã ghi bằng feet

![Các sai số (error) của chương trình, mỗi nhãn một chấm, theo hai cột của tệp. Cam: các nhãn không khớp. Các chấm của cùng một ngày được dàn sang hai bên chỉ để bạn thấy được hết.](figure:two_columns)

Hãy nhìn hình bên trái trước. Trong các hộp nhỏ cũng như trong các hộp lớn, có những nhãn khớp và những nhãn không khớp. Vậy chiều cao không cho bạn biết nhãn nào thuộc loại nào. Chiều rộng và chân hộp cũng không. Nhưng ngày thì có: cả 100 nhãn không khớp đều từ ngày 4, và ngày 4 không có nhãn nào khác.

Vậy chúng sai ở đâu? Nếu mô hình đúng thì nhãn nhân với chiều cao của hộp bằng khoảng $c$, dù người ở gần hay ở xa. Vì vậy hãy khớp $c$ hai lần:

- năm ngày kia cho $c = 1517$;
- riêng ngày 4 cho $c = 4976$.

$$
\frac{4976}{1517} \approx 3.28
$$

Một mét bằng 3.281 feet (đơn vị đo chiều dài của Anh và Mỹ, số ít là foot). Vào ngày 4, các khoảng cách đã được ghi bằng feet, còn ghi chú của dự án thì nói là mét. Vậy ghi chú đã sai về một ngày. Hãy kiểm tra những gì ghi chú nói về dữ liệu, như bạn kiểm tra một mô hình.

Bạn có thể bỏ ngày 4 đi, hoặc chia các nhãn của nó cho 3.281. Ở đây cả hai cách đều cho dự đoán lệch 0.50 m. Nhưng cách thứ hai giữ lại được 100 nhãn, và bạn chỉ làm được vậy vì đã tìm ra chúng sai ở đâu.

Nửa mét còn lại này phần lớn là do ngẫu nhiên: có người cao hơn $H$, có người thấp hơn.

## Một mô hình học luôn cả lỗi

Lỗi hay gặp là đưa cả ngày vào mô hình, mỗi ngày một con số $c$ riêng. Trông thì như một thành công lớn: trên 600 nhãn, sai số trung bình giảm từ 9.0 m xuống 0.7 m. Nhưng với ngày 4, mô hình bây giờ đã học đơn vị feet. Vì vậy nó đặt những người trong các hộp mới của ngày 4 ở xa gấp hơn ba lần khoảng cách thật của họ, và tính trên mọi hộp mới, sai số là 5.6 m, như lúc đầu.

Vậy trước khi thay đổi một mô hình, hãy vẽ các sai số của nó theo mọi cột mà bạn có, kể cả những cột mà mô hình không dùng. Đó là việc bạn đã làm ở đây, và nó gọi là **phân tích lỗi (error analysis)**: tìm ra nhóm mà mô hình làm sai, đoán vì sao, rồi kiểm tra phỏng đoán đó.

Nhãn sai là chuyện thường gặp, ngay cả trong những tập dữ liệu nổi tiếng: một nghiên cứu về mười tập như vậy ước tính rằng trung bình ít nhất 3.3% số nhãn trong các tập kiểm tra (test set) của chúng là sai (Northcutt và cộng sự, 2021).

Bài nên luyện tiếp là *Robust Line Fitting*. Các điểm sai của bài đó nằm rải rác và không có điểm gì chung, nên không có nguyên nhân nào để tìm, và bạn phải khớp mà không dùng đến chúng.
