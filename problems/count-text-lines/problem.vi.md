Trước khi một công cụ OCR (chương trình biến ảnh chụp chữ thành ký tự) đọc được một trang giấy, cần tìm ra các dòng chữ trên trang đó. Bạn làm phần đầu tiên: nhìn một trang đã scan và cho biết nó có bao nhiêu dòng.

![Một trang nhỏ, vẽ không có nhiễu. Trang này có năm dòng chữ. Dòng cuối chỉ có một từ, và nó vẫn được tính. Hai đốm (khoanh đỏ) là vết bẩn, không phải chữ.](figure:what_counts)

**Trang giấy.** Giấy thì sáng, chữ thì tối. Một dòng là một dãy "từ" nằm ngang: các khối tối cao bằng nhau, có khoảng hở ở giữa. Có dòng dài, có dòng ngắn. Chiều cao dòng và khoảng cách giữa các dòng thay đổi theo từng trang. Trong cùng một trang, các dòng cao bằng nhau, nhưng khoảng cách giữa chúng vẫn xê dịch một chút.

**Bản scan.** Máy scan gây thêm vài rắc rối. Pixel nào cũng có một ít nhiễu, độ sáng không đều trên trang, và có thể có những đốm tối nằm rải rác. Trang cũng có thể bị xoay tối đa nửa độ, nên đầu dòng có thể cao hơn hoặc thấp hơn cuối dòng vài hàng pixel.

## Nhiệm vụ

```python
def solve(pages: np.ndarray) -> np.ndarray
```

- `pages` có kích thước `(B, H, W)`, giá trị trong $[0, 1]$, $1 \le B \le 30$, $300 \le H \le 800$, $200 \le W \le 600$.
- Trả về một mảng số nguyên kích thước `(B,)`: số dòng chữ trên mỗi trang (từ 2 đến 30).

## Cách chấm

Một test đạt nếu số đếm đúng hoàn toàn trên ít nhất 95% số trang của test đó.

## Ghi chú

Cách nào đếm đúng cũng được. Một cách kinh điển là **biên dạng chiếu ngang** (horizontal projection profile): với mỗi hàng pixel của trang, hãy đo xem hàng đó có bao nhiêu mực. Bạn được mỗi hàng một con số. Mỗi dòng chữ tạo ra một đỉnh, còn phần giấy giữa hai dòng tạo ra một khoảng trống. Giờ bạn đếm đỉnh thay vì đếm dòng. Trước đó, bạn phải quyết định pixel nào là mực. Hãy nhớ đến nhiễu và độ sáng không đều.

![Vẫn trang đó, bỏ các đốm đi. Hãy nhìn ngang, từng hàng một: hàng càng nhiều mực thì thanh của nó càng dài. Năm dòng, năm đỉnh.](figure:page_and_profile)

Trên bản scan thật, các đỉnh không gọn gàng như vậy. Hãy nhìn xem một đốm làm gì: các hàng của nó cũng có mực, nên nó tạo ra một đỉnh tí hon của riêng mình. Một dòng ngắn cũng tạo ra một đỉnh nhỏ, nhưng đỉnh đó thì phải tính. Làm sao phân biệt đỉnh của một đốm với đỉnh của một dòng ngắn?

![Phần dưới của trang, có cả các đốm. Hai đỉnh đỏ không được tính; đỉnh cam thì phải tính.](figure:speck_and_short_line)

Xoay một chút cũng có ảnh hưởng. Khi trang bị xoay, hai đầu của một dòng nằm ở những hàng khác nhau, nên đỉnh của nó trải ra nhiều hàng hơn và có hai sườn dốc, còn khoảng trống tới dòng kế tiếp thì hẹp lại.

![Hai dòng chạy ngang một trang rộng (phía trên) và biên dạng của chúng, với các hàng được vẽ to hơn (phía dưới). Nhìn trang thì khó thấy nửa độ, nhưng nó làm số hàng trống giữa hai đỉnh ít đi.](figure:half_degree)
