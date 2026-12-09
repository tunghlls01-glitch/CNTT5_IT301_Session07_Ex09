# Phân tích và thiết kế hàng chờ phát nhạc Zing MP3

## 1. Đầu vào và đầu ra

| Chức năng | Đầu vào | Trả về khi hợp lệ | Trường hợp đặc biệt |
|---|---|---|---|
| `add_song(code, title)` | Mã bài và tên bài, đều là chuỗi. | Thêm vào cuối và trả `Đã thêm: MÃ - Tên bài`. | Bỏ khoảng trắng hai đầu mã và tên, đổi mã sang chữ hoa. Nếu mã đã có, trả `Bài MÃ đã có trong hàng chờ.` và giữ nguyên số bài. |
| `play_next()` | Hàng chờ hiện tại, không cần tham số. | Lấy bài đầu ra và trả `Đang phát: MÃ - Tên bài`. | Nếu hàng chờ rỗng, trả `Hàng chờ đang trống, không có bài để phát.` Sau khi phát bài cuối, cả `head` và `tail` đều bằng `None`. |
| `remove_song(code)` | Mã bài dạng chuỗi. | Gỡ bài có mã đã chuẩn hóa và trả `Đã bỏ: MÃ - Tên bài`. | Nếu không tìm thấy, trả `Không tìm thấy bài MÃ trong hàng chờ.` Nếu bỏ bài cuối, chuyển `tail` về bài đứng trước để có thể nối bài mới. |
| `to_lines()` | Hàng chờ hiện tại, không cần tham số. | Trả danh sách các dòng đánh số từ 1 theo thứ tự phát. | Nếu rỗng, trả `["Hàng chờ đang trống."]`. |

## 2. Giải pháp cho remove_song

Khi duyệt, em giữ hai biến. `bai` là node đang xét, còn `bai_truoc` là node đứng ngay trước nó. Khi tìm thấy bài cần gỡ, em sửa liên kết như sau.

```text
Ban đầu       head → A → B → C → None      tail → C

Bỏ bài đầu    head → B → C → None          tail → C
                    head chuyển sang B

Bỏ bài giữa   head → A → C → None          tail → C
                    A.next chuyển sang C

Bỏ bài cuối   head → A → B → None          tail → B
                    B.next thành None và tail chuyển về B
```

Nếu hàng chờ chỉ có một bài, bài đó vừa là đầu vừa là cuối. Bỏ bài này làm cả `head` và `tail` thành `None`. Mỗi lần gỡ thành công thì giảm `size` đi 1 và xóa mã khỏi tập hợp mã đang chờ.

## 3. Mã giả

### add_song

1. Bỏ khoảng trắng hai đầu mã và tên. Đổi mã sang chữ hoa.
2. Kiểm tra mã trong tập hợp các mã đang chờ. Nếu đã có, trả thông báo trùng mã.
3. Tạo node chứa chuỗi ghép từ mã và tên. Lưu riêng mã trong node để so sánh khi tìm bài.
4. Nếu hàng chờ rỗng, cho `head` trỏ node mới. Nếu đã có bài, cho `tail.next` trỏ node mới.
5. Đặt `tail` thành node mới, thêm mã vào tập hợp, tăng `size` và trả thông báo.

### remove_song

1. Chuẩn hóa mã. Bắt đầu ở `head` và đặt node đứng trước bằng `None`.
2. Đi qua từng node cho đến khi gặp đúng mã hoặc hết hàng chờ.
3. Nếu hết hàng chờ, trả thông báo không tìm thấy.
4. Nếu bỏ node đầu, chuyển `head` sang node kế tiếp. Nếu bỏ node ở vị trí khác, nối node đứng trước với node kế tiếp.
5. Nếu node vừa gỡ là `tail`, đặt `tail` thành node đứng trước. Xóa mã khỏi tập hợp, giảm `size` và trả thông báo.

## 4. Big-O thời gian

Gọi `n` là số bài đang chờ. Tập hợp giúp kiểm tra, thêm và xóa mã trong thời gian trung bình `O(1)`. Các node liên kết giữ thứ tự phát.

| Chức năng | Big-O theo số bài | Lý do |
|---|---|---|
| `add_song` | `O(1)` trung bình | Tra mã trong tập hợp rồi nối node qua `tail`. |
| `play_next` | `O(1)` trung bình | Lấy node đầu, chuyển `head` và xóa mã đã phát khỏi tập hợp. |
| `remove_song` | `O(n)` | Có thể phải duyệt hết hàng chờ để tìm bài và node đứng trước. Khi đã tìm thấy, chỉ sửa vài liên kết. |
| `to_lines` | `O(n)` | Duyệt hết hàng chờ một lần để tạo các dòng hiển thị. |
