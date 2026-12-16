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
             Process(target=函数对象,args=(,),kwargs={},name='线程指定名字',daemon=True)
             daemon:守护进程 守护主进程(主进程结束 守护进程会自动结束)
    注意:
       1.创建子进程时  需要使用  if __name__ == '__main__':
         第一次 从上到下依次执行 导入资源 定义函数  创建进程对象  p1.start()
         引入一个新的python 解释器  从上到下依次执行 导入资源 定义函数  创建进程对象  p1.start()
       2.获取进程的id os.getpid() os.getppid()
       3.没有指定进程名字 会系统分配名字
"""
from multiprocessing import Process, current_process
import time, os


def f1(x):
    while True:
        print(f'进程名字:{current_process().name},进程的id:{os.getpid()} 参数:{x}')
        time.sleep(1)


def f2(c, d):
    while True:
        print(f'进程名字:{current_process().name},进程的id:{os.getpid()} 参数:{c, d}')
        time.sleep(2)



if __name__ == '__main__':
    print(f"主进程开始:{os.getpid()} 名字是:{current_process().name}")

    p1 = Process(target=f1, args=(1,),name="长毛兔进程",daemon=True)
    p2 = Process(target=f2, args=(3,6),name="巴西龟进程")

    p1.start()
    p2.start()

    for i in range(20):

        print(f"主进程正在执行 跑了第{i+1}次")
        time.sleep(0.5)

    print(f"主进程结束:{os.getpid()} 名字是:{current_process().name}")