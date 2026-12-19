---
title: Count the Lines of Text
---
Muốn đọc một trang giấy scan, trước hết máy phải tìm ra các dòng chữ. Bạn sẽ làm bước đầu tiên: đếm số dòng.

![Một trang giấy. Cạnh mỗi hàng điểm ảnh (pixel) là một thanh nằm ngang ở cùng độ cao.](figure:page_and_profile)

Hãy tưởng tượng bạn ép trang giấy theo chiều ngang: trong mỗi hàng, các điểm ảnh tối dồn lại sát nhau, đến khi không còn khoảng trắng nào ở giữa. Kết quả chính là các thanh bên phải. Chúng tạo thành **biểu đồ chiếu ngang** (horizontal projection profile) của trang: mỗi hàng một con số, là lượng mực của hàng đó. Mỗi dòng chữ thành một chỗ nhô. Vậy là thay vì tìm dòng chữ trong ảnh, bạn chỉ cần đếm chỗ nhô trong một dãy $H$ số.

Trang này sạch. Phần lớn các trang khác thì không.

![Có chín chỗ nhô, nhưng chỉ có ba dòng chữ (xanh dương). Các chỗ màu đỏ là đốm bẩn; chỗ số 6 là hai đốm.](figure:specks_and_short_line)

**Đốm bẩn và dòng ngắn.** Dòng nào chỉ có một từ ngắn thì thanh của nó cũng ngắn, nên rất dễ bị bỏ đi cùng với các đốm bẩn. Hãy so chỗ nhô số 5 với những chỗ màu đỏ. Chúng khác nhau ở điểm nào?

![Ba dòng của một trang rộng, vẽ cao gấp đôi thực tế. Hãy so khoảng trống giữa các chỗ nhô.](figure:half_a_degree)

**Trang bị lệch.** Khi trang bị xoay, một đầu của dòng chữ cao hơn đầu kia, nên chỗ nhô của nó trải ra nhiều hàng hơn. Ở một số trang, giữa hai dòng chỉ còn vài hàng trống. Nếu bạn làm mượt biểu đồ hoặc lấp các lỗ nhỏ trên đó, hãy kiểm tra xem hai dòng có bị nối làm một không.

**Nhiễu và ánh sáng không đều.** Các mức xám có nhiễu, và mặt giấy có một phía tối hơn. Điểm ảnh nào được coi là tối là do bạn chọn.

## Nhiệm vụ

```python
def solve(pages: np.ndarray) -> np.ndarray
```

- `pages` có kích thước `(B, H, W)`: $B$ trang ảnh xám, chữ tối trên giấy sáng, giá trị trong $[0, 1]$, $1 \le B \le 30$, $300 \le H \le 800$, $200 \le W \le 600$.
- Trả về một mảng số nguyên kích thước `(B,)`: số dòng chữ trên mỗi trang (từ 2 đến 30).

Các trang này do máy tạo ra: mỗi dòng gồm các "từ" nằm cạnh nhau, là những khối tối cao bằng nhau. Các dòng dài ngắn khác nhau. Chiều cao và khoảng cách của các dòng thay đổi từ trang này sang trang khác, và xê dịch một chút ngay trong một trang. Mỗi trang bị xoay tối đa nửa độ, theo chiều nào cũng có thể.

## Cách chấm

Một test được tính là đạt nếu bạn đếm đúng hoàn toàn ở ít nhất 95% số trang của nó. Với test có ít hơn 20 trang, điều đó nghĩa là phải đúng tất cả.

## Ghi chú

Trước khi viết quy tắc đếm, hãy vẽ biểu đồ chiếu của vài trang. Sau đó thử quy tắc của bạn với bốn trường hợp: một đốm bẩn đứng riêng, vài đốm bẩn ở độ cao gần như nhau, một dòng cuối ngắn, và hai dòng có khoảng trống hẹp ở giữa.
