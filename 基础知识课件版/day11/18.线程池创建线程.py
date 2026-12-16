"""
一个进程内至少有一个线程
创建多线程程序:
    方式一: Thread类
           Thread(target=函数名,name=线程名,args=函数的参数值,kwargs=函数的参数值,daemon=True)
    方式二:继承Thread

    方式三:线程池创建线程

    注意:
       1.守护线程 守护其他线程 当程序内只剩下守护线程时 它会自动结束
"""

from concurrent.futures import ThreadPoolExecutor

from threading import current_thread
import time
def func1(x):
    print(f"线程的id{current_thread().native_id} 参数:{x}")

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
    #创建了线程池对象 内部有3个线程
    t = ThreadPoolExecutor(3)
    ''' 
    # todo 使用map进程批量处理 会返回一个生成器对象
    list1=[1,2,3,4,5,6]
    
    r = t.map(func1,list1)
    for e in r:
        print(e)
    '''
    #单独处理
    list1 = [1, 2, 3, 4, 5, 6]
    # result_list=[]
    # for e in list1:
    #     # 返回一个Future对象
    #     r = t.submit(func1,e)
    #     # print(r.result())
    #     result_list.append(r)

    result_list = [t.submit(func1,i) for i  in list1]

    for result in result_list:
        # Future对象.result() 获取任务的返回值
        print(result.result())


    print("主线程结束了")



