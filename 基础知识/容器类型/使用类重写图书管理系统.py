"""
@Author: 匿名用户
@Date: 2026/12/7 10:59
@Desc: 使用类重写图书管理系统
books_list = [
    { "book_id": 1, "book_name": "侠客行", "book_author": "匿名", "book_price": 16.0 }
]
"""

class Books():
    book_list = {}
    # count = 0

    def __init__(self, book_id: str,
                 book_name: str,
                 book_author: str,
                 book_price: float = 0.0) -> None:
        self.book_id = book_id
        self.book_name = book_name
        self.book_author = book_author
        self.book_price = book_price
        self.add_book(dict(book_id=book_id,
                           book_name=book_name,
                           book_author=book_author,
                           book_price=book_price))

    @classmethod
    def add_book(cls, book: dict):
        cls.book_list.append(book)
    @classmethod
    def remove_book_by_id(cls, book_id: str):
        pass
    @classmethod
    def remove_book(cls, book: dict):
        cls.book_list.remove(book)
    @classmethod
    def get_books(cls) -> list:
        return cls.book_list



