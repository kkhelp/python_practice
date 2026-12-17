"""
@Author: 匿名用户
@Date: 2026/12/14 20:04
@Desc: customer

# cid 是主键
customer = { "cid": 1, "name": None, "age": 18, "phone": None, "email": None }
customer_dict = {
    1: { "cid": 1, "name": "张三", "age": 18, "phone": None, "email": None },
    2: { "cid": 2, "name": "李四", "age": 18, "phone": None, "email": None },
}
"""
import re
# 客户类
class Customer:
    def __init__(self, cid, name, age: int = None, phone = None, email = None):
        self.cid = cid
        self.name = name
        self.age = age
        self.phone = phone
        self.email = email

    @staticmethod
    def validate(key, value): # 参数校验
        match key:
            case "cid" | "age":
                return re.fullmatch(r"[0-9]+", value) is not None
            case "name":
                return re.fullmatch(r"[A-Za-z\u4e00-\u9fa5]+", value) is not None
            case "phone":
                return re.fullmatch(r"1[3-9]\d{9}", value) is not None
            case "email":
                return re.fullmatch(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}", value) is not None
            case "_":
                raise ValueError(f"key: {key} is not valid")
        return None

    def __str__(self):
        return f"Id: {self.cid:<5}, Name: {self.name:<5}, Age: {self.age:<5}, Phone: {self.phone:<15}, Email: {self.email:<10}"

# 客户管理类
class CustomerManagement:
    def __init__(self):
        self.customer_dict = {}
        self._set_customer_dict()

    def append(self, customer: Customer = None):
        if not customer: raise ValueError("customer is None")
        cid = customer.cid
        if not self.has_customer(cid):
            self.customer_dict[cid] = customer

    def delete(self, cid: str):
        if self.has_customer(cid):
            del self.customer_dict[cid]
            return f"客户{cid}删除完毕"
        else:
            return "客户id不存在\n终止删除客户"

    def update(self, cid, **kwargs):
        if not self.has_customer(cid):
            return "客户id不存在\n终止更新客户"
        customer = self.customer_dict[cid]
        for key, value in kwargs.items():
            if value and key in ("age", "phone", "email"):
                customer[key] = value
        return f"客户{cid}修改完毕"

    def query(self, val: str):
        if Customer.validate("cid", val):
            return self.query_by_id(val)
        else:
            return self.query_by_name(val)

    def query_by_id(self, cid): # 根据客户id查询客户
        if self.has_customer(cid):
            return str(Customer(**self.customer_dict[cid]))
        else:
            return "暂无客户信息"

    def query_by_name(self, name): # 根据客户姓名查询客户
        query_list = filter(lambda x: x["name"] == name, self.customer_dict.values())
        if query_list:
            return "\n".join(list(map(lambda x: str(Customer(**x)), query_list)))
        else:
            return "暂无客户信息"

    def has_customer(self, cid):
        return cid in self.customer_dict

    def __str__(self):
        return "\n".join(map(str, self.customer_dict.values()))

    def _set_customer_dict(self):
        Customer("1", "张三", 18, "phone", "email")
        self.customer_dict = {
            "1": Customer("1", "张三", 18),
            "2": Customer("2", "李四", 21),
            "3": Customer("3", "王五", 19),
            "4": Customer("4", "赵六", 18),
            "5": Customer("5", "张三", 22),
        }

if __name__ == "__main__":
    # input("请输入：")
    # customer_management = CustomerManagement()
    # print(customer_management)
    # print(customer_management.query_by_id("1"))
    # print(customer_management.query_by_name("张三"))
    dict = { "cid": "1", "name": "张三", "age": 18, "phone": None, "email": None }

