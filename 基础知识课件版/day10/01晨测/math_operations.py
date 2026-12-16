"""
@Author:志哥
@Date:2026/12/14 09:07
@Desc:
"""

def add(a,b):
    return a+b

def _multiply(a,b):
    return a*b

__all__=['add','_multiply']

if __name__ == '__main__':
    print("add math",add(3,4))