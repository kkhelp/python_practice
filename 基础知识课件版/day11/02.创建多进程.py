"""
相关的概念:
    并行: 并肩执行 同时执行多个任务
    并发: 同一时间只能执行一个任务 会进行多个任务的切换
    同步: 多个任务排队执行
    异步: 多个任务 同时执行
    程序: 代码+素材
    软件: 一个或多个程序组成软件
    进程: 运行一个程序或软件  操作系统就会开启进程
         进程是最小的资源分配单位  内存

创建多进程:
    1.方式一:Process类实现
             Process(target=函数对象,args=(,),kwargs={},name='线程指定名字')


    注意:
       1.创建子进程时  需要使用  if __name__ == '__main__':
         第一次 从上到下依次执行 导入资源 定义函数  创建进程对象  p1.start()
         引入一个新的python 解释器  从上到下依次执行 导入资源 定义函数  创建进程对象  p1.start()
       2.获取进程的id os.getpid() os.getppid()
       3.没有指定进程名字 会系统分配名字


"""

'''
# 基本创建操作
import time,os
from  multiprocessing import Process,current_process



def func1():
    print("__name__3", __name__)
    for i in range(10):
        print(f"兔子跑了[{i+1}]第次 进程id:{current_process().pid,os.getpid()} 父id:{os.getppid()}")
        time.sleep(10)

def func2():

    for i in range(10):
        print(f"乌龟跑了[{i+1}]第次 进程id:{current_process().pid,os.getpid()} 父id:{os.getppid()}")
        time.sleep(10)



# print("__name__2", __name__)
if __name__ == '__main__':

    print("主进程开始执行:进程id:", os.getpid())

    # print("__name__1",__name__)
    p1=Process(target=func1)
    p2=Process(target=func2)

    p1.start()
    p2.start()
    time.sleep(30)
    print("主进程结束执行:进程id:", os.getpid())
'''

# Process中的参数 name args kwargs

from multiprocessing import Process,current_process
import time,os

def f1(x):
    for i in range(10):
        print(f"进程的名字:{current_process().name} 参数:{x} 进程的id:{os.getpid()} 跑了第{i+1}次")
        time.sleep(1)


def f2(a,b):
    for i in range(10):
        print(f"进程的名字:{current_process().name} 参数:{a,b} 进程的id:{os.getpid()} 跑了第{i+1}次")
        time.sleep(1)



if __name__ == '__main__':
    print("主进程开始执行",os.getpid())
    p1=Process(target=f1,args=(3,),name="兔子")
    p2=Process(target=f2,kwargs={"a":33,"b":66},name="乌龟")

    p1.start()
    p2.start()

    print("主进程结束执行", os.getpid())

