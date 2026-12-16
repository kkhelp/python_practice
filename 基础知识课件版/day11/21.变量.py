"""
Python 全局解释器锁（Global Interpreter Lock, 简称 GIL）是一个锁，同一进程内 ,同一时间只允许一个线程保持 Python 解释器的控制权
GIL: 同一个进程内 同一时间 只能有一个线程操作 python 字节码


CPU密集型任务: 多进程   科学计算
IO密集型任务: 多线程    文件操作 网络请求

"""

def add():
    m=20
    n=10
    print(m+n)
    # count+=20
    print(count)


import dis
if __name__ == '__main__':
    count=10
    add()

    dis.dis(add)