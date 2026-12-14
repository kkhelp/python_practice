"""
一.书籍管理

二.文件管理
    文件: 磁盘中的数据集合
    文件的后缀:
            windows中 是通过后缀区分文件的类型
    文件的分类:
         文本文件: .txt
                 gbk  一个汉字两个字节
                 utf-8 一个汉字三个字节
         二进制文件: 音频 视频  图片

    文件的路径:
         绝对路径:
              windows:从盘符开始到文件或文件夹的地址
                      D:\\classs_sources\\261130\\01-python基础\\day08\\视频 \\晨测.mp4
              linux: /
         相对路径: 相对当前的文件或目录进行查找
              ./(可以省略的): 文件所在的路径
              ../: 上一层
         原始字符串:  print("Hello\nWorld")
                     print(r"Hello\nWorld")      Hello\nWorld

    文件的读写:
        open(文件的路径,mode,encoding)
        mode:  r  w  a   b
               rb  wb
        encoding:文本模式有效

       写: write()
       读: read()
           readline()
           readlines(): 将每一行数据存到列表内

    文件的复制:
       shutil
            copy()
            copy2() 携带元数据 时间
            copyfileobj()  可以指定 缓存去大小 默认 1mb
            copytree() 复制文件夹
            rmtree() 递归删除文件夹(不可恢复 慎用)


    其他函数:
        1.seek()
        2.重命名
        3.创建
        4.路径操作
                分割路径
                拼接路径
        5.判断
             文件
             文件夹
             存在
        6.文件大小
        7.文件夹大小
三.异常操作
    语法错误 不能处理
    异常:
        ZeroDivisionError: division by zero 除数不能为0
        TypeError: unsupported operand type(s) for +: 'int' and 'str'
        ValueError:invalid literal for int() with base 10: '3.14'
        KeyboardInterrupt:
        IndexError: list index out of range

    异常处理:
        1.处理
            try:
                可能发生异常的代码
            except 异常类型1:
                异常处理的代码
            except 异常类型2 [as  e]:
                异常处理的代码
            except(异常类型3, 异常类型4, 异常类型5):
                异常处理的代码
            except:
                异常处理的代码
            [else:
                没有发生异常执行]
            [finally:
                无论如何都要执行的代码]
           注意:
              1.发生异常后 异常下面代码不执行
              2. 使用traceback.print_exc() 展示异常的详细信息  异常的位置 异常的类型 异常的原因
              3.except:没有写类型 可以作为兜底操作
              4. Exception 是所有业务异常的父亲

        2.抛出
            自动抛出: 当发生异常后 产生异常对象 如果没有处理则沿着调用关系 逐级向上抛出 直到抛给python解释器
                     打印异常的详细信息 异常的抛出轨迹 异常的类型 异常的原因
                     终止程序
            手动抛出:业务数据不满足实际需求
                    raise: 抛出一个异常对象
                    assert 条件  如果为False会触发

四.with:
    作用:提供了一种简洁的方式来确保资源的正确获取和释放
    语法: with 表达式 as variable:
    注意:
       1.表达式  满足上下文管理器协议
       2.通常是一个对象或函数调用，该对象需要是一个上下文管理器，即实现了 `__enter__`和`__exit__`方法
       3.variable：是可选的，用于存储expression的`__enter__`方法的返回值。



五.自定义异常:  异常类型更符合的业务需求

    how: class 异常类型(系统异常类型):
              pass





"""
