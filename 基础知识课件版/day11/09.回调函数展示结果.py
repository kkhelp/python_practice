"""
@Author:志哥
@Date:2026/12/15 14:29
@Desc:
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

def funx2(a):
    print(a,"<-------")

if __name__ == '__main__':
    print("主进程开始")
    l1=[1,2,3,4,5,6]
    pool = Pool(4)

    for e in l1:
        #todo 一个任务结束 自动调用 funx2 展示结果
        pool.apply_async(func1, args=(e,),callback=funx2)
        #匿名函数简化有名的函数
        # pool.apply_async(func1, args=(e,),callback=lambda x:print(x,"<======"))

    pool.close() # 让进程池不再接收新的任务
    pool.join()

    print("主进程结束")
