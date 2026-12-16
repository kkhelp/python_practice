"""
@Author: 匿名用户
@Date: 2026/12/14 19:40
@Desc: 线程
"""
import time
from threading import Lock, Thread, current_thread
from concurrent.futures import ThreadPoolExecutor

def my_lock(lock):
    def middle(func):
        def wrapper(*args, **kwargs):
            with lock:
                return func(*args, **kwargs)
        return wrapper
    return middle

class Piao(Thread):
    piao = 100
    lock = Lock()

    # @my_lock(lock)
    def run(self):
        while True:
            with Piao.lock:
                if Piao.piao <= 0:
                    print("票卖完了")
                    return
                Piao.piao -= 1
                print(f"{self.name} 卖了一张票,当前票数：{Piao.piao}")



def mai_piao(lock, sl = 1):
    while True:
        with lock:
            global piao
            if piao <= 0:
                print("票卖完了")
                return
            piao -= 1
            print(f"{current_thread().name} 卖了一张票,当前票数：{piao}")
            time.sleep(sl)

if __name__ == "__main__":
    # piao = 100
    # lock = Lock()
    # t1 = Thread(target=mai_piao, name="窗口1", args=(lock, 1))
    # t2 = Thread(target=mai_piao, name="窗口2", args=(lock, 0.5))
    # t3 = Thread(target=mai_piao, name="窗口3", args=(lock, 0.7))
    # t4 = Thread(target=mai_piao, name="窗口4", args=(lock, 1.2))
    # t1.start()
    # t2.start()
    # t3.start()
    # t4.start()

    p1 = Piao(name="窗口1")
    p2 = Piao(name="窗口2")
    p3 = Piao(name="窗口3")
    p4 = Piao(name="窗口4")
    p1.start()
    p2.start()
    p3.start()
    p4.start()