Trước khi một công cụ OCR chuyển được trang giấy đã scan thành ký tự, bước phân tích bố cục (layout) phải tách trang đó thành từng dòng. Bạn làm phần đầu tiên: đếm số dòng chữ trên mỗi trang. Mấu chốt là cộng lượng mực trong từng hàng điểm ảnh. Nhờ vậy, trang giấy trở thành một tín hiệu một chiều, gọi là **biên dạng chiếu ngang** (horizontal projection profile), trong đó mỗi dòng chữ là một đỉnh: đếm dòng trở thành đếm đỉnh.

![Hãy nhìn ngang, từng hàng một: hàng càng nhiều mực thì thanh của nó càng dài. Trang này có hai đốm tối và năm dòng chữ, dòng cuối chỉ có một từ.](figure:page_and_profile)

Trang giấy có nền sáng và chữ tối. Mỗi dòng là một dãy "từ" nằm ngang (các khối tối cao bằng nhau, có khoảng hở ở giữa), dài ngắn khác nhau; chỉ một từ đứng riêng cũng là một dòng. Chiều cao dòng và khoảng cách giữa các dòng thay đổi theo từng trang; trong cùng một trang, khoảng cách này cũng xê dịch một chút. Bản scan có thêm nhiễu, độ sáng không đều và những đốm tối rải rác (không phải chữ); trang cũng có thể bị xoay tối đa nửa độ.

## Nhiệm vụ

```python
def solve(pages: np.ndarray) -> np.ndarray
```

- `pages` có kích thước `(B, H, W)`, giá trị trong $[0, 1]$, $1 \le B \le 30$, $300 \le H \le 800$, $200 \le W \le 600$.
- Trả về một mảng số nguyên kích thước `(B,)`: số dòng chữ trên mỗi trang (từ 2 đến 30).

## Cách chấm

Một test đạt nếu số đếm đúng hoàn toàn trên ít nhất 95% số trang của test đó.

## Ghi chú

Cách nào đếm đúng cũng được. Nếu dùng biên dạng chiếu, trước hết hãy quyết định điểm ảnh nào là mực, rồi đếm các đỉnh; nhưng hãy nghĩ xem một đốm tối, một dòng ngắn hay một góc xoay nhỏ làm các đỉnh đó thay đổi thế nào.
