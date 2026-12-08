"""
@Author: 匿名用户
@Date: 2026/12/5 17:16
@Desc: 简易图书管理练习
欢迎来到图书管理系统

"""
books_list = [
    { "book_id": 1, "book_name": "侠客行", "book_author": "匿名", "book_price": 16.0 }
]

# 根据id判断图书是否存在
def has_book_id(id):
    for n in books_list:
        if str(n["book_id"]) == str(id): return True
    return False

# 根据图书id获取对应图书数据在列表中的索引
def get_book_idx_by_id(id):
    for idx, val in enumerate(books_list):
        if str(val["book_id"]) == str(id):
            return idx
    return print(f"id为 {id} 的图书不存在，请重新输入...")
# 根据id获取图书数据
def get_book_info_by_id(id):
    for n in books_list:
        if str(n["book_id"]) == str(id):
            return n
    return print(f"id为 {id} 的图书不存在，请重新输入...")

# 添加图书
def add_book():
    book_id = input("请您输入图书的编号：").strip()
    if has_book_id(book_id):
        print(f"id为 {book_id} 的图书已经存在，请重新添加...")
        return
    book_name = input("请您输入图书的书名：").strip()
    book_author = input("请您输入图书的作者：").strip()
    book_price = input("请您输入图书的价格：").strip()
    # try:
    #     float(book_price)
    # except TypeError:
    #     print(f"您输入的图书价格 {book_price} 不是一个数值，请重新输入...")
    #     return

    books_list.append({ "book_id": book_id, "book_name": book_name, "book_author":
        book_author, "book_price": book_price })
    print("添加成功")

# 根据id修改图书
def update_book_id():
    book_id = input("请您输入图书的编号：").strip()
    book_info = get_book_info_by_id(book_id)
    if not isinstance(book_info, dict): return
    book_name = input("请您输入图书的书名：").strip()
    book_author = input("请您输入图书的作者：").strip()
    book_price = input("请您输入图书的价格：").strip()

    # 如果输入为空则默认不修改
    if book_name: book_info["book_name"] = book_name
    if book_author: book_info["book_author"] = book_author
    if book_price: book_info["book_price"] = book_price
    print("修改成功")

# 查询所有的图书
def get_all_book():
    if not books_list: return print("图书数据为空...")
    # 如果需要可以依据编号、书名、作者、价格进行排序
    for n in sorted(books_list, key=lambda k: k["book_id"]):
    # for n in books_list:
        print(f"编号:{n["book_id"]} 书名:{n["book_name"]} 作者:{n["book_author"]} 价格:{n["book_price"]}")

# 根据id查询图书
def get_book_id():
    book_id = input("请您输入图书的编号：").strip()
    book_info = get_book_info_by_id(book_id)
    if not isinstance(book_info, dict): return
    print(f"编号:{book_info["book_id"]} 书名:{book_info["book_name"]} 作者:{book_info["book_author"]} 价格:{book_info["book_price"]}")

# 根据id删除图书
def delete_book_id():
    book_id = input("请您输入图书的编号：").strip()
    book_info = get_book_info_by_id(book_id)
    if not isinstance(book_info, dict): return
    books_list.remove(book_info)
    print("删除成功")

# 展示内容
str_display = """
      欢迎来到图书管理系统
        1.添加图书
        2.根据id修改
        3.根据id查询
        4.查询所有图书
        5.根据id删除某个图书
        6.退出
"""

flag = True
while flag:
    print(str_display)
    # 1、2、3、4、5、6
    opr = input("请输入操作编号：")
    match opr:
        case '1':
            add_book()
        case '2':
            update_book_id()
        case '3':
            get_book_id()
        case '4':
            get_all_book()
        case '5':
            delete_book_id()
        case '6': # 退出系统
            print("欢迎您下次再来")
            flag = False
        case _:
            print("没有这个操作序列...")




