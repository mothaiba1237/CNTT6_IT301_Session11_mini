"""Phần 1 (AI-0): lịch sạc trong ngày có Hoàn tác và Làm lại."""

from ctdl import LinkedStack


class LichSac:
    def __init__(self):
        self.ds_lich = []

        # Thao tác đã thực hiện.
        self._lich_su = LinkedStack()

        # Thao tác đang chờ làm lại.
        self._lam_lai = LinkedStack()

    def dat_lich(self, bien_so):
        """
        Thêm biển số vào cuối danh sách.
        Trùng biển số báo ValueError.
        """
        # HOAN_THIEN
        pass

    def huy_lich(self, bien_so):
        """
        Bỏ biển số khỏi danh sách.
        Trả True nếu tìm thấy, False nếu không.
        """
        # HOAN_THIEN
        pass

    def hoan_tac(self):
        """
        Hoàn tác thao tác gần nhất.
        Không có thao tác thì trả None.
        """
        # HOAN_THIEN
        pass

    def lam_lai(self):
        """
        Làm lại thao tác vừa hoàn tác.
        Không có thao tác thì trả None.
        """
        # HOAN_THIEN
        pass