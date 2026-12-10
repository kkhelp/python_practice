"""
@Author: 匿名用户
@Date: 2026/12/10 11:02
@Desc: 三改图书管理系统

books_list = [
    { "book_id": 1, "book_name": "侠客行", "book_author": "匿名", "book_price": 16.0 }
]

欢迎来到图书管理系统
            1.添加图书
            2.根据id修改
            3.根据id查询
            4.查询所有图书
            5.根据id删除某个图书
            6.退出
"""
from email import message


class Book:
    """
    图书类
    @param book_id: 图书编号
    @param book_name: 图书名称
    @param book_author: 图书作者
    @param book_price: 图书价格
    """
    def __init__(self, book_id: str, book_name, book_author, book_price):
        self.book_id = book_id
        self.book_name = book_name
        self.book_author = book_author
        self.book_price = book_price
    def __str__(self):
        return f"编号：{self.book_id}, 书名：{self.book_name}, 作者：{self.book_author}, 价格：{self.book_price}"
    def __repr__(self):
        return f"编号：{self.book_id}, 书名：{self.book_name}, 作者：{self.book_author}, 价格：{self.book_price}"


class BookManager:
    """
    图书管理系统类
    """
    def __init__(self):
        # key图书编号 value图书对象
        self.books_dict ={
            "1": Book("1", "侠客行", "匿名", "16.0"),
            "2": Book("2", "金瓶梅", "匿名", "16.0"),
            "3": Book("3", "海浪行", "匿名", "16.0"),
        }

    def add(self, book: Book|None):
        if book is None: raise ValueError("添加的图书对象不能为空")
        if book.book_id in self.books_dict:
            raise ValueError(f"图书编号{book.book_id}已存在")
        self.books_dict[book.book_id] = book

    def remove(self, book_id):
        if book_id not in self.books_dict:
            raise ValueError(f"图书编号{book_id}不存在")
        del self.books_dict[book_id]

    def set(self, book_id, book):
        if book_id not in self.books_dict:
            raise ValueError(f"图书编号{book_id}不存在")
        self.books_dict[book_id] = book

    def get(self, book_id = None):
        """
        根据编号查询图书
        如果不传book_id则返回所有图书数据
        :param book_id:
        :return: Book | None | list
        """
        if book_id:
            return self.books_dict.get(book_id)
        else:
            return list(v for k,v in self.books_dict.items())

    def is_book(self, book_id) -> bool:
        return book_id in self.books_dict


def run():
    book_manager = BookManager()
    def input_book(bid):
        book_name = input("请输入图书名称：")
        book_author = input("请输入图书作者：")
        book_price = input("请输入图书价格：")
        return Book(bid, book_name, book_author, book_price)

    # def callback(success, failure, *args, **kwargs):
    #     # print(f"{args=},{kwargs}")
    #     # book_id, success_msg, fail_msg = kwargs
    #     if book_manager.is_book(kwargs["book_id"]):
    #         success(*args, **kwargs)
    #         if kwargs.get("success_msg"): print(kwargs["success_msg"].format(kwargs["book_id"]))
    #     else:
    #         failure(*args, **kwargs)
    #         if kwargs.get("fail_msg"): print(kwargs["fail_msg"].format(kwargs["book_id"]))

    flag = True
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
                book_id = input("请输入图书编号：").strip()
                if book_manager.is_book(book_id):
                    print(f"图书编号{book_id}已存在")
                else:
                    book_manager.add(input_book(book_id))
                    print(f"图书添加成功")
                # pass
            case "2": # 根据id修改
                book_id = input("请输入图书编号：").strip()
                if book_manager.is_book(book_id):
                    book_manager.set(book_id, input_book(book_id))
                    print(f"图书编号{book_id}修改成功")
                else:
                    print(f"图书编号{book_id}不存在")
                # pass
            case "3": # 根据id查询
                book_id = input("请输入图书编号：").strip()
                print(book_manager.get(book_id) if book_manager.get(book_id) else "图书编号不存在")
                # pass
            case "4": # 查询所有图书
                print("\n".join(map(lambda x:str(x), book_manager.get())) if book_manager.get() else "暂无数据")
                # pass
            case "5": # 根据id删除某个图书
                book_id = input("请输入图书编号：").strip()
                if book_manager.is_book(book_id):
                    book_manager.remove(book_id)
                    print(f"图书编号{book_id}删除成功")
                else:
                    print(f"图书编号{book_id}不存在")
                # pass
            case "6":
                print("欢迎您下次再来!")
                flag = False
            case _:
                print("输入有误...")

if __name__ == "__main__":
    run()
