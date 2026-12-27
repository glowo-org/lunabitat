## Một điểm ảnh nhỏ đại diện cho mười sáu điểm ảnh

Hãy nhìn một hàng của một ảnh chụp có sọc mịn:

![Trên: 32 điểm ảnh của một ảnh chụp. Chương trình giữ lại những điểm ảnh có khung cam. Giữa: những gì nó giữ lại, cứ bốn điểm ảnh thì một. Dưới: trung bình của mỗi nhóm bốn điểm ảnh.](figure:picked)

Một điểm ảnh nhỏ đại diện cho 4×4 điểm ảnh của ảnh chụp. `gray[::4, ::4]` giữ lại một trong mười sáu điểm ảnh này và bỏ mười lăm điểm ảnh kia. Trên một bức tường, cả mười sáu đều giống nhau, nên không mất gì. Trên một chiếc áo kẻ sọc, một số điểm ảnh tối và một số sáng, và một mình điểm ảnh được giữ lại quyết định.

Bây giờ hãy đi theo các khung cam. Một sọc tối và một sọc sáng cộng lại rộng gần 4 điểm ảnh, nhưng không đúng bằng 4. Vì vậy khung nào cũng rơi vào gần như cùng một chỗ của sọc như khung trước nó, chỉ xa hơn một chút. Suốt một đoạn, các khung đều rơi vào sọc tối, rồi suốt một đoạn đều rơi vào sọc sáng. Như vậy là có một sọc tối to và một sọc sáng to, mà không ai vẽ chúng. Những hoa văn không có thật như thế được gọi là **răng cưa (aliasing)**.

Cách sửa là để cả mười sáu điểm ảnh đều góp phần, và lấy trung bình của chúng:

```python
    small = gray.reshape(side // 4, 4, side // 4, 4).mean(axis=(1, 3))
```

`reshape` cắt ảnh thành các khối 4×4: trục 1 và trục 3 đếm các điểm ảnh bên trong một khối. Trong hàng dưới cùng của hình, trung bình nào cũng gồm hai điểm ảnh tối và hai điểm ảnh sáng, nên tất cả là một màu xám đều.

![Trái: ảnh huấn luyện lúc đầu. Phải: cùng ảnh chụp đó, sau khi sửa. Chỉ còn lại những dấu vết mờ nhạt.](figure:both)

Vẫn còn lại một chút, vì một sọc tối và một sọc sáng không lấp đầy đúng một khối bốn điểm ảnh.

Trong các ảnh của bộ chấm, sọc giả giảm từ khoảng 80 mức xám xuống khoảng 3. Làm mờ (blur) cũng được, nếu làm trước khi bỏ các điểm ảnh và làm mờ đủ rộng: [làm mờ trước, rồi cứ bốn điểm ảnh giữ lại một](concept:anti-aliased-downsampling).

## Làm mờ sau thì đã muộn

Lỗi hay gặp là để nguyên `gray[::4, ::4]` rồi làm mờ ảnh nhỏ. Lúc đó, mười lăm trong mười sáu điểm ảnh đã mất. Một sọc giả rộng vài điểm ảnh nhỏ, và không phép làm mờ nào biết được rằng nó là giả. Lấy trung bình của 3×3 điểm ảnh nhỏ thì vẫn còn lại khoảng 60 trong 80 mức xám, và còn làm hỏng các mép của mọi thứ khác.

Parmar, Zhang và Zhu (2021) thấy rằng các chương trình thu nhỏ ảnh thông dụng cũng bỏ điểm ảnh mà không làm mờ đủ, và điều này làm thay đổi các điểm số dùng để so sánh những mô hình tạo ảnh.

## Tiếp theo

*Gaussian Pyramid* giảm nửa kích thước một bức ảnh, lặp đi lặp lại. Tiếp theo, hãy luyện với bài đó: ở đó bạn làm mờ bằng các trọng số không bằng nhau, và các điểm ảnh gần giữa góp phần nhiều hơn.
