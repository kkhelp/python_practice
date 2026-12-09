"""
@Author: 匿名用户
@Date: 2026/12/9 18:22
@Desc: 改造图书管理系统

books_list = [
    { "book_id": 1, "book_name": "侠客行", "book_author": "匿名", "book_price": 16.0 }
]
"""
from logging import debug


# import functools

class Book:
    """
    图书类
    """
    def __init__(self, book_id = None, book_name = None, book_author = None, book_price = None):
        self.id = book_id if book_id else input("请输入编号：")
        self.name = book_name if book_name else input("请输入书名：")
        self.author = book_author if book_author else input("请输入作者：")
        self.price = book_price if book_price else input("请输入价格：")

    def __str__(self):
        return f"编号:{self.id} 书名:{self.name} 作者:{self.author} 价格:{self.price}"
    # def __dir__(self):
    #     return f"编号:{self.id} 书名:{self.name} 作者:{self.author} 价格:{self.price}"

class BookManager:
    """
    图书管理类
    """
    def __init__(self):
        self.books_list = [Book('1', '侠客行', '匿名', '16.0')]
        self.ids_idx = {} # 维护一个编号对应列表索引的集合

    # 根据编号查询图书信息
    def get_book_by_id(self, book_id: str):
        if book_id not in self.ids_idx:
            return "编号不存在..."
        return self.books_list[self.ids_idx[book_id]]

    # 查询所有图书信息
    def get_all_books(self):
        if len(self.books_list) == 0:
            return "图书数据为空..."
        return self.__str__()

    # 新增图书
    def add_book(self, book_id: str):
        if book_id in self.ids_idx:
            return "编号已存在..."
        self.books_list.append(Book(book_id))
        self.ids_idx[book_id] = len(self.books_list) - 1
        return "添加成功"

    # 根据编号删除图书
    def delete_book_by_id(self, book_id: str):
        if book_id not in self.ids_idx:
            return "编号不存在..."
        self.books_list.pop(self.ids_idx[book_id])
        self.ids_idx.pop(book_id)
        return "删除成功"

    # 删除所有图书信息
    def delete_all_books(self):
        self.books_list.clear()
        self.ids_idx.clear()

    # 根据编号修改图书信息
    def update_book_by_id(self, book_id: str):
        if book_id not in self.ids_idx:
            return "编号不存在..."
        self.books_list[self.ids_idx[book_id]] = Book(book_id)
        return "修改成功"

    def __str__(self):
        sum_str = ""
        for n in self.books_list:
            sum_str += str(n) + "\n"
        return sum_str

def main():
    """
    程序入口：把交互驱动逻辑放进函数，避免临时变量污染全局作用域
    （消除与方法参数 book_id 同名的“从外部作用域隐藏名称”警告）
    """
    flag = True
    book_mg = BookManager()
    while flag:
        print("""
          欢迎来到图书管理系统
            1.添加图书
            2.根据id修改
            3.根据id查询
            4.查询所有图书
            5.根据id删除某个图书
            6.退出
        """)
        opr = input("请输入操作编号：")
        match opr:
            case "1": # 添加图书
                book_id = input("请输入添加的编号：")
                print(book_mg.add_book(book_id))
            case "2": # 根据id修改
                book_id = input("请输入修改的编号：")
                print(book_mg.update_book_by_id(book_id))
            case "3": # 根据id查询
                book_id = input("请输入查询的编号：")
                print(book_mg.get_book_by_id(book_id))
            case "4": # 查询所有图书
                print(book_mg.get_all_books())
            case "5": # 根据id删除某个图书
                book_id = input("请输入删除的编号：")
                print(book_mg.delete_book_by_id(book_id))
            case "6": # 退出
                print("欢迎您下次再来")
                flag = False
            case _:
                print("输入错误，请重新输入...")


if __name__ == "__main__":
    main()

