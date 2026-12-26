Có người chiếu bút laser lên một bức tường lộn xộn. Hãy tìm chấm laser. Trên tường còn những thứ khác cũng sáng, hoặc cũng đỏ. Chỉ chấm laser là vừa sáng vừa đỏ, nên hãy xét cả hai cùng lúc.

Mỗi ảnh RGB có một nền nhiều màu, chuyển màu từ từ, vài thứ gây nhầm lẫn (các đốm trắng, và các mảng đỏ sẫm, xỉn màu, lớn hơn chấm laser nhiều), nhiễu cảm biến, và đúng một **chấm laser**: một hình tròn nhỏ, sáng, đỏ rực (màu bão hoà, saturated), bán kính từ 3 đến 6 điểm ảnh. Trả về tâm của chấm này.

![Một cảnh ví dụ, và những gì mỗi quy tắc bắt được (màu trắng). Chỉ xét độ sáng thì đốm trắng cũng lọt vào, chỉ xét màu đỏ thì mảng đỏ sẫm cũng lọt vào.](figure:one_rule_each)

## Nhiệm vụ

```python
def solve(images: np.ndarray) -> np.ndarray
```

- `images` có kích thước `(B, H, W, 3)`, RGB, giá trị trong $[0, 1]$, $1 \le B \le 30$, $120 \le H, W \le 480$.
- Trả về một mảng kích thước `(B, 2)` chứa toạ độ các tâm $(x, y)$, $x$ = cột, $y$ = hàng.

## Cách chấm

Một ảnh được tính là đúng nếu tâm bạn tìm được cách tâm thật không quá 2 điểm ảnh. Một test đạt nếu ít nhất 95% số ảnh của test đó đúng.

## Ghi chú

- Tách một thứ ra khỏi ảnh bằng một quy tắc trên các kênh của từng điểm ảnh gọi là [phân vùng theo màu (colour segmentation)](concept:color-thresholding). Tâm của phần còn lại là [trọng tâm (centroid)](concept:image-moments) của nó. Chỉ một điểm ảnh lạc ở xa chấm laser cũng đủ kéo trọng tâm lệch đi hơn 2 điểm ảnh.
- "Sáng" ở đây nghĩa là kênh đỏ cao, chứ không phải mức xám cao: trong ảnh xám, chấm laser tối ngang với bức tường.
