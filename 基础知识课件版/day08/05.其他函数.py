"""
@Author:志哥
@Date:2026/12/11 14:48
@Desc:
"""
# **file.seek(offset[,from])**移动偏移量并返回新的绝对位置。  offset：移动的字节数，如果是负数表示从倒数第几位开始。
# from：从哪个位置开始移动；0为开头，1为当前位置，2为末尾。from不为0时需使用'b'二进制模式打开文件。

#
# f1 = open(r"./content/a.txt","r",encoding="utf-8")
# #移动一个字节
# # f1.seek(1)
#
# print(f1.read())
#
# f1.close()

'''
| **os.rename(old,new)** | 重命名文件               |
| ---------------------- | ------------------------ |
| **os.remove(file)**    | 删除文件                 |
| **os.mkdir(dir)**      | 创建目录，不支持递归创建 |
| **os.makedirs(dir)**   | 递归创建目录             |
| **os.getcwd()**        | 获取当前路径             |
| **os.chdir(dir)**      | 进入指定目录             |
| **os.listdir(dir)**    | 获取目录下文件和目录列表 |
| **os.rmdir(dir)**      | 删除空目录               |
| **os.removedirs(dir)** | 递归删除空目录           |

'''
import os

# os.rename(r"./content",'abc')
# os.rename(r"./abc/a.txt",r'./abc/d.txt')

# 删除文件
# os.remove(r'./abc/d.txt')
# 创建单层目录
# os.mkdir("./content")

# 创建多层目录
# os.makedirs(r"./a/b/c")
# 获取正在操作的路径
# print(os.getcwd())
# 进入目录
# os.chdir(r"./a")

# print(os.getcwd())
'''  
| **os.listdir(dir)**    | 获取目录下文件和目录列表 |
| **os.rmdir(dir)**      | 删除空目录               |
| **os.removedirs(dir)** | 递归删除空目录           |
'''
# 列出文件夹中的所有的内容
# for e in os.listdir(r"D:\classs_sources\261012"):
#     print(e)


# os.rmdir(r"./content")
# os.rmdir(r"./abc")

# os.rmdir(r"./a/b/c")
# os.removedirs(r"./a/b/c")

# | **os.path.abspath(path)**  | 将相对路径转换为绝对路径         |

# print(os.path.abspath(r"./abc/a.txt")) # D:\classs_sources\261130\pythonproject\day08\abc\a.txt

# | -------------------------- | -------------------------------- |
# | **os.path.basename(path)** | 获取路径中的文件名部分           |

# print(os.path.basename(r"D:\classs_sources\261130\pythonproject\day08\abc\a.txt"))
# | **os.path.dirname(path)**  | 获取路径中的目录部分             |
# print(os.path.dirname(r"D:\classs_sources\261130\pythonproject\day08\abc\a.txt"))
# | **os.path.join(\*paths)**  | 拼接多个路径，自动处理路径分隔符 |

print(os.path.join(r"D:/", "a", 'b', 'c', 'e.txt'))
# | **os.path.split(path)**    | 将路径分割为目录和文件名的元组   |

print(os.path.split(r"./abc/a.txt"))

# | **os.path.splitext(path)** | 将路径分割为文件名和扩展名的元组 |
print(os.path.splitext(r"./abc/a.txt"))
# | **os.path.exists(path)**   | 判断路径是否存在                 |
print(os.path.exists(r"./abc/a.txt"))
# | **os.path.isfile(path)**   | 判断路径是否为文件               |
print(os.path.isfile(r"./abc"))
# | **os.path.isdir(path)**    | 判断路径是否为目录               |
# | **os.path.getsize(path)**  | 获取文件的大小，以字节为单位     |

print(os.path.getsize(r"./abc/a.txt"))
print(os.path.getsize(r"./abc"))
print(os.path.getsize(r"D:\classs_sources"))

# | **os.path.getatime(path)** | 获取文件的最后访问时间           |
# | **os.path.getmtime(path)** | 获取文件的最后修改时间           |

r1 = os.path.getmtime(r"./abc/a.txt")
print(r1)  # 1796974329.7725444

from datetime import datetime

# 将时间戳转为 可读时间
d1 = datetime.fromtimestamp(r1)
print(d1)  # 2026-12-11 15:32:09.772544

print("------------------读取文件夹大小-------------")
total_size = 0
for r, d, files in os.walk(r"D:\software\神器"):
    for file in files:
        path = os.path.join(r, file)
        total_size += os.path.getsize(path)

print("总大小是:", total_size)

list1 = [os.path.getsize(os.path.join(r, f))
         for r, d, files in os.walk(r"D:\software\神器")
         for f in files
         ]

print(sum(list1))
