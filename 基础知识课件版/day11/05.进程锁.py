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
方法:
    join(): 阻塞主进程 ****
    is_alive():判断进程是否存活
    kill() 杀死进程


    注意:
       1.创建子进程时  需要使用  if __name__ == '__main__':
         第一次 从上到下依次执行 导入资源 定义函数  创建进程对象  p1.start()
         引入一个新的python 解释器  从上到下依次执行 导入资源 定义函数  创建进程对象  p1.start()
       2.获取进程的id os.getpid() os.getppid()
       3.没有指定进程名字 会系统分配名字
       4.锁操作:Lock 实现了上下文管理器协议 所以 可以使用 with 进行锁的获取和释放
              lock.acquire() # 获取锁
              lock.release() # 释放锁


"""
import time
from multiprocessing import Process,Lock


def f1(lock):
    for i in range(10):
        lock.acquire() # 获取锁
        print("乌")
        time.sleep(1)
        print("龟")
        print("跑")
        lock.release() # 释放锁


def f2(lock):
    for i in range(10):
        with lock:
            print("兔")
            time.sleep(1)
            print("子")
            print("跑")



if __name__ == '__main__':
    # 创建了进程锁对象
    lock = Lock()

    p1=Process(target=f1,args=(lock,))
    p2=Process(target=f2,kwargs={'lock':lock})

    p1.start()
    p2.start()