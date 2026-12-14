"""Phần 1 (AI-0): thư viện cấu trúc dữ liệu tuyến tính của VoltGo.

LinkedQueue và LinkedStack lưu dữ liệu bằng các Node nối nhau;
không dùng list hay collections.deque bên trong.
"""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class LinkedQueue:
    """Hàng đợi: vào ở cuối (tail), ra ở đầu (head)."""

    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def is_empty(self):
        """Có sẵn."""
        return self.head is None

    def peek(self):
        """Có sẵn."""
        if self.head is None:
            raise IndexError("hàng đợi rỗng")
        return self.head.value

    def to_list(self):
        """Có sẵn."""
        ket_qua = []
        current = self.head

        while current is not None:
            ket_qua.append(current.value)
            current = current.next

        return ket_qua

    def enqueue(self, value):
        """Thêm value vào cuối hàng, O(1)."""
        # HOAN_THIEN
        pass

    def dequeue(self):
        """Lấy phần tử đầu hàng, O(1)."""
        # HOAN_THIEN
        pass

    def size(self):
        """Số phần tử, O(1)."""
        # HOAN_THIEN
        pass

    def roi_hang(self, value):
        """Bỏ node đầu tiên có giá trị value."""
        # HOAN_THIEN
        pass


class LinkedStack:
    """Ngăn xếp: head là đỉnh."""

    def __init__(self):
        self.head = None
        self._size = 0

    def is_empty(self):
        """Có sẵn."""
        return self.head is None

    def push(self, value):
        """Đặt value lên đỉnh, O(1)."""
        # HOAN_THIEN
        pass

    def pop(self):
        """Lấy phần tử ở đỉnh, O(1)."""
        # HOAN_THIEN
        pass

    def peek(self):
        """Xem phần tử ở đỉnh."""
        # HOAN_THIEN
        pass

    def size(self):
        """Số phần tử, O(1)."""
        # HOAN_THIEN
        pass

    def clear(self):
        """Xóa toàn bộ phần tử, O(1)."""
        # HOAN_THIEN
        pass