from tram_sac import TramSac, chuan_hoa_bien_so
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het


MENU = """
===== VOLTGO - QUẢN LÝ TRẠM SẠC =====
1. Xe đến trạm
2. Gọi xe vào trụ sạc
3. Xe rời hàng chờ
4. Xem hàng chờ
5. Đặt lịch sạc
6. Huỷ lịch sạc
7. Hoàn tác lịch
8. Làm lại lịch
9. Tính tiền sạc
10. Đo hiệu năng hàng đợi
0. Thoát
"""


def noi(ds):
    if not ds:
        return "trống"

    return ", ".join(ds)


def main():
    tram = TramSac()
    lich = LichSac()

    print(MENU)

    while True:
        try:
            lua_chon = input("Chọn chức năng (0-10): ").strip()

            if lua_chon == "0":
                print("Tạm biệt!")
                print()
                break

            elif lua_chon == "1":
                bien_so = input("Biển số: ")
                pin = input("Phần trăm pin: ")

                loai, bs = tram.xe_den(bien_so, pin)

                if loai == "uu_tien":
                    print(f"Đã xếp {bs} vào hàng ưu tiên.")
                else:
                    print(f"Đã xếp {bs} vào hàng thường.")

            elif lua_chon == "2":
                bs = tram.goi_xe()

                if bs is None:
                    print("Không có xe đang chờ.")
                else:
                    print(f"Mời xe {bs} vào trụ sạc.")

            elif lua_chon == "3":
                bs = chuan_hoa_bien_so(input("Biển số: "))

                if tram.roi_hang(bs):
                    print(f"Xe {bs} đã rời hàng chờ.")
                else:
                    print("Lỗi: Không tìm thấy xe trong hàng chờ")

            elif lua_chon == "4":
                uu_tien, thuong = tram.so_xe_cho()

                print(
                    f"Ưu tiên ({uu_tien}): "
                    f"{noi(tram.hang_uu_tien.to_list())}"
                )

                print(
                    f"Thường ({thuong}): "
                    f"{noi(tram.hang_thuong.to_list())}"
                )

                print(f"Vừa gọi: {noi(list(tram.gan_day))}")

            elif lua_chon == "5":
                bs = chuan_hoa_bien_so(input("Biển số: "))

                lich.dat_lich(bs)

                print(f"Đã đặt lịch cho {bs}.")
                print(f"Lịch sạc: {noi(lich.ds_lich)}")

            elif lua_chon == "6":
                bs = chuan_hoa_bien_so(input("Biển số: "))

                if lich.huy_lich(bs):
                    print(f"Đã huỷ lịch của {bs}.")
                else:
                    print("Lỗi: Không có lịch của xe này")

                print(f"Lịch sạc: {noi(lich.ds_lich)}")

            elif lua_chon == "7":
                bs = lich.hoan_tac()

                if bs is None:
                    print("Không có thao tác để hoàn tác.")
                else:
                    print(f"Đã hoàn tác thao tác của {bs}.")

                print(f"Lịch sạc: {noi(lich.ds_lich)}")

            elif lua_chon == "8":
                bs = lich.lam_lai()

                if bs is None:
                    print("Không có thao tác để làm lại.")
                else:
                    print(f"Đã làm lại thao tác của {bs}.")

                print(f"Lịch sạc: {noi(lich.ds_lich)}")

            elif lua_chon == "9":
                text_kwh = input("Số kWh: ").strip()

                try:
                    kwh = int(text_kwh)

                    if str(kwh) != text_kwh or not 1 <= kwh <= 200:
                        raise ValueError

                except ValueError:
                    raise ValueError(
                        "Số kWh phải là số nguyên từ 1 đến 200"
                    )

                tien = tien_sac(kwh)

                print(
                    f"Tiền sạc {kwh} kWh: "
                    f"{dinh_dang_tien(tien)}"
                )

            elif lua_chon == "10":
                print(
                    "n | list.pop(0) (ms) | "
                    "LinkedQueue (ms) | deque (ms)"
                )

                ket_qua = do_goi_het([20000, 40000, 80000])

                for dong in ket_qua:
                    print(
                        f"{dong[0]} | {dong[1]} | "
                        f"{dong[2]} | {dong[3]}"
                    )

            else:
                print(
                    "Lựa chọn không hợp lệ, "
                    "vui lòng nhập số từ 0 đến 10."
                )

        except ValueError as loi:
            print(f"Lỗi: {loi}")

        except IndexError as loi:
            print(f"Lỗi: {loi}")

        except (EOFError, KeyboardInterrupt):
            print("\nTạm biệt!")
            break

        print()


if __name__ == "__main__":
    main()