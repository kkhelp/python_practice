"""
声明银行账户类 Account
（1）包含 账号、余额属性

（2）包含取款方法，当取款金额为负数时，抛出 BanlanceNotEnoughError ，异常信息为“取款金额有误，不能为负数”，
    当取款金额超过余额时，抛出 UnsupportedError ，异常信息为“取款金额不足，不支持当前取款操作”
    满足要求则正常取钱

（3）包含存款方法，当存款金额为负数时，抛出UnsupportedError，异常信息为“存款金额有误，不能为负数” 充足
   存款金额正常 则正常存储

2、编写测试类，创建账号对象，并调用取款和存款方法，并传入非法参数，测试发生对应的异常。
"""

class BanlanceNotEnoughError(Exception):
    pass

class UnsupportedError(Exception):
    pass


class Account:
    def __init__(self, id, balance):
        self.id = id
        self.balance = balance


    def withdraw(self, amount):
        if amount<0:
            raise BanlanceNotEnoughError("取款金额有误，不能为负数")

        if amount>self.balance:
            raise UnsupportedError("取款金额不足，不支持当前取款操作")

        self.balance-=amount

    def save_money(self, amount):
        if amount<0:
            raise UnsupportedError("存款金额有误，不能为负数")

        self.balance+=amount

    def __str__(self):
        return f"id: {self.id}, balance: {self.balance}"

a1=Account("001",50_0000)
print(a1)

a1.save_money(10_0000)
print(a1)
a1.withdraw(300_0000)
print(a1)


