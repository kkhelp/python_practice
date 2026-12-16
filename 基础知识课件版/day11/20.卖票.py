"""
4个窗口 卖 100张票

一个窗口可以理解是一个线程

窗口一卖了 1 张票 还有 99张票
窗口二卖了 1 张票 还有 98张票
窗口三卖了 1 张票 还有 97张票
窗口四卖了 1 张票 还有 96张票
.........

窗口四卖了 1 张票 还有 0张票

不能出现重票和负票
"""
import time
from threading import Thread, current_thread,Lock


def sell_tickets():
    global ticket
    while True:
        with lock:
            if ticket <= 0:
                break
            ticket -= 1  # ticket=ticket-1  三个操作 查看 -1 赋值
            time.sleep(0.5)
            print(f"{current_thread().name}卖了一张票,还有{ticket}张票")


if __name__ == '__main__':
    ticket = 10000
    lock=Lock()

    t1 = Thread(target=sell_tickets, name="窗口一")
    t2 = Thread(target=sell_tickets, name="窗口二")
    t3 = Thread(target=sell_tickets, name="窗口三")
    t4 = Thread(target=sell_tickets, name="窗口四")

    t1.start()
    t2.start()
    t3.start()
    t4.start()
