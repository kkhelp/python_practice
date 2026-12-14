"""
书籍类:
    实例属性  编号 书名 作者 价格
    重写__str__:快速展示属性值

书籍管理类:
   实例属性 books=[]

   添加书籍
   查询所有书籍
   根据书籍的编号id获取书籍
   根据id修改书籍
   根据id删除书籍


b1=Book( "1","红楼梦", "曹雪芹", 999.5)
b2=Book( "2","西游记", "吴承恩", 999.5)

self.books=[b1,b2]
"""


class Book:
    def __init__(self, book_id, book_name, book_author, book_price):
        self.book_id = book_id
        self.book_name = book_name
        self.book_author = book_author
        self.book_price = book_price

    def __str__(self):
        return f"编号:{self.book_id},书名:{self.book_name},作者:{self.book_author},价格:{self.book_price}"


class BookManager:
    """
    书籍管理类
    管理书籍对象的增删改查
    """

    def __init__(self):
        self.books = []

    def add_book(self, book):
        """
        添加书籍
        :param book: 要添加的书籍对象
        :return:
        """
        self.books.append(book)

    def show_books(self):
        """

        如果有书籍 展示所有的书籍信息
        否则 提示没有书籍请添加
        :return:
        """
        if self.books:
            for book in self.books:
                print(book)
        else:
            print("没有书籍 请您添加")

    def getbook_byid(self, id):
        """
        根据id获取书籍对象
        :param id: 要查询的id
        :return: 书籍对象
        """

        for book in self.books:
            if book.book_id == id:
                return book
        # 如果返回None 则说明 列表内没有此id的书籍
        return None

    def updatebook_byid(self, id, newbook):
        """
        根据id 修改书籍
        :param id: 要修改的书籍编号
        :param newbook: 新的书籍对象
        :return:
        """
        for book in self.books:
            if book.book_id == id:
                book.book_name = newbook.book_name
                book.book_author = newbook.book_author
                book.book_price = newbook.book_price
                print("更新成功")
                break
        else:
            print("查无此id的书籍")

    def delbook_byid(self, id):
        """
        根据id删除书籍
        :param id: 要删除的书籍id
        :return:
        """

        for index, book in enumerate(self.books):
            if book.book_id == id:
                del self.books[index]
                print("删除成功")
                break
        else:
            print(f"查无此id {id} 的书籍 不能进行删除")


flag = True
#todo 书籍管理对象放到循环外 如果放到循环内 每一次循环就会重新创建一次 列表就会重写初始化一次
bm = BookManager()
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

    choose = input("请您输入编号进行选择:")

    match choose:
        case "1":
            '''
            1.获取用户输入的信息
            2.将零散信息封装为对象
            3.调用书籍管理类的方法 添加图书对象
            4.提示信息
            '''
            book_id = input("请您输入书籍id:")
            book_name = input("请您输入书籍名字:")
            book_author = input("请您输入书籍作者:")
            book_price = float(input("请您输入书籍的价格:"))
            #2.将零散信息封装为对象
            book = Book(book_id, book_name, book_author, book_price)
            #3.调用书籍管理类的方法 完成添加
            bm.add_book(book)
            #4.提示
            print("添加成功")

        case "2":
           '''
           1.获取要修改的书籍编号
           2.获取指定编号对应的书籍对象
           3.判断书籍对象是否存在 
           4.如果存在 直接更改 书名 作者 价格
           '''
           update_id = input("请您输入要修改的书籍id:")
           #获取指定编号对应的书籍对象
           book = bm.getbook_byid(update_id)
           if book:
               # book.book_name="AAAA"
               book.book_name=input("修改的书籍名字:")
               book.book_author=input("修改的书籍作者:")
               book.book_price=float(input("修改的书籍价格:"))
               print("修改成功")
           else:
               print(f"无法修改 不存在当前id为{update_id}的书籍")


        case "3":
             '''
             1.获取用户输入的id
             2.根据id进行查询
             3.提示信息
             '''
             id = input("请您输入图书编号:")
             book = bm.getbook_byid(id)
             if book:
                 print(book)
             else:
                 print("查无此id的书籍")


        case "4":
            bm.show_books()
        case "5":
            '''
            1.获取删除的id
            2.调用方法进行删除操作
            '''
            del_id = input("请您输入删除的id:")

            bm.delbook_byid(del_id)


        case "6":
            flag = False
            print("欢迎您下次再来")
        case _:
            print("您的选择有误 请重新选择!!!")
