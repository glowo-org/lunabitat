## Trọng số nào cũng cần có chỗ

Một tổng đã bị cắt (clip) chỉ cho bạn biết rằng nó quá nhỏ hoặc quá lớn. Vì vậy, hãy chọn những ảnh sao cho mỗi trọng số (weight) đều có đủ chỗ trong ít nhất một phản hồi.

Trên nền đen, mọi tổng đều bắt đầu từ 0, và trọng số âm không có chỗ. Vậy hãy bắt đầu từ một nền xám đều, với mọi điểm ảnh bằng 50. Bộ lọc (filter) nào có các trọng số cộng lại bằng 1 thì trả về nguyên nền xám này. Bây giờ hãy làm cho một điểm ảnh sáng hơn, 100 thay cho 50. Tại điểm ảnh này và quanh nó, phản hồi thay đổi một lượng bằng 50 lần một trọng số: tăng nếu trọng số dương, và giảm nếu trọng số âm. Từ 50 xuống 0 có đủ chỗ cho một thay đổi bằng 50, nên giờ bạn thấy được cả các trọng số âm, xuống đến $-1$.

Bộ lọc tìm cạnh (edge filter) thì khó hơn. Các trọng số của nó cộng lại bằng 0, nên nền xám đều trở về thành 0, và các trọng số âm lại bị cắt. Để thấy chúng, hãy làm cho điểm ảnh **tối hơn** nền xám, 0 thay cho 50. Khi đó trọng số âm làm phản hồi tăng lên.

![Một bộ lọc tìm cạnh, và phản hồi của nó với một điểm ảnh sáng rồi với một điểm ảnh tối. Phản hồi thứ nhất cho thấy các trọng số dương, phản hồi thứ hai cho thấy các trọng số âm, quay nửa vòng như trước. Quanh phần bạn thấy ở đây, mỗi ảnh còn tiếp tục với cùng màu xám đó.](figure:two_pixels)

Vậy điểm ảnh sáng cho thấy mọi trọng số dương, còn điểm ảnh tối cho thấy mọi trọng số âm. Lần gọi còn lại chỉ gửi nền xám đều, để có cái mà so sánh:

```python
def solve(act):
    picture = np.full((5, 5), 50)
    gray = act(picture)
    picture[2, 2] = 100
    bright = act(picture)
    picture[2, 2] = 0
    dark = act(picture)
    weights = np.where(bright > gray, bright - gray, gray - dark) / 50
    return weights[1:4, 1:4][::-1, ::-1]
```

Ảnh rộng và cao 5 điểm ảnh, để các số 0 ở ngoài ảnh không chạm tới chín điểm ảnh mà bạn đọc.

## Cách nền xám bao xa?

Lỗi hay gặp là đi xa hết mức: một điểm ảnh trắng và một điểm ảnh đen, trên nền xám 128. Hãy lấy một bộ lọc làm nét (sharpener) có 2.6 ở giữa. Với trọng số này, điểm ảnh trắng cho một tổng khoảng 458, và điểm ảnh đen cho một tổng khoảng $-205$. Cả hai đều bị cắt. Với nền xám 50 và các điểm ảnh 100 và 0, không tổng nào mà bạn đọc vượt quá $50 + 3 \cdot 50 = 200$.

Quá gần nền xám cũng không tốt hơn. Phép làm tròn có thể làm một tổng lệch đi 0.5. Với một điểm ảnh chỉ cách nền xám 10, trọng số sẽ lệch $\frac{0.5}{10} = 0.05$, và như vậy là quá nhiều. Với một điểm ảnh cách 50 thì chỉ lệch $\frac{0.5}{50} = 0.01$.

## Tiếp theo

Bộ lọc tìm cạnh trong hình là một trong hai bộ lọc của *Sobel Gradient Magnitude*. Tiếp theo, hãy luyện với bài đó: ở đó bạn áp dụng cả hai để tìm các cạnh trong một bức ảnh.
