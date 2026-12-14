
"""Bộ kiểm thử riêng FR-04 của VoltGo Station."""

from ss11.voltgo_mini_project.voltgo_station.ctdl import LinkedQueue, LinkedStack
from ss11.voltgo_mini_project.voltgo_station.lich_sac import LichSac


def test_queue_rong():
    q = LinkedQueue()

    assert q.is_empty()
    assert q.size() == 0

    try:
        q.dequeue()
        assert False
    except IndexError as e:
        assert str(e) == "hàng đợi rỗng"


def test_queue_mot_phan_tu():
    q = LinkedQueue()

    q.enqueue("A")

    assert q.peek() == "A"
    assert q.dequeue() == "A"
    assert q.is_empty()
    assert q.head is None
    assert q.tail is None
    assert q.size() == 0


def test_queue_lay_het_roi_them_lai():
    q = LinkedQueue()

    q.enqueue("A")
    q.enqueue("B")

    assert q.dequeue() == "A"
    assert q.dequeue() == "B"

    assert q.is_empty()
    assert q.head is None
    assert q.tail is None

    q.enqueue("C")

    assert q.to_list() == ["C"]
    assert q.dequeue() == "C"


def test_queue_roi_hang_dau_giua_cuoi():
    q = LinkedQueue()

    for x in ["A", "B", "C", "D"]:
        q.enqueue(x)

    assert q.roi_hang("A") is True
    assert q.to_list() == ["B", "C", "D"]

    assert q.roi_hang("C") is True
    assert q.to_list() == ["B", "D"]

    assert q.roi_hang("D") is True
    assert q.to_list() == ["B"]

    assert q.tail.value == "B"
    assert q.size() == 1

    assert q.roi_hang("X") is False


def test_queue_xoa_phan_tu_duy_nhat():
    q = LinkedQueue()

    q.enqueue("A")

    assert q.roi_hang("A") is True
    assert q.head is None
    assert q.tail is None
    assert q.size() == 0


def test_stack_rong():
    s = LinkedStack()

    assert s.is_empty()
    assert s.size() == 0

    try:
        s.pop()
        assert False
    except IndexError as e:
        assert str(e) == "ngăn xếp rỗng"

    try:
        s.peek()
        assert False
    except IndexError as e:
        assert str(e) == "ngăn xếp rỗng"


def test_stack_lifo():
    s = LinkedStack()

    s.push("A")
    s.push("B")
    s.push("C")

    assert s.peek() == "C"
    assert s.pop() == "C"
    assert s.pop() == "B"
    assert s.pop() == "A"

    assert s.is_empty()
    assert s.size() == 0


def test_stack_clear():
    s = LinkedStack()

    s.push(1)
    s.push(2)
    s.push(3)

    s.clear()

    assert s.is_empty()
    assert s.size() == 0
    assert s.head is None


def test_lich_dat_huy_hoan_tac_lam_lai():
    lich = LichSac()

    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")

    assert lich.ds_lich == [
        "51K-111.11",
        "51K-222.22"
    ]

    assert lich.huy_lich("51K-111.11") is True

    assert lich.ds_lich == ["51K-222.22"]

    assert lich.hoan_tac() == "51K-111.11"

    assert lich.ds_lich == [
        "51K-111.11",
        "51K-222.22"
    ]

    assert lich.lam_lai() == "51K-111.11"

    assert lich.ds_lich == ["51K-222.22"]


def test_lich_thao_tac_moi_xoa_lam_lai():
    lich = LichSac()

    lich.dat_lich("51K-111.11")

    assert lich.hoan_tac() == "51K-111.11"

    lich.dat_lich("51K-222.22")

    assert lich.lam_lai() is None

    assert lich.ds_lich == ["51K-222.22"]


def test_lich_huy_va_hoan_tac_dung_vi_tri():
    lich = LichSac()

    lich.dat_lich("51K-111.11")
    lich.dat_lich("51K-222.22")
    lich.dat_lich("51K-333.33")

    assert lich.huy_lich("51K-222.22") is True

    assert lich.ds_lich == [
        "51K-111.11",
        "51K-333.33"
    ]

    assert lich.hoan_tac() == "51K-222.22"

    assert lich.ds_lich == [
        "51K-111.11",
        "51K-222.22",
        "51K-333.33"
    ]
