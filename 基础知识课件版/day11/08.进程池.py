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
    2.方式二: 继承    Process类

    3.方式三:  使用进程池    复用进程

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
from multiprocessing import Pool
import time, os


def func1(x):
    print(f"进程的id{os.getpid()} 参数:{x}")

    match x:
        case 1:
            time.sleep(2)
        case 2:
            time.sleep(1)
        case 3:
            time.sleep(3)
        case _:
            time.sleep(4)

    return f"参数:{x} 的返回值是:{x ** 2}"


if __name__ == "__main__":
    print("主进程开始执行")
    # 创建进程池 内部有3个进程
    p = Pool(3)
    ''' 
    # todo map 批量处理 获取结果前会阻塞主进程
    l1=[1,2,3,4,5]
    r = p.map(func1,l1)
    print(r)
    '''

    ''' 
    # todo apply 同步执行任务
    l1 = [1, 2, 3, 4, 5]

    for e in l1:
        r = p.apply(func1, (e,))
        print(r)
    '''

    # todo apply_async 异步执行

    ''' 
    # 普通操作
     l1 = [1, 2, 3, 4, 5]
    result_list=[]
    for e in l1:
        r=p.apply_async(func1, (e,))
        # print(r.get())
        result_list.append(r)
    '''

    ''' 
    # 列表推导式操作
    l1 = [1, 2, 3, 4, 5]
    result_list=[p.apply_async(func1,(i,)) for i in l1]

    for result in result_list:
        print(result.get(),type(result))
    '''

    # 回调函数实现 哪个任务先执行完 就展示哪个结果

    print("主进程结束")
