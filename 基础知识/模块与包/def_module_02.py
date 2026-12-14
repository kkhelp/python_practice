"""
@Author: 匿名用户
@Date: 2026/12/11 21:19
@Desc: def_module_02
"""
def add_num(a,b):
    return f"add_num({a},{b})"

def print_num(a,b):
    print(f"print_num {a=} {b=}")

# 有定 但下划线 开头是模块 私有的
def _str(*args):
    if len(args) == 0: return ""
    return str(args)

# 判断此模块是否作为主模块
# 如果是主模块，__name__ == "__main__"
if __name__ == "__main__":
    print(_str(1, 2))

# 此模块作为非主模块时， __name__ == 模块名
# 此模块被导入时，if通过，代码会执行
if __name__ == "def_module_02":
    print("def_module_02")

# 如果不进行模块判断，在导入此模块时会执行模块内的可执行代码
# print(_str(1, 2))