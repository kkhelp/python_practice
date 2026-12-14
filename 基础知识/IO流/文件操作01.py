"""
@Author: 匿名用户
@Date: 2026/12/10 17:01
@Desc: 文件操作01

文件路径：
    相对路径：从当前文件所在目录出发
    绝对路径：从根目录出发
文件的分类：

文件的打开：
    open(file, mode='r', buffering=-1, encoding=None, errors=None, newline=None, closefd=True, opener=None)
"""
import os
import shutil
from fileinput import close
from pathlib import Path


# from multiprocessing import context

# open("D:\\PythonProject\\python_basic\\基础知识\\day03\\matchcase分支.py", "r", encoding="utf-8")
# with open("test.txt", "w+", encoding="utf-8") as f:
#     f.write("你好")
#     content =f.read()
#     # content =f.readline()
#     # content =f.readlines()
#     print(content)
    # print(f"{content=}\n{f.name=}\n{f.tell=}\n{f.mode}\n{f.fileno()}\n{f.isatty()}")

# 删除文件
# os.remove("test.txt")
# 重命名文件
# os.rename("test.txt", "testRename.txt")

def openFile1():
    f = open("testRename.txt", "r", encoding="utf-8")
    t = f.read(2)
    print(t)
    f.close()

def openFile2():
    f = open("testRename.txt", "a", encoding="utf-8")
    f.write("\nhello world")
    f.close()

def openFile3():
    f = open("testRename.txt", "r+", encoding="utf-8")

    f.writelines("""你的我的朋友在何方
    都是各个根深蒂固
    萨芬归属感和
    """)
    f.close()

def reaflineDef():
    f = open("testRename.txt", "r", encoding="utf-8")

    while strtxt := f.readline():
        print(f"--->{strtxt}", end="")
    f.close()

    # print(f.readline())
    # print(f.readline())
    # print(f.readline())
    # print(f.readline())
    # print(f.readline())
    # print(f.readline())

# openFile3()
# openFile1()
# reaflineDef()

def copy_file1(): # 文件复制
    fr = open("testRename.txt", "rb")
    fw = open("testRenameCopy.txt", "wb")
    # d1 = fr.read()
    # fw.write(fr.read()) # 整个读取写入
    # 分段读取写入
    while bysem := fr.read(1024):
        fw.write(bysem)
        print(bysem)
    fw.close()
    fr.close()
# copy_file1()
# 删除文件，不存在则抛异常 FileNotFoundError: [WinError 2] 系统找不到指定的文件。: 'testRenameCopy.txt'
# os.remove("testRenameCopy.txt")

# print(shutil.disk_usage(r"C:"))
# print(os.chdir())

# p = Path("testRename.txt")

"""
获取文件夹大小（文件夹下所有文件的总和）
路径拼接：os.path.join(path, name)

"""
def get_dir_size():
    sum_size = 0
    for path, dirs, files in os.walk(r"D:\Ahsnagkewenjian_sgg\一、Python课程"):
        for f in files:
            new_path = os.path.join(path, f)
            sum_size += os.path.getsize(new_path)
    print(f"{sum_size / 1024 / 1024 =:.2f} MB")
# fl = os.walk(r"D:\Ahsnagkewenjian_sgg\一、Python课程")
# get_dir_size()

print()

