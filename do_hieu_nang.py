
"""Phần 2 (AI-1): đo thời gian lấy hết n phần tử."""

import timeit
from collections import deque
from ctdl import LinkedQueue


def do_goi_het(cac_n):
    """Đo thời gian lấy hết phần tử bằng list, LinkedQueue và deque."""

    ket_qua = []

    for n in cac_n:

        # Chuẩn bị dữ liệu trước khi đo
        ds_list = list(range(n))

        queue = LinkedQueue()
        for i in range(n):
            queue.enqueue(i)

        ds_deque = deque(range(n))

        # Đo list.pop(0)
        def lay_list():
            while ds_list:
                ds_list.pop(0)

        # Đo LinkedQueue.dequeue
        def lay_linked():
            while not queue.is_empty():
                queue.dequeue()

        # Đo deque.popleft
        def lay_deque():
            while ds_deque:
                ds_deque.popleft()

        ms_list = timeit.timeit(
            lay_list,
            number=1
        ) * 1000

        ms_linked = timeit.timeit(
            lay_linked,
            number=1
        ) * 1000

        ms_deque = timeit.timeit(
            lay_deque,
            number=1
        ) * 1000

        ket_qua.append((
            n,
            round(ms_list, 1),
            round(ms_linked, 1),
            round(ms_deque, 1)
        ))

    return ket_qua
