"""
@Author: 匿名用户
@Date: 2026/12/16 08:29
@Desc: day11
"""
import string
import time

"""
1.多线程多进程分别用于什么场景?
多线程用于IO密集型任务：文件操作、
多进程用于CPU密集型任务：数学运算、

2.使用multiprocessing模块创建两个进程，一个进程打印20次 33~66的随机数字，另一个进程打印20次 大小写字母范围内的随机字母 。
  每打印一次睡1s
  等子进程执行完毕 再结束主进程

3.使用threading模块创建4个线程 卖1000张票 不能有重票和负票。

4.创建一个字典 完成对字典数据的 增删改查
"""
from multiprocessing import Process, current_process
from threading import Thread, Lock, current_thread
import random

def print_radomint():
    for x in range(20):
        i = random.randint(33, 66)
        print(f"{current_process().name} 输出随机数 {i}")
        time.sleep(1)

def print_randomchar():
    for x in range(20):
        slt = string.ascii_letters
        s = random.choice(slt)
        print(f"{current_process().name} 输出随机字母 {s}")
        time.sleep(1)

def mai_piao(lock):
    while True:
        with lock:
            global count
            if count <= 0:
                print("票卖完了")
                return
            count -= 1
            print(f"{current_thread().name} 卖了一张票,当前票数：{count}")
            time.sleep(0.2)

if __name__ == "__main__":
    tdict = {}
    # 新增
    tdict.setdefault("name", "王安石") # 不存在可以则新增，存在key则不变
    tdict["age"] = 18 # 不存在key，则新增
    # tdict.update({ "sex": "male" }) # 不存在key，则新增
    # tdict.update({ "name": "李白" }) # 存在的key，则修改
    # 删除
    # tdict.pop("age") # 根据key删除，key不存在则抛异常KeyError
    # del tdict["age"] # 根据key删除，key不存在则抛异常KeyError
    # 修改
    # tdict["age"] = 20 # key存在则修改
    # 查看
    # print(tdict.get("name")) # key不存在则返回None
    # print(tdict["name"]) # key不存在则抛异常KeyError
    # print(tdict.setdefault("name"))

    print(f"{tdict= }")

    # count = 1000
    # t1 = Thread(target=mai_piao, args=(Lock(),))
    # t2 = Thread(target=mai_piao, args=(Lock(),))
    # t3 = Thread(target=mai_piao, args=(Lock(),))
    # t4 = Thread(target=mai_piao, args=(Lock(),))
    # t1.start()
    # t2.start()
    # t3.start()
    # t4.start()

    # p1 = Process(target=print_radomint, name="打印数字进程")
    # p2 = Process(target=print_randomchar, name="打印字母进程")
    # p1.start()
    # p2.start()
    # p1.join()
    # p2.join()

    print("主进程结束")