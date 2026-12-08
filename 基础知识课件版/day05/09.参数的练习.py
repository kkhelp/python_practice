"""
 (1) 获取任意个整数的平均值


（2）定义一个函数calculate，功能可以接收2个整数，及其任意个运算符，实现对这2个整数的计算。
如果没有传入运算符，返回None
calculate(1,2) 返回None
calculate(1,2,"+") 返回3
calculate(1,2,"+","-","*","/"), 返回[3,-1,2,0.5]
如果做和除法相关操作时 除数为0
calculate(1,0,"+","-","*","/","**"), 返回[1,1,0,"除数不能为0",1]
"""

print(2**0)
# print(3/0)
# print(3%0)
print(eval("3+3"))


'''
 (1) 获取任意个整数的平均值
'''

print("--------------------")
def get_avg(*args):

    return sum(args)/len(args)



r1=get_avg(1,2,3,4,5,6,7,8,9,10)

print(r1)
r2=get_avg(10,20,30)
print(r2)
print("--------------------")
'''
（2）定义一个函数calculate，功能可以接收2个整数，及其任意个运算符，实现对这2个整数的计算。
如果没有传入运算符，返回None
calculate(1,2) 返回None
calculate(1,2,"+") 返回3
calculate(1,2,"+","-","*","/"), 返回[3,-1,2,0.5]
如果做和除法相关操作时 除数为0
calculate(1,0,"+","-","*","/","**"), 返回[1,1,0,"除数不能为0",1]
'''

def calculate2(a,b,*operator):
    '''
     1.对运算符的数量判断 如果为0 则直接返回None
     2.定义列表 存储结果
     3. 对运算符进行遍历
       让a b两个整数与每一个运算符进行操作 将结果添加到列表内
    '''
    if len(operator)==0:
        return None

    result_list=[]
    #对运算符进行遍历
    for e in operator:
        match e:
            case "+":
                result_list.append(a+b)
            case '-':
                result_list.append(a-b)
            case '*':
                result_list.append(a*b)
            case '/':
                if b==0:
                    result_list.append("除数不能为0")
                else:
                    result_list.append(a/b)
            case '%':
                result = a%b if b!=0 else "除数不能为0"
                result_list.append(result)

            case "**":
                result_list.append(a**b)

    return result_list


def calculate(a,b,*operator):
    if len(operator)==0:
        return None
    result_list=[]
    for e in operator:
        if b==0 and (e=='/' or e=='%'):
            result_list.append("除数不能为0")
        else:
            result_list.append(eval(f'{a}{e}{b}'))

    return result_list



print(calculate(1,2))
print(calculate(1,2,"+"))
print(calculate(1,2,"+",'-','*','/','%','**'))
print(calculate(3,0,"+",'-','*','/','%','**'))
