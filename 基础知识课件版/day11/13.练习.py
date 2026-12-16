"""
1.
  进程池 读取 5个文件 获取每一个文件的大小 并返回
  xxx=len(read())
  返回 python1.txt 字符数量是 xxx
  map

2.
A进程随机发送一个数字 [1,100]
B进程随机发送一个字母 [A-Z]
两个进程互相接收对方发送的信息,将收到的数据写到磁盘内
"""
import time

'''1.
  进程池 读取 5个文件 获取每一个文件的大小 并返回
  xxx=len(read())
  返回 python1.txt 字符数量是 xxx
  map  
'''
from multiprocessing import Pool
import os

def read_len(path):
    with open(path,'r',encoding='utf-8') as f:
        print(f"开始读取 {path} 文件")
        time.sleep(1)
        count = len(f.read())
        return f"{os.path.basename(path)} 字符数量是:{count}"

if __name__=='__main__':
    ''' 
    #路径写死
    paths=[
        r'./data/a.txt',
        r'./data/python1.txt',
        r'./data/python2.txt',
        r'./data/python3.txt',
        r'./data/python4.txt',
        r'./data/python5.txt'
    ]
    '''
    ''' 
    # 路径 动态获取
    paths=[]
    for r,d,fs in os.walk(r'./data'):
        for f in fs:
            path = os.path.join(r,f)
            paths.append(path)
    '''
    # 列表推导式 动态获取路径
    paths=[os.path.join(r,f) for r,d,fs in os.walk(r"./data") for f in fs]


    pool = Pool(3)
    r=pool.map(read_len,paths)
    print("r=",r)
    # print(os.path.basename(r'./data/python5.txt'))
