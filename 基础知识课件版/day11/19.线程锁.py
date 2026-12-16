"""

"""
import time
from threading import Thread, Lock


def f1(lock):
    for i in range(10):
        lock.acquire()
        print("乌")
        print("龟")
        time.sleep(1)
        print("跑")
        lock.release()


def f2(lock):
    for i in range(10):
        with lock:
            print("兔")
            time.sleep(1)
            print("子")
            print("跑")


if __name__ == '__main__':
    lock = Lock()
    t1 = Thread(target=f1, args=(lock,))
    t1.start()
    Thread(target=f2, kwargs={"lock": lock}).start()
