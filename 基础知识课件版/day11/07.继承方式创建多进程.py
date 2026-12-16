"""
@Author:志哥
@Date:2026/12/15 13:57
@Desc:
"""

from multiprocessing import Process,current_process

import time,os

class MyProcess(Process):

    def run(self):
        for i in range(20):
            time.sleep(1)
            print(f"进程的名字:{current_process().name},进程的id{os.getpid()}",i+1,f"进程的名字:{self.name} 进程的iD {self.pid}")



if __name__ == '__main__':

    #创建自定义进程类对象
    myProcess = MyProcess()
    #对象.start()启动进程
    myProcess.name="安琪拉进程"



    myProcess.start()