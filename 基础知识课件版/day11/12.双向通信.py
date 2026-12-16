"""
栈: 调用一个函数 栈中开辟一块空间
    先进后出  压子弹  刷盘子
队列: 先进先出  超市排到结账

Pipe
 支持双向通信（默认）：conn1 可以写也可以读，conn2 同理；

  conn.send(数据)：写数据
  conn.recv()：读数据
"""

from multiprocessing import Process, Pipe

def f1(c1):
    # c1 发送数据
    c1.send("安琪拉")
    # c1 接收c2的数据 并展示
    data = c1.recv()
    print("c1接收的数据是:", data)


def f2(c2):
    # c2 接收c1的数据展示
    data = c2.recv()
    print("c2接收的数据是:", data)
    # c2 发送数据
    c2.send("米莱迪")


if __name__ == '__main__':
    c1, c2 = Pipe()

    p1 = Process(target=f1, args=(c1,))
    p2 = Process(target=f2, args=(c2,))

    p1.start()
    p2.start()
