"""
一个进程内至少有一个线程
创建多线程程序:
    方式一: Thread类
           Thread(target=函数名,name=线程名,args=函数的参数值,kwargs=函数的参数值,daemon=True)

    注意:
       1.守护线程 守护其他线程 当程序内只剩下守护线程时 它会自动结束




"""
import time

from threading import Thread,current_thread

def f1():

    while True:
        time.sleep(0.5)
        print("吃了吗 睡了吗 多喝热水.....")

def f2():

    for i in range(20):
        print("啊哈哈哈",i+1)
        time.sleep(1)

if __name__ == '__main__':
    t1 = Thread(target=f1,daemon=True)
    t1.start()

    t2 = Thread(target=f2)
    t2.start()

    for i in range(10):
        print("好的 知道了",i+1)
        time.sleep(1)


    print("主线程结束")

