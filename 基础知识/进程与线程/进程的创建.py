"""
@Author: 匿名用户
@Date: 2026/12/14 18:33
@Desc: 进程的创建

创建进程的方式：

"""
from multiprocessing import Process, current_process, RLock, Pool
import os
import time

"""
直接创建Process类对象
multiprocessing.Process(group=None, target=None, name=None, args=(), kwargs={}, *, daemon=None)
group: None 表示进程组，默认为None
target: 创建进程时执行的函数
name: 进程名，默认为Process-N，N表示进程编号
args: target的可变位置参数
kwargs: target的可变关键字参数
daemon: 默认为None，表示进程是否为守护进程，默认为False，有父进程则继承父进程的daemon属性
"""
def func1(sec = 1):
    for n in range(10):
        print(f"fun1 {n}")
        time.sleep(sec)

def func2(sec = 1):
    for n in range(5):
        print(f"fun2 {n}")
        time.sleep(sec)

def func3():
    while True:
        print("进程任务执行中...")
        time.sleep(1)

def func5(lock):
    for n in range(5):
        with lock:
            print("三", 1)
            time.sleep(1)
            print("国", 2)
            print("杀", 3)

def func6(lock):
    for n in range(8):
        with lock:
            print("炸", 1)
            time.sleep(0.5)
            print("蛋", 2)
            print("堂", 3)

def write_data():
    # p2 = Process(target=read_data, name="读数据进程", daemon=True)
    for n in range(10):
        with open("test.txt", "a", encoding="utf-8") as f:
            f.write("hello world\n")
            f.flush()
            time.sleep(0.5)
        # p2.start()

def read_data():
    with open("test.txt", "r", encoding="utf-8") as f:
        for n in range(10):
            f.seek(0)
            l = len(f.readlines())
            print(f"文件有 {l} 行")
            time.sleep(0.5)

"""
通过继承Process创建进程类
"""
class MyProcess(Process):
    # def __iter__(self, name):
    #     self.name = name
    def run(self):
        print(f"{self.name} 进程开始执行{self.pid=}{os.getpid()=}")

def func7(n):
    time.sleep(1)
    print(f"{n} {os.getpid()} 开始执行")
    return n * n

if __name__ == "__main__":
    lst = [1,2,3,4,5]
    # with Pool(3) as p:
    #     p.map(func7, [1,2,3,4,5]) # 批量提交
    # with Pool(3) as p:
    #     for n in lst:
    #         p.apply(func7, args=(n,)) # 实际为单进程执行，阻塞主进程
    with Pool(3) as p:
        # pl = p.map_async(func7, lst, callback=lambda x: x)
        # print(pl.get())
        plst = [p.apply_async(func7, args=(n,)) for n in lst]
        for nn in plst:
            print(nn.get())

    # mp = MyProcess(name="继承类创建的进程")
    # mp.run() # 不会启动进程
    # mp.start() # 启动进程

    # p2 = Process(target=read_data, name="读数据进程", daemon=True)
    # p2.start()
    # # p2.join()
    # with open("test.txt", "a", encoding="utf-8") as f:
    #     for n in range(10):
    #         f.write("hello world\n")
    #         f.flush()
    #         time.sleep(0.5)

    # p1 = Process(target=func1, name="测试Process类对象创建进程")
    # p1 = Process(target=func1, args=(0.5,))
    # p2 = Process(target=func2)
    # print(f"{p1.name=}, {p2.name=}")
    # p1.start()
    # p1.join()

    # p2.start()
    # p2.join() # 阻塞主进程
    # p1.join()

    # 设置为守护进程
    # 当主进程结束后，子进程也会结束
    # p2 = Process(target=func3, daemon=True)
    # p2.start()
    # time.sleep(3)

    # lock= RLock() # 不可重入锁
    # p1 = Process(target=func5, args=(lock,))
    # p2 = Process(target=func6, args=(lock,))
    # p1.start()
    # p2.start()

    print("主进程结束")

