"""
@Author: 匿名用户
@Date: 2026/12/11 17:15
@Desc: 练习01

声明银行账户类 Account
（1）包含 账号、余额属性

（2）包含取款方法，当取款金额为负数时，抛出 BanlanceNotEnoughError ，异常信息为“取款金额有误，不能为负数”，
    当取款金额超过余额时，抛出 UnsupportedError ，异常信息为“取款金额不足，不支持当前取款操作”
    满足要求则正常取钱

（3）包含存款方法，当取款金额为负数时，抛出UnsupportedError，异常信息为“存款金额有误，不能为负数” 充足
   存款金额正常 则正常存储

2、编写测试类，创建账号对象，并调用取款和存款方法，并传入非法参数，测试发生对应的异常。
"""
class BanlanceNotEnoughError(Exception):
    pass
class UnsupportedError(Exception):
    pass

class Account:
    def __init__(self, account: str = "001"):
        self.account = account
        self.banlance = 100
    def withdraw(self, amount): # 取款
        if amount > self.banlance:
            raise UnsupportedError("取款金额不足，不支持当前取款操作")
        if amount < 0:
            raise BanlanceNotEnoughError("取款金额有误，不能为负数")
        self.banlance -= amount

    def deposit(self, amount): # 存款
        if amount < 0:
            raise UnsupportedError("存款金额有误，不能为负数")
        self.banlance += amount

a1 = Account("001")
a1.withdraw(100)
# a1.withdraw(-100)
# a1.withdraw(1000)
a1.deposit(1000)
# a1.deposit(-10)

