"""
@Author: 匿名用户
@Date: 2026/12/7 21:12
@Desc: 顺序存储结构
顺序存储，空间连续
"""
class ListC():
    list_c = []
    length = 0
    MAX_ARRAY_LEN = 20
    def __init__(self):
        pass

    @classmethod
    def insert(cls, idx: int, val):
        """
        模拟循序存储插入元素
        :param idx:
        :param val:
        :return:
        """
        if idx < 0 or idx >= cls.length != 0:
            raise ValueError("index out of range")
        if cls.length + 1 > cls.MAX_ARRAY_LEN:
            cls.MAX_ARRAY_LEN += 10 # 扩容
        if idx == cls.length: cls.list_c[cls.length] = val
        else:
            for n in range(cls.length - 1, idx + 1, -1):
                cls.list_c[n + 1] = cls.list_c[n]
            cls.list_c[idx] = val
        cls.length += 1

    def __str__(self) -> str:
        str_print = "["
        for i,n in enumerate(self.list_c):
            if n is None: continue
            str_print += str(n) + ", "
        str_print += "]"
        return str_print


lts1 = ListC()
lts1.insert(0, "aaa")
print(lts1)





