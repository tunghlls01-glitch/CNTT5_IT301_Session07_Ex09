"""Hàng chờ phát nhạc: danh sách liên kết đơn, mỗi node giữ một chuỗi "MÃ_BÀI - TÊN_BÀI"."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next
        self.code = None


class PlayQueue:
    def __init__(self):
        self.head = None    # bài sẽ phát tiếp theo
        self.tail = None    # bài cuối hàng chờ
        self.size = 0       # số bài đang chờ
        self._codes = set()  # các mã đang có trong hàng chờ

    def add_song(self, code, title):
        """Thêm một bài vào cuối hàng chờ. Trả về thông báo (xem đề, mục 2.1)."""
        code = code.strip().upper()
        title = title.strip()
        if code in self._codes:
            return f"Bài {code} đã có trong hàng chờ."

        bai_moi = Node(f"{code} - {title}")
        bai_moi.code = code
        if self.tail is None:
            self.head = bai_moi
        else:
            # Nối bài mới sau bài cuối hiện tại.
            self.tail.next = bai_moi
        self.tail = bai_moi
        self._codes.add(code)
        self.size += 1
        return f"Đã thêm: {bai_moi.value}"

    def play_next(self):
        """Lấy bài ở đầu hàng chờ ra để phát. Trả về thông báo (xem đề, mục 2.2)."""
        bai = self.head
        if bai is None:
            return "Hàng chờ đang trống, không có bài để phát."

        self.head = bai.next
        if self.head is None:
            self.tail = None
        self._codes.remove(bai.code)
        self.size -= 1
        return f"Đang phát: {bai.value}"

    def remove_song(self, code):
        """Bỏ bài có mã code khỏi hàng chờ. Trả về thông báo (xem đề, mục 2.3)."""
        code = code.strip().upper()
        bai_truoc = None
        bai = self.head
        while bai is not None and bai.code != code:
            bai_truoc = bai
            bai = bai.next

        if bai is None:
            return f"Không tìm thấy bài {code} trong hàng chờ."

        # Nối lại hàng chờ để bỏ qua node cần gỡ.
        if bai_truoc is None:
            self.head = bai.next
        else:
            bai_truoc.next = bai.next

        if bai is self.tail:
            self.tail = bai_truoc
        self._codes.remove(code)
        self.size -= 1
        return f"Đã bỏ: {bai.value}"

    def to_lines(self):
        """Trả về list các dòng hiển thị hàng chờ (xem đề, mục 2.4)."""
        if self.head is None:
            return ["Hàng chờ đang trống."]

        dong_hien_thi = []
        bai = self.head
        while bai is not None:
            dong_hien_thi.append(f"{len(dong_hien_thi) + 1}. {bai.value}")
            bai = bai.next
        return dong_hien_thi


if __name__ == "__main__":
    queue = PlayQueue()
    print(queue.add_song("ZM001", "Bình minh trên phố"))
    print(queue.add_song("  zm002 ", " Mưa đêm "))
    print(queue.add_song("ZM003", "Đường về nhà"))
    print(queue.add_song("zm001", "Bình minh trên phố"))
    print(queue.remove_song("ZM999"))
    print(queue.remove_song("zm003"))
    print(queue.add_song("ZM004", "Phố cũ"))
    for line in queue.to_lines():
        print(line)
    print("Số bài đang chờ:", queue.size)
    print(queue.play_next())
    print(queue.play_next())
    print(queue.play_next())
    print(queue.play_next())
    for line in queue.to_lines():
        print(line)
