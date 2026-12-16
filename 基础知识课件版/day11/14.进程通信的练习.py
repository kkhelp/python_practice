"""
数字进程 随机发送一个数字 [1,100]
字母进程 随机发送一个字母 [A-Z]
两个进程互相接收对方发送的信息,将收到的数据写到磁盘内
"""

from multiprocessing import Process, Pipe, current_process
import random, string, time


def func_num(c1):
    """
    while True:
        1.获取一个随机数字 [1,100]
        2.发送数字
        3.接收字母
        4.写出到磁盘中
    """
    with open(r"./data/char.txt", "a", encoding="utf-8") as f:
        while True:
            time.sleep(1)
            # 1.获取一个随机数字 [1,100]
            num = random.randint(1, 100)
            # 2.发送数字
            c1.send(num)
            print(f"{current_process().name}发送了一个数字:{num}")
            # 3.接收字母
            c = c1.recv()
            # 4.写出到磁盘中
            f.write(c + "\n")
            f.flush()


def func_char(c2):
    """
    while True:
        1.获取所有的大写字母
        2.随机获取一个 进行发送 字母
        3.接收数字
        4.将数字写到磁盘中
    """
    with open(r"./data/num.txt", "a", encoding="utf-8") as f:
        while True:
            time.sleep(1)
            # 1.获取所有的大写字母
            upper_letter = string.ascii_uppercase
            # 2.随机获取一个 进行发送 字母
            c = random.choice(upper_letter)
            c2.send(c)
            print(f"{current_process().name}发送了一个字母:{c}")
            # 3.接收数字
            num = c2.recv()
            # 4.将数字写到磁盘中
            f.write(str(num) + "\n")
            f.flush()


if __name__ == '__main__':
    c1, c2 = Pipe()

    p1 = Process(target=func_num, args=(c1,), name="数字进程")
    p2 = Process(target=func_char, args=(c2,), name="字母进程")

    p1.start()
    p2.start()
