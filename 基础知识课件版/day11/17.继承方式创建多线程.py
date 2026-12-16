"""
一个进程内至少有一个线程
创建多线程程序:
    方式一: Thread类
           Thread(target=函数名,name=线程名,args=函数的参数值,kwargs=函数的参数值,daemon=True)
    方式二:继承Thread

    注意:
       1.守护线程 守护其他线程 当程序内只剩下守护线程时 它会自动结束
"""
from threading import Thread,current_thread


class MyThread(Thread):

    def run(self):
        for i in range(10):
            print(f"线程的名字:{current_thread().name} 线程的id:{current_thread().native_id} ,{self.name} {self.native_id}")


if __name__ == '__main__':
    t = MyThread()
    t.name="乌龟线程"
    t.start()