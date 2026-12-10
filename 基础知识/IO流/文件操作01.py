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

# from multiprocessing import context

# open("D:\\PythonProject\\python_basic\\基础知识\\day03\\matchcase分支.py", "r", encoding="utf-8")
with open("test.txt", "w+", encoding="utf-8") as f:
    f.write("你好")
    content =f.read()
    # content =f.readline()
    # content =f.readlines()
    print(content)
    # print(f"{content=}\n{f.name=}\n{f.tell=}\n{f.mode}\n{f.fileno()}\n{f.isatty()}")

# 删除文件
# os.remove("test.txt")
# 重命名文件
os.rename("test.txt", "testRename.txt")


