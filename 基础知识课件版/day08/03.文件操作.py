"""
文件: 磁盘中的数据集合
文件的后缀:
        windows中 是通过后缀区分文件的类型
文件的分类:
     文本文件: .txt
             gbk  一个汉字两个字节
             utf-8 一个汉字三个字节
     二进制文件: 音频 视频  图片

文件的路径:
     绝对路径:
          windows:从盘符开始到文件或文件夹的地址
                  D:\\classs_sources\\261130\\01-python基础\\day08\\视频 \\晨测.mp4
          linux: /
     相对路径: 相对当前的文件或目录进行查找
          ./(可以省略的): 文件所在的路径
          ../: 上一层
     原始字符串:  print("Hello\nWorld")
                 print(r"Hello\nWorld")      Hello\nWorld


文件读写(IO操作):
    open(file,mode,encoding)
        file:文件地址
        moed:模式
                r: 读
                w:写
                a:追加写
                t:文件 (默认)
                b:二进制模式
        encoding:文本模式需要指定编码

    写出文本:
       write()
    读入:
         read() 表示读取文件所有内容
         readline([size]) 可以从纯文本文件读取一行
                          可以从纯文本文件读取一行中的size个字符。如果一行不够size个字符，只读一行
                          没有数据 会返回 空字符串
         readlines([size])读取所有行并返回列表
                          可以从纯文本文件读取size个字符所在的所有行
"""


def write_one():
    """
    1.打开文件
    2.写出数据
    3.关闭文件
    :return:
    """
    # f = open("D:\\a\\a.txt","w",encoding="utf-8")
    # f = open("D:/a/b.txt","w",encoding="utf-8")
    # f = open(r"D:\a\c.txt","w",encoding="utf-8")
    f = open(r"c.txt", "w", encoding="utf-8")  # 相对路径
    # 写出数据
    f.write("ABCD")
    # 关闭资源
    f.close()
    print("写出完毕")


# write_one()


def write_two():
    f = open(r"d:\a\c.txt", "w", encoding="utf-8")

    f.write("花落知多少")

    f.close()
    print("写出完毕 ")


# write_two()

def write_three():
    f = open(r"d:\a\c.txt", "a", encoding="utf-8")

    f.write("独钓寒江雪\n")
    f.write("古周岁礼物\n")

    f.close()

    print("写出完毕.....")


# write_three()


def read_one():
    '''
    1.打开文件
    2.开始进行读取
    3.展示数据
    4.关闭资源
    '''
    # 1.打开文件
    f = open(r"d:/a/d.txt", 'r', encoding="utf-8")
    # 2.开始进行读取
    # result = f.read()
    # 读取3个数据
    result = f.read(3)
    print("result ", result)
    # 4.关闭资源
    f.close()


# read_one()


def read_two():
    f = open(r'd:\a\d.txt', 'r', encoding="utf-8")

    r1 = f.readline()
    print("r1 ", r1, end="")
    r2 = f.readline()
    print("r2 ", r2, end="")
    r3 = f.readline()
    print("r3 ", r3, end="")

    r4 = f.readline()
    print("r4 ", r4, end="")

    r5 = f.readline()
    print("r5 ", "--->" + r5 + "<-----", type(r5))

    f.close()

# read_two()
def read_three():
    f = open(r'd:\a\d.txt', 'r', encoding="utf-8")

    while line := f.readline():
        print(line,end="")

    f.close()

# read_three()


def read_four():
    f = open(r'd:\a\e.txt', 'r', encoding="utf-8")
    #读取所有行数据添加到列表内
    # lines = f.readlines()
    # (size) 会返回size个内容所在的整行
    lines = f.readlines(6)
    print(lines)

    f.close()


read_four()

