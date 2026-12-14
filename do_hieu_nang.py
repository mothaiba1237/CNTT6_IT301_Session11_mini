import timeit
from collections import deque
from ctdl import LinkedQueue


def lay_het_list(ds):
    while ds:
        ds.pop(0)


def lay_het_queue(hang):
    while not hang.is_empty():
        hang.dequeue()


def lay_het_deque(hang):
    while hang:
        hang.popleft()


def do_goi_het(cac_n):
    ket_qua = []

    for n in cac_n:
        # Tạo sẵn dữ liệu trước khi đo.
        ds_list = list(range(n))

        hang_queue = LinkedQueue()
        for i in range(n):
            hang_queue.enqueue(i)

        hang_deque = deque(range(n))

        # Đo thời gian lấy hết phần tử.
        thoi_gian_list = timeit.timeit(
            lambda: lay_het_list(ds_list),
            number=1
        ) * 1000

        thoi_gian_queue = timeit.timeit(
            lambda: lay_het_queue(hang_queue),
            number=1
        ) * 1000

        thoi_gian_deque = timeit.timeit(
            lambda: lay_het_deque(hang_deque),
            number=1
        ) * 1000

        ket_qua.append((
            n,
            round(thoi_gian_list, 1),
            round(thoi_gian_queue, 1),
            round(thoi_gian_deque, 1)
        ))

    return ket_qua