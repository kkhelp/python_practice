"""
一个进程内至少有一个线程
创建多线程程序:
    方式一: Thread类
           Thread(target=函数名,name=线程名,args=函数的参数值,kwargs=函数的参数值,daemon=True)
"""
import time
from threading import Thread,current_thread
import os


def f1(a):
    for i  in range(10):
        print(f"进程的id:{os.getpid()} 线程的名字:{current_thread().name} 线程的id:{current_thread().native_id} 参数:{a}")
        time.sleep(1)
def f2(b,c):
    for i  in range(10):
        print(f"进程的id:{os.getpid()} 线程的名字:{current_thread().name} 线程的id:{current_thread().native_id} 参数:{b,c}")
        time.sleep(1)





if __name__ == '__main__':

    print(f"主进程id:{os.getpid()},线程的名字:{current_thread().name},线程的id:{current_thread().native_id}")

    t1=Thread(target=f1,name="乌龟线程",args=(1,))
    t2=Thread(target=f2,name="兔子线程",kwargs={"b":3,"c":4})

    t1.start()
    t2.start()





