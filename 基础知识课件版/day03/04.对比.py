"""
范围 使用 if
等值 使用 mathcase
"""
num = 3
if num == 1 or num == 2 or num == 3:
    print("A")
elif num == 2:
    print("BB")
elif num == 3:
    print("CCC")
print("---------------------------")
match num:
    case 1|2|3:
        print("壹")
    case 2:
        print("贰贰")
    case 3:
        print("叁叁叁")



