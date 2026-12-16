"""
@Author: 匿名用户
@Date: 2026/12/15 18:33
@Desc: 进程间通信
"""
import time
from multiprocessing import Process, RLock, current_process, Queue, Pool, Manager
import random


def fun1(queue: Queue): # 从队列取数据
    while True:
        val = queue.get()
        if val < 0:
            break
        print(f"fun1 从队列获取数据 {val}")
        time.sleep(1)

def fun2(queue: Queue, count: int = 10): # 向队列写入数据
    while True:
        queue.put(count)
        if count < 0:
            break
        print(f"fun2 向队列写入数据 {count}")
        count -= 1
        time.sleep(0.5)

def production_food(queue: Queue, maxsize: int = 100):
    count = 1
    while count <= maxsize:
        print(f"{current_process().name} 开始生产第 {count} 个食物")
        queue.put(count)
        count += 1
        time.sleep(0.2)
def consume_food(queue: Queue, maxsize: int = 100):
    while True:
        val = queue.get()
        print(f"{current_process().name} 开始消费第 {val} 个食物")
        if val >= maxsize:
            break
        time.sleep(1)

if __name__ == "__main__":
    # 进程池间的通信
    # queue = Manager().Queue()
    # with Pool(3) as p:
    #     p.apply_async(production_food, args=(queue,))
    #     p.apply_async(consume_food, args=(queue,))
    #     p.apply_async(consume_food, args=(queue,))
    #     p.close()
    #     p.join()

    # 进程间的通信
    # count = 10
    # que = Queue()
    # p1 = Process(target=fun1, args=(que,))
    # p2 = Process(target=fun2, args=(que, 10))
    # p1.start()
    # p2.start()

    # que = Queue()
    # prc = Process(target=production_food, name="生产者", args=(que, 10))
    # p1 = Process(target=consume_food, args=(que,))
    # p2 = Process(target=consume_food, args=(que,))
    # p3 = Process(target=consume_food, args=(que,))
    # prc.start()
    # p1.start()
    # p2.start()
    # p3.start()

    print("主进程结束")
