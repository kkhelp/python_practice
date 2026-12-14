"""
自定义异常:  异常类型更符合的业务需求

    how: class 异常类型(系统异常类型):
              pass


"""


class AgeError(IndexError):
    pass


age=190

if 0<=age<=150:
    print(age)
else:
    raise AgeError("年龄有误")



print("GameOver")