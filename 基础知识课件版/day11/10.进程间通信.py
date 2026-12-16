"""
栈:吃了吐
队列:吃了拉

栈: 调用一个函数 栈中开辟一块空间
    先进后出  压子弹  刷盘子
队列: 先进先出  超市排到结账





每一个进程有独立的内存空间 默认不进行数据共享

"""
import time
from multiprocessing import Process,current_process,Queue

list1=[1,2,3,4]



def f1():

    list1.append(66)
    time.sleep(1)
    print(f"进程的名字:{current_process().name} ,{list1=}")



def f2():
    list1.append(99)
    print(f"进程的名字:{current_process().name} ,{list1=}")
    time.sleep(1)


if __name__ == '__main__':

    ''' 
    print("主进程开始:",list1)

    p1=Process(target=f1,name="兔子进程")
    p2=Process(target=f2,name="乌龟进程")

    p1.start()
    p2.start()

    p1.join()
    p2.join()



    print("主进程结束:",list1)
    '''
    # 创建了队列对象
    q=Queue(3)
    #放数据
    q.put(1)
    q.put(2)
    q.put(3)
    #获取数据 消费
    print(q.get())
    print(q.get())
    print(q.get())

