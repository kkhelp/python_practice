"""
@Author:志哥
@Date:2026/12/2 14:32
@Desc:
输入: 自定义输入的数据
  input("提示语句") 结果是str 类型
输出:
    简单输出: print(*args,sep,end)
               *args:可以接收多个数据
               sep:分割符 默认是 空格 ' '
               end:结尾符 默认 \n
    格式化输出: 让字符串和变量能够完美拼接
            形式一:  使用 %占位实现
            形式二:  "".format()
            形式三:  f''
"""

name = "张三"
age = 20
height = 1.789
print("姓名:", name, "年龄:", age, "身高:", height)

# print("姓名:"+name+"年龄:"+age+"身高:"+height)

print("--------------------%占位--------------------------")
'''
格式符号 说明                          |
---------------------------------
%d       | 十进制整数                        |
%f       | 浮点数，%.nf可指定显示小数点后n位 对多余小数进行四舍五入 |
%s       | 字符串                            |
%o       | 八进制整数    了解                |
%x       | 十六进制整数 了解                 |
%e       | 科学计数法 了解                   |
'''

print("姓名:%s,年龄:%d,身高:%f" % (name, age, height))
print("姓名:%s,年龄:%d,身高:%.2f" % (name, age, height))
# 将10进制值转为8进制整数
print("%o" % 11)
print("%x" % 11)
print("%e" % 123456) # 1.234560e+05


print("--------------------字符串.format()--------------------------")
name = "李四"
age = 30
height = 1.6789


print("姓名:{},年龄:{},身高:{}".format(name, age, height))
#                                              0    1     2
print("姓名:{1},年龄:{2},身高:{0}".format(name, age, height))
print("姓名:{str_value},年龄:{int_value},身高:{float_value}".format(str_value=name,int_value=age,float_value=height))
print("姓名:{int_value},年龄:{float_value},身高:{str_value}".format(str_value=name,int_value=age,float_value=height))

# 保留指定位数的小数
print("姓名:{},年龄:{},身高:{:.2f}".format(name, age, height))
print("姓名:{},年龄:{:^10},身高:{:.2f}".format(name, age, height))
print("姓名:{:x<10},年龄:{:^10},身高:{:x>10.2f}".format(name, age, height))



print("--------------------f''--------------------------")

name = "王安石"
age = 25
height = 1.6789

print(f"姓名:{name},年龄:{age},身高:{height}")

# 既展示变量名也会展示变量值
print(f"{name=} {age=} {height=}")


print(f"姓名:{name},年龄:{age},身高:{height:.2f}")

print(f"{name=} {age=} {height=:.2f}")

print(f"姓名:{name},年龄:{age:^10},身高:{height:.2f}")


# 外层的{} 对内层{} 的转义
print(f"{{name}}")








