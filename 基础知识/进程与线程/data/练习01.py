"""
@Author: 匿名用户
@Date: 2026/12/15 15:22
@Desc: 练习01
"""
import string
import time

"""
1.
  进程池 读取 5个文件 获取每一个文件的大小 并返回
  xxx=len(read())
  返回 python1.txt 字符数量是 xxx
  map



2.
A进程随机发送一个数字 [1,100]
B进程随机发送一个字母 [A-Z]
两个进程互相接收对方发送的信息,将收到的数据写到磁盘内
"""

from multiprocessing import Pool, Pipe, Process
import random

def read_file(name):
    with open(name, "r", encoding="utf-8") as f:
        return f"读取文件 {name} 字符数量是 {len(f.read())}"

def write_str(data: str):
    with open("test.txt", "a", encoding="utf-8") as f:
        f.write(data)
        f.flush()

def fun1(conn):
    for n in range(50):
        sul = string.ascii_uppercase
        s = random.choice(sul)
        conn.send(s)
        val = conn.recv()
        write_str(f"fun1 发送数据 {s}，接收数据 {val} \n")

def fun2(conn):
    for n in range(50):
        s = random.choice(range(1, 101))
        conn.send(s)
        val = conn.recv()
        # write_str(val)
        write_str(f"fun2 发送数据 {s}，接收数据 {val} \n")
        # time.sleep(0.5)


if __name__ == "__main__":
    # with Pool(5) as p:
    #     fp = [p.apply_async(read_file, args=(f"python{n}.txt",)) for n in range(1, 6)]
    #     for n in fp:
    #         print(n.get())
    #     p.close()
    #     p.join()
    conn1, conn2 = Pipe()
    p1 = Process(target=fun1, args=(conn1,))
    p2 = Process(target=fun2, args=(conn2,))
    p1.start()
    p2.start()

    conn1.close()
    conn2.close()






    print("主进程结束")