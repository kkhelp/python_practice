"""
主进程写数据  写10次数据
     f.flush() 将数据及时落盘

b进程读数据 守护进程
   输出 写了 1行
   输出 写了 2行
   输出 写了 3行
   ......
   readlines() [每一行放到列表内 ]


当a进程写完毕  b进程自动结束
"""
import time
from multiprocessing import Process


def f1():
    # 创建了一次文件对象
    with open(r"./data/a.txt", "r", encoding="utf-8") as f:
        while True:
            time.sleep(0.5)
            f.seek(0) # 将光标放到开头 读取所有行
            l = f.readlines()
            print(f"读到了{len(l)}行数据")


if __name__ == '__main__':
    # 先读
    p1 = Process(target=f1, daemon=True)
    p1.start()

    with open(r"./data/a.txt", 'w', encoding='utf-8') as f:
        for i in range(10):
            f.write(f"Hello{i + 1}\n")
            print("主进程写出了数据", i + 1)
            f.flush()
            time.sleep(1)
