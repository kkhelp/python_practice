"""
@Author: 匿名用户
@Date: 2026/12/14 19:43
@Desc: main
"""
from customer import Customer, CustomerManagement

def vaild_input(key, msg1, msg2):
    num = 1
    def loop_vaild():
        nonlocal num
        value = input(f"if num == 3 '最后一次机会，' else '' {msg1}")
        if not Customer.validate(key, value):
            if num == 3:
                return print("终止添加用户")
            print(msg2)
            num += 1
            loop_vaild()
        else: return value
    return loop_vaild()

def deep_valid(key, *args, num = 0):
    (msg1, msg2, msg3) = args
    msg1 = "最后一次机会，" + msg1 if num >= 3 else msg1
    value = input(msg1)
    if not Customer.validate(key, value):
        if num >= 3:
            print(msg3)
            return None
        print(msg2)
        deep_valid(key, *args, num + 1)
    return value

def other_valid():
    age = input("请输入客户年龄：")
    if not Customer.validate("age", age):
        print("好吧，暂时不添加年龄也可以")
        age = None
    age = int(age) if age else None
    phone = input("请输入客户手机：")
    if not Customer.validate("phone", phone):
        print("好吧，暂时可以不添加手机号码")
        phone = None
    email = input("请输入客户邮箱：")
    if not Customer.validate("email", email):
        print("好吧，暂时可以不添加邮箱")
        email = None
    return age, phone, email

main_str = """
-------------客户管理系统---------------
             1. 添加客户
             2. 删除客户
             3. 修改客户
             4. 查询客户
             5. 显示客户
             6. 退出
"""
def run():
    customer_management = CustomerManagement()
    flag = True
    while flag:
        print(main_str)
        choice = input("请选择操作：")
        match choice:
            case "1":

                cid = deep_valid("cid", "请输入客户id：", "客户id必须是纯数字", "终止添加用户")
                if not cid: continue
                if customer_management.has_customer(cid):
                    print("客户id已存在，终止添加用户")
                    continue

                name = deep_valid("name", "请输入客户姓名：", "客户姓名必须是字符", "终止添加用户")
                if not name: continue

                age, phone, email = other_valid()

                customer_management.append(Customer(cid, name, age, phone, email))

            case "2": # 删除客户
                cid = input("请输入客户id：")
                print(customer_management.delete(cid))

            case "3": # 修改客户
                cid = input("请输入客户id：")
                age, phone, email = other_valid()
                print(customer_management.update(cid, age = age, phone = phone, email = email))

            case "4": # 查询客户
                data = input("请输入查询内容（id或姓名）：")
                print(customer_management.query(data))
                
            case "5": # 显示客户
                print(customer_management)

            case "6": # 退出
                flag = False
                print("退出成功")
            case "_":
                print("请输入正确的选项")

run()
