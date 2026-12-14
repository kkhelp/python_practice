"""

定义一个函数 接收两个路径

def copy_data(src,dest):
   src:复制文件路径
   dest:目标路径
   完成复制操作


"""


def copy_data(src,dest):
    """
    复制文件
    :param src: 源文件地址
    :param dest: 目标文件地址
    :return:
    """
    f1 = open(src,'rb')
    f2 = open(dest,'wb')
    #读入数据
    data = f1.read()
    #写出数据
    f2.write(data)

    f1.close()
    f2.close()
    print("复制完毕")


# copy_data(r"C:\imgs\future.jpg",r"D:\a.jpg")

import shutil

# 创建一个新文件
# shutil.copy(r"C:\imgs\兵马俑2.jpg",r"D:\b.jpg")

#复制文件的元数据 元数据:数据的数据
# shutil.copy2(r"C:\imgs\兵马俑2.jpg",r"D:\c.jpg")


import time

start = time.time()


f1=open(r"D:\software\pycharm-professional-2024.3.4.exe",'rb')
f2=open(r"D:/p2.exe",'wb')
#todo 以后主要使用 copy() copy2() 它俩的底层使用了copyfileobj()
shutil.copyfileobj(f1,f2,1024*1024*10)
end = time.time()

print(end-start)





# shutil.copytree(r"C:\imgs",r"D:\imgs")


# shutil.rmtree(r"D:\imgs")
#递归删除文件夹 慎用
shutil.rmtree(r"D:\a")