"""
@Author: 17932
@Date: 2026/12/2 11:00
@Desc: 
"""
from unittest import case

# tp = input("请输入ABCD")
# match tp:
#     case 'A':
#         print("is A")
#     case "B":
#         print("is B")
#     case "C":
#         print("is C")
#     case "D":
#         print("is D")
#     case _:
#         print("no")

ages = ["gcc", "changetype.py", "strhangfa.py", "saf"]
match ages:
    case ["gcc"]:
        print("仅有gcc")
    case ["gcc", file1, *args]: #
        print(f"完全匹配:{file1=}，{args=}")
    case ["clean"]:
        print("clean")
    case _:
        print("未匹配到")