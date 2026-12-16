"""
@Author:志哥
@Date:2026/12/15 14:53
@Desc:
"""
from multiprocessing import Process,Queue


def f1(q1):
    for i in range(3):
        q1.put(i)

def f2(q2):
    for i in range(3):
        print(q2.get())


if __name__ == '__main__':
    q = Queue(3)
    p1 =Process(target=f1, args=(q,))
    p2 =Process(target=f2, args=(q,))

    p1.start()
    p2.start()


