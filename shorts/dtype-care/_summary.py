"""dtype-care, in short: what See why opens."""

COMPOSER = "Opus 5.6"
REVIEWER = "Opus 5.6"

TITLE = {"en": "Choosing a number type", "vi": "Chọn kiểu dữ liệu"}
ALSO = ["dtype", "integer overflow", "wraparound", "type casting", "integer rounding"]

TEXT = {
    "en": r"""**Dtype care** is choosing a number type that holds every value on the way, not only the result.

- `uint8` holds 0 to 255 and **silently wraps around**: $250 + 10$ gives 4, $3 - 5$ gives 254. Work in `int32`, cast to `uint8` last.
- **Integers are exact**: `a//b` rounds down, `(a+b//2)//b` to the nearest, halves up. A [float](concept:float-precision) may land just below a whole number, and rounding down then loses 1.
- Above $2^{24}$, `float32` merges some whole numbers. Casting back does not separate them.

Copying pixels keeps their type.""",
    "vi": r"""**Chọn kiểu dữ liệu** là tìm kiểu chứa được mọi giá trị trong lúc tính, không chỉ kết quả cuối.

- `uint8` chứa từ 0 đến 255, vượt ra ngoài thì **quay vòng** mà không báo lỗi: $250 + 10$ thành 4, $3 - 5$ thành 254. Hãy tính bằng `int32`, cuối cùng mới đổi về `uint8`.
- **Số nguyên luôn chính xác**: `a//b` làm tròn xuống, `(a+b//2)//b` làm tròn đến số gần nhất, đúng nửa thì làm tròn lên. [Số thực](concept:float-precision) có thể rơi ngay dưới một số nguyên, làm tròn xuống sẽ thiếu 1.
- Trên $2^{24}$, `float32` nhập một số cặp số nguyên liền nhau làm một. Đổi kiểu trở lại không tách được chúng.

Chép điểm ảnh thì giữ nguyên kiểu.""",
}
