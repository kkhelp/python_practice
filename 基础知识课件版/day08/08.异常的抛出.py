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
        自动抛出: 当发生异常后 产生异常对象 如果没有处理则沿着调用关系 逐级向上抛出 直到抛给python解释器
                 打印异常的详细信息 异常的抛出轨迹 异常的类型 异常的原因
                 终止程序
        手动抛出:业务数据不满足实际需求
                raise: 抛出一个异常对象
                assert 条件  如果为False会触发

"""


def func1():
    print("AAAAAA")
    func2()


def func2():
    print("BBBBB")
    # try:
    #     func3()
    # except Exception:
    #     print("发生了异常")
    func3()

def func3():

    num=10/0
    print("CCCCC")

# func1()
print("-------------手动抛出 raise--------------")

def show(arr):
    #要求明星的数量>6
    if len(arr)<=6:
        raise IndexError("明星太少了 陈志辉不开心......")


    if len(arr)>=10:
        raise TypeError("明星太多了  辉哥 无福消受.....")


    for i in arr:
        print(i)


# show(["迪丽热巴","杨幂","范冰冰","刘诗诗","高圆圆"])

print("-------------手动抛出 assert--------------")



def sum(a,b):

    assert isinstance(a,int),"必须是整数"
    assert isinstance(b,int)


    return a+b



print(sum(6.1,7))


print("GameOver")

