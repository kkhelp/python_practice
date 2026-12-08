"""
对容器操作:
   1.将每一本书封装为一个字典
    {"book_id":"1","book_name":"红楼梦","book_author":"曹雪芹","book_price":99.5}
   2.准备一个列表 进行书籍字典的存储
   [
    {"book_id":"1","book_name":"红楼梦","book_author":"曹雪芹","book_price":99.5},
    {"book_id":"2","book_name":"西游记","book_author":"吴承恩","book_price":99.5}
   ]

"""

#循环的标识
flag=True

#todo 循环外 放到循环内 每执行一次循环 就会清空一次
book_list = []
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
    choose = input("请您输入编号:")
    match choose:
        case "1":
            '''
            1.录入图书的信息 编号 书名 作者 价格 
            
            2.将零散信息封装为一个字典
            
            3.将字典添加到列表内
            
            4.提示 添加成功
            
            '''
            #1.录入图书的信息 编号 书名 作者 价格
            book_id = input("请您输入图书的编号:")
            book_name = input("请您输入图书的书名:")
            book_author = input("请您输入图书的作者:")
            book_price = float(input("请您输入图书的价格:"))
            #2.将零散信息封装为一个字典
            book_dict = {"book_id":book_id,"book_name":book_name,"book_author":book_author,"book_price":book_price}
            #3.将字典添加到列表内
            book_list.append(book_dict)
            #4.提示 添加成功
            print("添加成功")

        case "2":
           '''
           1.获取用户输入的更改的编号
           2.判断编号是否存在
           2.1 存在 对 书名 作者 价格 进行更改
               提示修改成功
           2.2 不存在 提示 不存在指定id的书籍 不能更改
           '''
           # 1.获取用户输入的更改的编号
           update_id = input("请您输入修改的书籍编号:")

           # 2. 对书籍列表进行遍历 查看指定的id是否存在
           for book in book_list:
               if book["book_id"] == update_id:
                   # 2.1 存在 对 书名 作者 价格 进行更改
                   new_name=input("请您输入新的书名:")
                   new_author=input("请您输入新的作者:")
                   new_price=float(input("请您输入新的价格:"))
                   #进行更新
                   book.update({
                       "book_name":new_name,
                       "book_author":new_author,
                       "book_price":new_price
                   })
                   #提示信息
                   print("更新完成")
                   break
           else:
               print(f"查无此id为{update_id}的书籍 不能更改")


        case "3":
            '''
            1.获取用户输入的id
            2.判断是否存在此id 如果存在则展示对应的书籍
            3.如果不存在 则提示 查无此id的书籍
            '''
            #1.获取用户输入的id
            id = input("请您输入查询的图书编号:")
            #2.判断是否存在此id 如果存在则展示对应的书籍
            #2.1对书籍列表进行遍历
            for book in book_list:
                if book["book_id"] == id:
                    print(f"书籍编号:{book['book_id']},书名:{book['book_name']},作者:{book['book_author']},价格:{book['book_price']}")
                    break
            else:
                print(f"没有此id为{id}的书籍")


        case "4":
            if book_list: # 空容器是False
                for book in book_list:
                    print(f"编号:{book.get('book_id')},书名:{book.get('book_name')},作者:{book['book_author']},价格:{book['book_price']}")

            else:
                print("书店没有书籍 请您添加")
        case "5":
           '''
           1.获取用户输入的删除id
           2.判断id是否存在 存在则删除 
           2.1 采用既要获取下标又获取元素的方式进行删除
               提示删除成功
           2.2 如果不存在则提示 查无此id的书籍 不能删除
           '''
           # 1.获取用户输入的删除id
           del_id = input("请您输入删除书籍的id:")
           #2.对列表遍历  判断id是否存在
           for index,book in enumerate(book_list):
               if book["book_id"] == del_id:
                   del book_list[index]
                   print(f"删除id为{del_id}的书籍成功")
                   break
           else:
               print(f"查无id为{del_id}的书籍 不能删除")





        case "6":
            print("欢迎您下次再来!!!")
            flag=False
        case _:
            print("请您输入正确的编号")




