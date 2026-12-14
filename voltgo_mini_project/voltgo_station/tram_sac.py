
"""Phần 2 (AI-1): quản lý hàng chờ trạm sạc."""

from collections import deque
from ss11.voltgo_mini_project.voltgo_station.ctdl import LinkedQueue
NGUONG_UU_TIEN = 20
TOI_DA_UU_TIEN_LIEN_TIEP = 3
SO_XE_GAN_DAY = 5


def chuan_hoa_bien_so(text):
    if not isinstance(text, str):
        raise ValueError("Biển số không hợp lệ")

    bs = text.strip().upper()

    hop_le = (
        len(bs) == 10
        and bs[:2].isdigit()
        and bs[2].isalpha()
        and bs[2].isascii()
        and bs[3] == "-"
        and bs[4:7].isdigit()
        and bs[7] == "."
        and bs[8:10].isdigit()
    )

    if not hop_le:
        raise ValueError("Biển số không hợp lệ")

    return bs


class TramSac:
    def __init__(self):
        self.hang_uu_tien = LinkedQueue()
        self.hang_thuong = LinkedQueue()
        self._lien_tiep = 0
        self.gan_day = deque(maxlen=SO_XE_GAN_DAY)

    def xe_den(self, bien_so_text, pin_text):
        bien_so = chuan_hoa_bien_so(bien_so_text)

        try:
            if isinstance(pin_text, bool):
                raise ValueError

            pin = int(pin_text)

            if str(pin) != str(pin_text).strip():
                raise ValueError

        except (ValueError, TypeError):
            raise ValueError(
                "Pin phải là số nguyên từ 0 đến 100"
            )

        if pin < 0 or pin > 100:
            raise ValueError(
                "Pin phải là số nguyên từ 0 đến 100"
            )

        if (
            bien_so in self.hang_uu_tien.to_list()
            or bien_so in self.hang_thuong.to_list()
        ):
            raise ValueError("Xe đã có trong hàng chờ")

        if pin < NGUONG_UU_TIEN:
            self.hang_uu_tien.enqueue(bien_so)
            return ("uu_tien", bien_so)

        self.hang_thuong.enqueue(bien_so)
        return ("thuong", bien_so)

    def goi_xe(self):
        if (
            self._lien_tiep >= TOI_DA_UU_TIEN_LIEN_TIEP
            and not self.hang_thuong.is_empty()
        ):
            xe = self.hang_thuong.dequeue()
            self._lien_tiep = 0

        elif not self.hang_uu_tien.is_empty():
            xe = self.hang_uu_tien.dequeue()
            self._lien_tiep += 1

        elif not self.hang_thuong.is_empty():
            xe = self.hang_thuong.dequeue()
            self._lien_tiep = 0

        else:
            return None

        self.gan_day.append(xe)
        return xe

    def roi_hang(self, bien_so_text):
        bien_so = chuan_hoa_bien_so(bien_so_text)

        if self.hang_uu_tien.roi_hang(bien_so):
            return True

        if self.hang_thuong.roi_hang(bien_so):
            return True

        return False

    def so_xe_cho(self):
        return (
            self.hang_uu_tien.size(),
            self.hang_thuong.size()
        )
