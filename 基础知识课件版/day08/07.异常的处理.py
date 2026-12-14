"""
语法错误 不能处理
异常:
    ZeroDivisionError: division by zero 除数不能为0
    TypeError: unsupported operand type(s) for +: 'int' and 'str'
    ValueError:invalid literal for int() with base 10: '3.14'
    KeyboardInterrupt:
    IndexError: list index out of range

异常处理:
    1.处理
        try:
            可能发生异常的代码
        except 异常类型1:
            异常处理的代码
        except 异常类型2 [as  e]:
            异常处理的代码
        except(异常类型3, 异常类型4, 异常类型5):
            异常处理的代码
        except:
            异常处理的代码
        [else:
            没有发生异常执行]
        [finally:
            无论如何都要执行的代码]
       注意:
          1.发生异常后 异常下面代码不执行
          2. 使用traceback.print_exc() 展示异常的详细信息  异常的位置 异常的类型 异常的原因
          3.except:没有写类型 可以作为兜底操作
          4. Exception 是所有业务异常的父亲

    2.抛出
"""
import traceback

''' 
# 发生异常后 异常下面代码不执行
print("自古表白多白表")
num = 10/0


print("AAAA")
print("从来情书难书情")
print("GameOver")
'''


# print("---------try-- except-------------------")
#
# try:
#     print("自古表白多白表")
#     num = 10/0
#
#     print("AAAA")
#     print("从来情书难书情")
# except ZeroDivisionError as e:
#     print("发生了异常.....",e)
#     traceback.print_exc()
#
# print("GameOver")

''' 
print("---------try-- except-------------------")

try:
    print("自古表白多白表")
    list1=[1,2,3,4]
    print(list1[20])
    print("3"+3)
    num = 10/0
    print("AAAA")
    print("从来情书难书情")
except Exception as e:
    print("发生了异常....... Exception",e,type(e))

except ZeroDivisionError as e:
    print("发生了异常.....",e)

# except IndexError as e:
#     print("异常发生了",e)
except (IndexError,ValueError,TypeError)as e:
    print("异常发生了",e)
except:
    print("哈哈哈")
print("GameOver")
'''
''' 
print("---------else-------------------")

try:
    print("AAAA")
    l1=[1,2,3,4]
    print(l1[20])
    print("CCC")

except Exception as e:
    print("发生了异常")
else:
    print("哈哈哈")

print("GameOver")
'''
print("---------finally-------------------")

try:
    print("AAAA")
    n=10/0
    l1=[1,2,3,4]
    print(l1[20])
    print("CCC")

except IndexError as e:
    print("发生了异常")
else:
    print("哈哈哈")

finally:
    print("GameOver")



