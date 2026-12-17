"""
@Author: 匿名用户
@Date: 2026/12/16 08:56
@Desc: 复习01
"""
from collections import defaultdict

"""
注释：
    单行注释：# 开头的单行语句
    多行注释：''' 和 \""" 包裹的多行语句（斜杠表示转义）
        多行注释本质是字符串
变量：程序运行过程中可以被修改的数据
常量：约定不能修改的数据，命名通常全大写
标识符：
    由数字、字母、下划线组成的名称,不能数字开头
    严格区分大小写
    不能是Python关键字
    建议命名见名知意
    命名方式：
        大驼峰命名法：每个单词首字母大写 XxxYyyZzz
        小驼峰命名法：首个单词首字母小写，后续单词首字母大写 xxxYyyZzz
        蛇形命名法：每个单词之间用下划线连接 xxx_yyy_zzz
关键字：
    获取当前版本所有关键字
        import keyword
        print(keyword.kwlist)
基本数据类型：
    int 整数
        小整数池 [-5, 256]
    float 浮点数
    bool 布尔值
    None 空值
容器数据类型：
    str 字符串 不可变 元素可重复
    list 列表 可变 有序 元素可重复
    tuple 元组 不可变 有序 元素可重复
    dict 字典 可变 有序 key唯一 value可重复
    set 集合 可变 无序 元素唯一
数据类型判断：
    type(数据)
    isinstance(数据, 类型)
基本数据类型转换：
    int()
    float()
    str()
    bool()
int
    数字很大时，可以使用下划线分割 比如一个小目标 1_0000_0000
    小整数池 [-5, 256]
    大整数池 每次创建大整数一般会放进去，最终根据python的环境优化来决定
float
    浮点数 是一个近似值 计算时会存在微小误差
    使用Decimal来操作浮点数 计算更准确
bool
    True/False Ture对应1 False 0
    表示False的数据有：
        False
        0
        0.0
        空集合
        None
字符串：
    字符串缓冲池
    '\' 在多行文本末尾处，表示续行符
    \n 换行符
    \t 制表符
    \r 回车符
    \b 退格符
字符集和字符编码：
    Unicode、ASCII、GBK（一个中文占两个字节）、UTF-8（一个中文占3个字节）
    ASCII中 a->97 A->65 0->48
自动数据类型转换：
    如果可转，小的数据类型会自动转成大的数据类型
手动数据类型转换：
    int()
    float()
    str()
    bool()
    repr() 转字符串，可以转义其中的特殊字符
    eval() 执行其中的表达式
    bin() 整数转二进制数
    oct() 整数转八进制数
    hex() 整数转十六进制数
    ord() 字符转ASCII码
    chr() 整数转Unicode字符
    tuple()
    list()
    set()

运算符
    + - * / **幂运算 //整除 %求余
    > < >= <= == != :=海象运算符，先比较后赋值
    逻辑运算符：
        and与 or或 not非
    成员运算符：
        in
        not in
    身份运算符：比较地址
        is
        is not
    原码、反码、补码
        正数三码相等，负数反码是原码取反，补码是反码加1
    位运算符：
        &与 |或 !非 ~按位取反 ^异或 <<左移 >>右移
"""
"""
======流程控制语句======
输入输出语句：
    输入函数：input(提示信息)
        获取的数据类型是字符串
    输出语句：print(输出内容)
        每一个print()最后都会换行
    格式化输出：
        使用 %s %d %f 占位 print("你的名字：%s" % name)
            d十进制整数 f浮点数 s字符串 o八进制 x十六进制 e科学计数法
        使用format()，字符串.format("你的名字：{}".format(name))
        format的简写形式，f"你的名字：{name}"
        对参数进行格式化：{参数名:格式符[.精度]类型}
            {:.nf} 保留小数点后n位 {:+.nf} {:-.nf}带符号
            {:?<5} 左对齐 {:?>5} 右对齐 长度5，?填充剩余空位
            {:,} 以逗号自动分隔大数字
    分支语句：
        单分支：if 条件: 语句
        双分支：
        多分支
        嵌套分支
        match...case 分支结构
    循环结构
        while
        while...else... while为false执行else语句
        for x in ...    for in else 循环结束后执行else语句
        continue 跳过当前循环到下一循环
        break 结束循环
        pass 占位符
"""
"""
容器类型：list、dict、tuple、set、str
可变容器：list、dict、set
不可变容器：tuple、str
有序的容器称为序列：list、tuple、str
容器的通用操作：
    x in container
    len(container)
    min(container)找最小值 max(container)找最大值 
    sum(container)所有元素求和，元素必须是数值类型
    for x in container: 遍历循环
序列的通用操作：
    seq[n] 通过索引获取元素
    seq[n:m] 切片，获取索引n~m的元素，不包含m
    seq[n:m:step] step步长，获取元素的间隔举例，默认为1
    seq.index(val) 获取val所在的索引
    seq1 +seq2 容器拼接
    seq * n 容器重复n次
    seq.count(val) 获取val出现的次数
    for n in seq: 遍历循环
    for idx, val in enumerate(seq): 获取索引和值
可变序列的操作方法：list（可变，有序，元素可重复）
    seq.append(val)将val添加到序列末尾
    seq.clear() 清空序列
    seq.copy() 浅拷贝
    (iterable 表示可迭代对象)
    seq.extend(iterable) 将iterable中的元素添加到序列末尾
    seq.insert(idx, val) 在指定索引处插入val
    seq.pop(idx=-1) 删除指定索引处的元素，默认删除末尾元素.并返回删除的元素
    seq.remove(val) 删除第一次 == 匹配的val，不存在抛出ValueError
    seq.reverse() 原地反转序列，返回None
    sort(key=None, reverse=False) 原地排序
        key: 带参数的函数，指定排序的规则
        reverse:指定排序的顺序 False 升序 True 降序
元组tuple：不可变、有序、元素可重复
range对象：
    range(stop) 创建一个从0到stop的序列
    range(start, stop, step=1) 创建一个从start到stop的序列，不包含stop，步长为step
字符串的方法：
    str.capitalize() 首字母大写(仅第一个字母)，其余小写
    str.casefold() 转换为小写，转换更彻底，用于忽略大小写
    str.lower() 返回小写字符串
    str.upper() 返回大写字符串
    str.center(width, fillchar=' ', /) 返回长度是width的居中字符串，填充字符为fillchar
    str.count(sub[, start[, end]]) 返回sub出现的次数，start和end指定搜索的区间
    str.encode(encoding='utf-8', errors='strict') 将字符串编码为bytes对象
    str.startswith(prefix[, start[, end]]) 判断字符串是否以prefix开头。prefix可以是元组，匹配其中一个即可。
    str.endswith(suffix[, start[, end]]) 判断字符串是否以suffix结束。suffix可以是元组，匹配其中一个即可。
    str.expandtabs(tabsize=8) 返回一个字符串，将制表符替换为tabsize个空格
    str.find(sub[, start[, end]]) 返回sub在字符串中首次出现的索引，start和end指定搜索的区间, -1表示未找到
    str.rfind(sub[, start[, end]]) 返回sub在字符串中最后出现的索引，start和end指定搜索的区间
    str.index(sub[, start[, end]]) 类似find()，但找不到则抛出ValueError
    str.rindex(sub[, start[, end]]) 类似rfind，但找不到则抛出ValueError
    str.join(iterable, /) 将iterable中的元素以字符串连接，并返回一个新字符串
    str.ljust(width, fillchar=' ', /) 返回一个长度是width的左对齐字符串，填充字符为fillchar
    str.rjust(width, fillchar=' ', /) 返回一个长度是width的右对齐字符串，填充字符为fillchar
    str.strip(chars=None, /) 移除字符串左右两边的chars字符，默认为空格
    str.lstrip(chars=None, /) 移除字符串左边的chars字符，默认为空格
    str.rstrip(chars=None, /) 移除字符串的右边chars字符，默认为空格
    str.removeprefix(prefix, /) 移除字符串的prefix前缀，返回新的字符串
    str.removesuffix(suffix, /) 移除字符串的suffix后缀，返回新的字符串
    str.replace(old, new, /, count=-1) 替换字符串old为new，count指定替换的次数，默认为-1
    str.split(sep=None, maxsplit=-1) 分割字符串，返回一个列表
    str.rsplit(sep=None, maxsplit=-1) 从最右边开始分割字符串，返回一个列表
    str.splitlines(keepends=False)
    str.swapcase() 将字符串中的字母大写转换为小写，小写转换为大写
    str.title() 将字符串中的每个单词首字母大写
    str.translate(table, /) 将字符串中的字符映射到对应的字符，并返回一个新字符串
    str.zfill(width, /) 返回一个长度是width的填充字符串，填充字符为0，向左填充
    str.isalnum() 如果字符串中的所有字符都是字母数字类且至少有一个字符则返回 True，否则返回 False
    str.isalpha() 如果字符串中的所有字符都是字母且至少有一个字符，则返回 True
    str.isascii() 如果字符串为空或字符串中的所有字符均为 ASCII 则返回 True
    str.isdecimal() 如果字符串中的所有字符都是十进制数码字符且至少有一个字符则返回 True
    str.isdigit() 如果字符串中的所有字符都是数字且至少有一个字符，则返回 True。范围比isdecimal大
    str.isnumeric() 如果字符串中的所有字符均为数值类字符，且至少有一个字符则返回 True
    str.isidentifier() 如果字符串是有效的标识符，返回 True
    str.islower() 如果字符串中的所有字符都是小写，则返回 True
    str.isprintable() 如果字符串中的所有字符均为可打印字符则返回 True
    str.isspace() 如果字符串中的所有字符都是空白字符，则返回 True
    str.istitle() 如果字符串中的所有单词都是标题，则返回 True
"""
"""
set集合（可变、无序、元素唯一）
set.isdisjoint(other, /) 集合和other没有共有的元素返回true，两集合不相交
set.issubset(other, /) 集合的每个元素是否都在other中，set为other的子集
set.issuperset(other, /) other是否为set的子集
set.union(*others) 返回新集合，set与others的并集
set.intersection(*others) 返回新集合，set与others的交集
set.difference(*others) 返回新集合，set与others的差集
set.symmetric_difference(other, /) 返回新集合，set与others的对称差集（交集之外的元素）
set.copy() 返回set的浅拷贝
set.update(*others) 原地修改set 添加others中的元素到set中
set.intersection_update(*others) 原地修改，只保留set与others的交集元素
set.difference_update(*others) 原地修改，只保留set与others的差集元素
set.add(elem, /) 添加元素
set.remove(elem, /) 删除元素，不存在则抛出 KeyError
set.discard(elem, /) 删除元素，不存在则不进行任何操作
set.pop() 随机删除一个元素，删除空集合抛出 KeyError 
set.clear() 删除所有元素
...
字典dict：可变、有序、key唯一value可重复
python3.7及之后，元素有序。python3.7之前无序
list(d) 返回字典key的列表
d[key] key不存在则抛出KeyError异常
d[key] = value 将 d[key] 设为 value
del d[key] 将 d[key] 从 d 中移除，key不存在则抛出 KeyError异常
key in d key是否存在d的键中
d.clear() 删除所有元素
d.get(key, default=None, /) 返回d[key]，key不存在则返回default
items() 返回一个迭代器，迭代器返回的是字典的元素，格式为(key, value)
keys()  返回一个迭代器，迭代器返回的是字典的key
values() 返回一个迭代器，迭代器返回的是字典的value
d.pop(key, /) 移除key和对应的元素，key不存在则抛出 KeyError异常
d.pop(key, default, /) 移除key和对应的元素，key不存在则返回default，未给出default则同上
d.popitem() 移除字典的最后一个元素，并返回该元素，字典为空则抛出 KeyError异常
reversed(d) 返回一个逆序获取字典键的迭代器。这是 reversed(d.keys()) 的快捷方式。
setdefault(key, default=None, /) 如果字典存在键 key ，返回它的值。如果不存在，插入值为 default 的键 key ，并返回 default
update(**kwargs)
update(mapping, /, **kwargs)
update(iterable, /, **kwargs)
使用 mapping 或 iterable 以及 kwargs 中的键值对更新字典，并覆盖现有键。返回 None。
d | other 创建新字典，other会覆盖d中相同key的value
d |= other 用other的键和值更新d
"""
"""
Python函数
可重复执行的代码块、
定义函数：
    def 函数名(*args, **kwargs):
        函数体
        return 返回值
函数默认返回None
函数说明文档：
    用以说明函数的作用、参数、返回值等信息
    位置：
        def 函数名():
            '''
            函数说明文档
            '''
            pass
函数的返回值
    函数没有return 默认返回None
    函数有return 但没有指定返回值 默认返回None
    函数有return val 指定了返回值
函数的参数传递：
    不可变类型参数：
        函数内改变参数，不影响函数外的实参
    可变类型参数：
        函数内改变参数，函数外实参也会改变
        非嵌套可以使用copy.copy()切断参数内外联系，
        可变参数存在嵌套的可变数据，使用copy.deepcopy()进行深拷贝，切断内外联系
函数的参数形式：
    默认值参数：
        def 函数名(param=1):
            pass
        参数param有默认值，不传参，函数参数会使用默认值参与执行
    位置参数：
        def 函数名(参数1, 参数2, 参数3, ...):
            pass
        传递参数必须依照顺序对应传入
    关键字参数：
        def 函数名(param1=1, pparam2='abc', ...):
            pass
        传递参数必须使用键值对的形式传递，参数名字必须对应上
        函数名(param1=100, param2='张三')
    可变位置传参：
        def 函数名(*args):
            pass
        函数可以接收0~n个位置参数，args在函数内以元组的形式存在
    可变关键字传参：
        def 函数名(**kwargs):
            pass
        函数可以接收0~n个关键字参数，kwargs在函数内以字典的形式存在
    注意：
        默认值参数必须在非默认值参数后
        存在关键字参数，则一定在最后
        位置参数在关键字参数前面
    强制使用位置参数或关键字参数：
        / 前必须使用位置参数 * 后面必须使用关键字参数
        def 函数名(a, b, c, /, d, e, *, key):
            pass
函数递归：
    函数自己调用自己，需要有结束条件，防止无限递归。
函数是一种数据类型：
    可以赋值给变量
    可以作为函数返回值
    可以作为参数传递
    可以存储到其它数据结构中
匿名函数：
    lambda表达式
        lambda 参数1, 参数2, ... : 函数体
三个的内置函数：
内置函数官方说明地址：https://docs.python.org/zh-cn/3.13/builtins/functions.html#built-in-functions
    sorted(iterable, /, *, key=None, reverse=False)
        根据 iterable 中的项返回一个新的已排序列表
        key 单个参数的函数
        reverse False 升序 True 降序
    filter(function, iterable, /)
        使用 iterable 中 function 返回真值的元素构造一个迭代器。
        如果 function 为 None，则会使用标识函数，也就是说，iterable 中所有具有假值的元素都将被移除。
        filter(function, iterable) 相当于一个生成器表达式，
        当 function 不是 None 的时候为 (item for item in iterable if function(item))；
        function 是 None 的时候为 (item for item in iterable if item).
    map(function, iterable, *iterables)
        返回一个将 function 应用于 iterable 的每一项，并产生其结果的迭代器
        如果传入了额外的 iterables 参数，则 function 必须接受相同个数的参数并被用于到从所有可迭代对象中并行获取的项。 
        当有多个可迭代对象时，当最短的可迭代对象耗尽则整个迭代将会停止。
        lst1 = [2, 3, 4, 5, 6]
        lst2 = [10, 20, 30, 40, 50]
        map1 = map(lambda x, y: x + y, lst1, lst2)
        print(list(map1))
三个的标准库函数
官方说明文档：https://docs.python.org/zh-cn/3.13/library/functools.html#functools.reduce
    functools.reduce(function, iterable, [initial, ]/)
        将两个参数的 function 从左至右累积地应用到 iterable 的条目，以便将该可迭代对象缩减为单个值。
        initial 默认为 iterable 的第一个元素
        from functools import reduce
        print(reduce(lambda x, y: x + y, [1, 2, 3, 4, 5])) 等价于 ((((1+2)+3)+4)+5)
    heapq --- 堆队列算法
    heapq.nlargest(n, iterable, key=None)
    说明地址：https://docs.python.org/zh-cn/3.13/library/heapq.html#heapq.nlargest
        从 iterable 所定义的数据集中返回前 n 个最大元素组成的列表。
        key 单参数函数，用于从 iterable 的每个元素中提取比较键
    heapq.nsmallest(n, iterable, key=None) 
        从 iterable 所定义的数据集中返回前 n 个最小元素组成的列表。
        key 单参数函数，用于从 iterable 的每个元素中提取比较键
        建议：
            后两个函数在 n 值较小时性能最好。对于更大的值，使用 sorted() 函数会更有效率。
            此外，当 n==1 时，使用内置的 min() 和 max() 函数会更有效率。
            如果需要重复使用这些函数，请考虑将可迭代对象转为真正的堆。
from heapq import nlargest, nsmallest
from functools import reduce
lst = [
    {"name":"lucy", "age":18, "salary": 15000},
    {"name":"tom", "age":20, "salary": 16000},
    {"name":"jerry", "age":19, "salary": 17000},
    {"name":"alice", "age":18, "salary": 8000},
    {"name":"bob", "age":20, "salary": 9000},
    {"name":"charlie", "age":19, "salary": 10000},
]
# 1）按照薪资从高到低排序
for e in list(sorted(lst, key=lambda x: x["salary"])):
    print(e)
# 2）找出薪资前3高的员工
for e in nlargest(3, lst, key=lambda x: x["salary"]):
    print(e)
# 3）找出薪资低于15000的员工
for e in filter(lambda x: x["salary"] < 15000, lst):
    print(e)
# 4）求所有员工的薪资总和
print(reduce(lambda x, y: x + y["salary"], lst, 0))
# 5）找出年龄最小的员工
for e in nsmallest(2, lst, key=lambda x: x["age"]):
    print(e)
    
函数的注释：
    所有函数的注释都保存在函数的 __annotations__ 属性中。
"""
"""
面向对象之类和对象
程序的设计思路：
    面向过程 POP
    面向对象 OOP
类和对象：
    类：具有相同特征的事物的抽象描述
    对象：实际存在的个体
关于类的官网地址：https://docs.python.org/zh-cn/3.13/tutorial/classes.html#classes
定义类：
    class 类名:
        def __init__(self):
            pass
    类名的命名规范：使用大驼峰命名法
    类的实例化：
        变量名 = 类名(初始化类参数)
    成员的访问：
        类成员访问：类名.成员名
        实例成员访问：实例名.成员名
__init__(self):
    类的构造函数，对类的实例属性进行初始化
    实例化类时，会自动调用类的__init__方法
    self表示当前的实例对象，可以用来调用和访问实例成员
    类实例化还会调用__new__()函数，__new__()函数返回一个对象，__init__()函数对对象进行初始化
    __init__()函数非必须，不重写将使用object类的__init__()函数.所有类都默认继承object
属性：
    类属性：
        通过类名访问，
        通过实例名访问，不推荐，实例属性与类属性同名的话，访问的还是实例属性
    实例属性：
        通过实例名访问，
        每个实例对象各自独立，实例属性也互不影响
    方法：
        实例方法：
            通过实例名访问，类中通过self访问
        类方法：
            通过在方法上使用装饰器@classmethod来将实例方法变成类方法
            @classmethod
            def func(cls):
                pass
            cls表示的是类，可以访问类属性类方法，不能访问实例成员
        静态方法：
            通过在方法上使用装饰器@staticmethod来将实例方法变成静态方法
            @staticmethod
            def func():
                pass
            没有上下文，就一普通方法
    类中定义方法非常灵活，可以直接定义，也可以指向类外的方法
魔法方法：
    __new__(cls, *args, **kwargs)：对象实例化第一个调用的方法，
        需要调用super().new(cls)来创建对象实例 并返回
    __del__(self) 对象的销毁器
    __getattribute__(self, name)：属性访问时触发。
        必须调用super().__getattribute__(name)来获取属性值 防止无限递归
    __setattr__(self, name, value)：属性赋值时触发。
        须使用super().__setattr__(name,value)来设置属性值 防止无限递归
    __eq__()：控制对象 == 判断的行为。
        默认继承object类的__eq__()方法，比较地址值
    __str__(self)：被str(), print(), format()隐式调用。
    __repr__(self)：被repr()，python交互式解释器直接输入对象，调试工具 隐式调用。
    顺序：__str__ => __repr__ => 默认内存地址格式
动态增删类的属性和方法
    通过 类名. 的形式可以动态的增加 类的 属性 和 方法
        增加类方法的函数需要使用装饰器@classmethod
        静态方法使用@staticmethod
    增加实例属性和方法：
        实例名.属性 = 值：当前实例增加实例属性
        实例名.方法 = 函数：当前实例增加实例方法
        类名.方法名 = types.MethodType(函数, 实例对象名)：指定实例增加实例方法
        类名.方法名 = 函数名：所有实例增加此方法
    删除属性和方法：
        del 类名.方法
            方法属于类，只能通过类名删除方法
        del 类名.属性
        delattr(类名, 属性名)
        delattr(实例对象名, 属性名)
        del 实例名.属性
__slots__ 变量：
    作用：限制实例属性的数量。只能定义允许的属性
    class 类名:
        __slots__ = [属性名1, 属性名2, ...]
    只能拥有 __slots__ 列表中定义的实例属性
"""
"""
面向对象的三大特征
封装：
    隐藏内部实现；
    保证数据安全
    降低耦合度
约定式封装：_attr
    没有强约束，仅是书面约定
    封装属性后，需要提供相应的 get set 方法来向外暴露接口，操作属性
    import *导入模块时，_attr 形式的 属性/方法 不会被导入
接口式封装：@property装饰器
    将 getter/setter 绑定到属性名上：
    示例：
    class Person:
        def __init__(self, name):
            # self.__name = name
            self.name = name # 这样书写也没问题，实际就是触发 name 的 setter 操作
        @property
        def name(self):
            return self.__name
        @name.setter
        def name(self, value):
            # 可以数据校验等操作
            self.__name = value
名称改写式封装：__attr
    python会将__attr 改写为 _类名__attr
    外部就不能通过 __attr 的形式来访问属性了，但依旧可以通过 _类名__attr 的形式访问修改属性
    作用：防止子类意外覆盖父类属性/方法
具体使用建议：
    简单属性（无校验、无逻辑、内部无关联）：直接公开
    类内使用的属性/方法：使用 _attr
    需要数据校验/日志/联动逻辑：使用 @property
    预防子类意外覆盖父类属性：使用 __attr
    核心原则：避免过度封装
继承：
    代码复用和功能扩展
单继承语法格式：
    class 类名(父类名):
        pass
    子类没有 __init__ 将继承使用父类的
    子类重写 __init__ 后，如果不手动调用 super().__init__() 父类的__init__，则父类__init__不触发。
多继承语法格式：
    class 类名(父类1, 父类2, ...):
        pass
重写父类的方法：
    调用父类实例方法的方式：
        super().实例方法名()：一般使用此方式
        父类名.实例方法名(self)：self传入当前实例对象
        同样可以调用类方法
        静态方法只能通过 父类名.静态方法名() 访问
        super()运作依赖上下文，但静态方法没有上下文，所以不能通过 super() 访问静态方法
方法解析顺序MRO
    如果多个父类有同名方法，子类调用时会按固定顺序查找，这个查找顺序就是方法解析顺序。
    MRO查找顺序：
        查找自身
        按继承父类的顺序，从左到右查找
        查找父类共同的父类，即祖先类
    示例：
    class A:
        pass
    class B(A):
        pass
    class C(A):
        pass
    class D(B, C):
        pass
    MRO查找顺序：[D, B, C, A, object]
查看方法解析顺序：D.__mro__
(<class '__main__.D'>, <class '__main__.B'>, <class '__main__.C'>, <class '__main__.A'>, <class 'object'>)
MRO解决了菱形继承问题。即祖先类A被调用两次的问题。
突破MRO，可以通过 类名.方法名() 的方式来调用指定类的方法，不按MRO顺序查找，少用慎用不用。

多态：
    同一个方法，不同的对象执行不同的方法
示例：
    class A:
        def pristr(self):
            print("A")
    class B:
        def pristr(self):
            print("B")
    def func(self):
        self.pristr()
    a = A()
    b = B()
    func(a)
    func(b)
"""
"""
文件操作：
文件的路径：
    相对路径：基于当前路径
    绝对路径：基于盘符
文件的分类：
    纯文本文件：
    二进制文件：
文件的打开和关闭：
地址：https://docs.python.org/zh-cn/3.13/builtins/functions.html#open
    open(file, mode='r', buffering=-1, encoding=None, errors=None, newline=None, closefd=True, opener=None)
    file: 文件地址
    mode: 打开模式
    buffering：可选的整数，用于设置缓冲策略。
        传入 0 来关闭缓冲（仅在二进制模式下允许），
        传入 1 来选择行缓冲（仅在文本模式下写入时可用），
        传一个整数 > 1 来表示固定大小的块缓冲区的字节大小。
    encoding：码或解码文件的编码格式名称
    errors：可选的字符串参数，用于指定如何处理编码和解码错误 —— 这不能在二进制模式下使用
    newline：决定如何解析来自流的换行符。它可以为 None, '', '\n', '\r' 和 '\r\n'
    mode 可选值：
        'r' 读取（默认）
        'w' 写入，并先截断新文件
        'x' 排他性创建，如果文件已存在则创建失败
        'a' 打开文件写入，文件不存在则创建，存在则追加到文件末尾
        'b' 二进制模式
        't' 文本模式（默认）
        '+' 打开用于更新（读写）
        默认模式为 'r' (打开文件用于读取文本，与 'rt' 同义)。 
        'w+' 和 'w+b' 模式将打开文件并清空内容。
        而 'r+' 和 'r+b' 模式将打开文件但不清空内容。
关闭文件：
    f.close()
文件读写操作：
    mode='w' 覆盖写
    mode='a' 追加写
读文件：
    f.read([size]) 读取文件所有内容
    f.readline() 读取一行
    f.readlines() 读取所有行并返回列表 
复制大文件：
使用python的shutil模块
查询地址：https://docs.python.org/zh-cn/3.13/library/shutil.html
    shutil.copy(src, dst) 复制文件内容和文件权限
    shutil.copy2(src, dst) 复制文件内容、权限、元数据
    shutil.copyfileobj(fsrc, fdst[, length])
        将 文件型对象 fsrc 的内容拷贝到文件型对象 fdst。如果给出了整数值 length，即为缓冲区大小。
    copy 和 copy2 底层依赖 copyfileobj 实现文件内容的复制
    复制目录：
        shutil.copytree(src, dst)
with open("test.txt", "w", encoding="utf-8") as f:
    f.seek(offset[,from]) 移动偏移量     
    f.tell() 获取当前偏移量
    f.truncate([size]) 截断文件
    f.writelines(seq) 将序列中的字符串写入文件
    f.readable() 判断文件是否可读
    f.writeable() 判断文件是否可写
    f.seekable() 判断文件是否可随机访问

os.rename(old, new) 重命名文件
os.remove(file) 删除文件
os.mkdir(dir) 创建目录，不支持递归创建
os.makedirs(dir) 递归创建目录
os.getcwd() 获取当前路径
os.chdir(dir) 进入指定目录
os.listdir(dir) 获取目录下文件和目录列表
os.walk(dir) 递归遍历目录
os.rmdir(dir) 删除空目录
os.removedirs(dir) 递归删除空目录
参考文档：https://docs.python.org/zh-cn/3.13/library/os.path.html#module-os.path
os.path.abspath(path) 将相对路径转换成绝对路径
os.path.basename(path) 获取路径中的文件名部分 


文件操作
常用函数列表：
file.seek() 移动偏移量并返回新的绝对位置（偏移量就是文件光标指示的位置）
file.tell() 获取当前偏移量
file.getcwd() 获取当前路径

os.listdir(dir) 获取目录下文件和目录列表
os.walk(dir) 递归遍历目录
os.path.join(*paths) 路径拼接
os.path.exists(path) 判断路径是否存在
os.path.isfile(path) 判断路径是否为文件
os.path.isdir(path) 判断路径是否为目录
os.path.getsize(path) 获取文件大小，单位为字节


错误和异常
异常处理：
    try:
        可能异常的代码块
    except 错误类型:
        语句
    except (错误类型1, 错误类型2, ...):
        语句
    except: # 匹配所有异常
        语句
    else:
        异常没发生执行
    finally:
        无论异常，一定会执行的语句

抛出异常：
    raise 错误类型(错误信息)
    断言：
        assert 条件, 错误信息
        条件为 False，触发错误
with 语句：
    try except finally 的简写
    执行原理：
        调用 __enter__ 方法，有返回值供with代码中使用
        调用 __exit__ 方法，执行资源释放或清理工作
自定义异常：
    class 自定义错误类型(Exception):
        pass

模块和包
导入模块：
    import 模块名 [as 别名]
    from 模块名 import 资源名或资源列表
    from 模块名 import * 
        不能导入模块中以下划线开头的资源
        使用__all__ = [...] 可以指定导入的资源
__name__ 判断是否为主模块
    主模块：__name__ == "__main__"
    非主模块：__name__ == "模块名" 
    
查看模块搜索顺序：
    sys.path
    自定义搜索路径，将指定路径插入到搜索路径中
        sys.path.insert(idx, "路径")
    
dir()
    列出 对象/模块 定义的名称列表
    dir(对象名) dir(模块名) dir()->当前模块 
包：
    包是一个目录，包含多个有联系的模块。
    包下必须有一个 __init__.py 文件
    需要在 __init__ 文件中导入模块，以供外部导入
    示例：from . import 模块名  --> . 表示当前目录
    __all__ = 模块列表:
        指定 (from 模块名 import *) 可导入的模块
    导入包和模块的方式：
        imprt 包名
        import 包名.模块名
        from 包名 import 模块名
        from 包名.模块名 import 模块资源
        from 包名 import *  --> 导入包中的所有到处的模块或__all__指定的所有模块

标准库：
datetime模块
    文档地址：https://docs.python.org/zh-cn/3.13/library/datetime.html#datetime-objects
常用方法：
    datetime.today() 返回表示当前地方时的 date 和 time，不带参数等价于 now()
    datetime.now(tz=None) 返回当前日期和时间
    datetime.fromtimestamp(timestamp, tz=None) 返回 POSIX 时间戳对应的本地日期和时间
        timestamp: 时间戳
    datetime.strptime(date_string, format) 返回一个对应于 date_string，根据 format 进行解析得到的 datetime 对象。
datetime的类属性：
    year 年份
    month 月份
    day 日
    hour 小时
    minute 分钟
    second 秒
    microsecond 微秒 取值范围是 range(1000000)

string 模块
    文档地址：https://docs.python.org/zh-cn/3.13/library/string.html#module-string
常用方法：
    string.ascii_lowercase 所有小写字母
    string.ascii_uppercase 所有大写字母
    string.ascii_letters 所有大小写字母
    string.digits 所有数字
    string.punctuation 所有标点符号
    string.whitespace 所有空白字符

random 模块
    文档地址：https://docs.python.org/zh-cn/3.13/library/random.html#module-random
常用方法：
    random.random() 返回一个 [0.0, 1.0) 区间的随机浮点数
    random.uniform(a, b) 随机返回 a 和 b 之间的一个浮点数
    random.randint(a, b) 随机返回 a 和 b 之间的一个整数
    random.choice(seq) 随机返回 seq 中的一个元素
    random.choices(seq, weights=None, *, cum_weights=None, k=1) 随机返回 seq 中的 k 个元素
    random.randrange(start, stop[, step]) 随机返回 start 和 stop 之间的一个整数
    random.shuffle(seq) 随机打乱 seq 中的元素
    random.sample(population, k) 随机返回 population 中 k 个不重复的元素
    
math 模块 -- 数学函数
    文档地址：https://docs.python.org/zh-cn/3.13/library/math.html#module-math
    
collections 高级数据结构
    defaultdict：带默认值的字典
        创建一个字典，字典的 key 不存在时，返回默认值
        创建时，指定默认值的类型
        dt = defaultdict(int)
        print(dt["a"]) # 0
    Counter 计数器
        创建一个计数器，统计元素出现的次数
    核心方法：
        Counter(iterable)：初始化计数器
        most_common(n=None)：返回出现次数最多的前 n 个元素
        update(iterable)：更新计数器
        elements()：返回元素列表

第三方库：
    pip
    uv
打包自己的库
    使用 steuptools 库，帮助打包
    在包外创建 setup.py 文件 
        def package1():
            setup(
                name="atguigu_graphic", # 打包后的包名称，必须唯一
                version="0.1.0",        # 版本说明
                packages=["mygraphic"],  # 手动指定第一个包的目录
                python_requires=">=3.7", # python版本要求
            )
        if __name__ == "__main__":
            # 执行打包
            package1()
    如果有多个子包：
        setup(
            name="atguigu",  # 打包后的包名称，必须唯一
            version="0.1.0", # 版本号
            packages=find_packages(),  # 自动识别主包下的所有子包
            python_requires=">=3.7", # 指定python版本
        )
        
    开始打包：
        构建build：python setup.py build
            需要在 setup 文件目录下执行命令
        sdist构建压缩包：python setup.py sdist
        安装打包好的库：
            pip install dist/包名.tar.gz
            以构建的压缩包安装
"""
"""
Python高级语法
深拷贝浅拷贝
    对于没有嵌套可变容器的容器而言，浅拷贝够用
    嵌套了可变容器的容器，需使用深拷贝
闭包：
    构建闭包的条件：
        函数内定义函数
        内部函数使用外部函数变量
        外部函数返回内部函数
命名空间：
    内置命名空间：解释器全局唯一
    全局命名空间：模块
    局部命名空间：函数
四大作用域：
    内置作用域
    全局作用域
    嵌套作用域
    局部作用域
global 关键字：
    global var
    在局部/嵌套作用域中使用global声明全局变量，可以修改全局变量
    针对不可变类型
nonlocal 关键字：
    nonlocal var
    在嵌套作用域下的局部作用域中使用 nonlocal 声明局部变量，可以修改局部变量
迭代器 iterator
    特点：
        惰性求值
        一次消费
        单向不可逆
        存储当前元素和当前状态
    迭代器协议：
        要实现迭代器，需要实现 __iter__() 和 __next__() 方法
    class MyIterator:
        def __init__(self):
            self.lst = [1, 2, 3, 4, 5]
            self.index = 0
        def __iter__(self):
            return self
        def __next__(self):
            if self.index >= len(self.lst):
                raise StopIteration # 停止迭代器
            val = self.lst[self.index]
            self.index += 1
            return val
生成器 generate：
    迭代器的语法糖，简写版
    创建生成器：
        def my_generator():
            yield 1
            yield 2
            yield 3
        mg = my_generator()
        print(next(mg)) # 使用 next() 获取下一个值
    使用 send() 向生成器发送值
        def my_generator():
            while True:
                val = yield
                print(val)
        mg = my_generator()
        next() # 先执行一次 yield
        send(1) # 再发送值，被 val 接收
    send(None) 等同于 next()
装饰器：
    在不改变原方法的基础上，增强其功能
    定义装饰器：
        def my_zsq(func):
            def wrapper(*args, **wkargs):
                # 执行额外逻辑，增强方法
                res = func(*args, **wkargs)
                # 执行额外逻辑，增强方法
                return res
            return wrapper
    使用装饰器：
        @my_zsq
        def my_func():
            pass
    多层装饰器：
        多个装饰器同时使用。装饰顺序 由内向外，执行顺序 由外向内
        @zsq1
        @zsq2
        @zsq3
        def my_func():
            pass
        装饰顺序：zsq3 -> zsq2 -> zsq1
        执行顺序：zsq1 -> zsq2 -> zsq3
    带参数的装饰器：
        定义：
            def my_zsq(参数列表):
                def inner(func):
                    def wrapper(*args, **wkargs):
                        # 执行额外逻辑，增强方法
                        res = func(*args, **wkargs)
                        # 执行额外逻辑，增强方法
                        return res
                    return wrapper
             return inner
    类装饰器：
        定义：
            class MyZsq:
                def __init__(self, func):
                    self.func = func
                def __call__(self, *args, **wkargs):
                    # 执行额外逻辑，增强方法
                    res = self.func(*args, **wkargs)
                    # 执行额外逻辑，增强方法
                    return res
        使用：
            @MyZsq
            def my_func():
                pass
"""
"""
进程和线程
并行：多CPU同时执行多个任务
并发：单CPU执行多个任务，但是交替执行
同步：多任务排队阻塞执行
异步：多任务同时执行，互不影响，不排队阻塞
进程：
    什么是进程： 
        操作系统中正在运行的程序或如软件是一个进程
        是操作系统进行资源分配的基本单位
        每个进程都有自己独立的内存空间
        进程崩溃后，不会影响其他进程
创建进程的方式：
    Process类创建
        from multiprocessing import Process
        Process(group=None, target=None, name=None, args=(), kwargs={}, *, daemon=None)
        name：进程的名字
        target：进程执行的函数
        args，kwargs 传递给函数的参数
        daemon：进程是否是守护进程
    继承Process类
        子类需要实现 run 方法
        通过实例化类 调用 start 方法来启动进程
    进程池：
        创建由进程池管理的可复用的进程。
        multiprocessing.Pool([processes[,initializer[,initargs[,maxtasksperchild[,context]]]]])
            processes：进程池中进程的数量，默认为CPU核心数
            initializer：进程启动时默认调用的初始化函数
            maxtasksperchild：进程池中进程执行任务数达到此值后，会自动重启进程
            context：进程池使用的上下文
        map(func, args) 批量提交任务给进程池
            任务结束前，阻塞主进程，返回结果列表
        apply(func[, args[, kwds]]) 同步调用 func
            返回结果前，阻塞主进程，单个任务返回值
        apply_async(func[, args[, kwds[, callback[, error_callback]]]]) 异步调用 func
            返回 AsyncResult 对象，通过 get() 或 callback 获取结果
        close()
            停止接受新的任务，但是会等待所有执行中任务执行完毕
        terminate()
            停止所有任务，并杀死所有进程，不等待执行中任务完成
        join() 
            阻塞主进程，等待所有任务执行完毕，使用前需 close/terminate 停止线程池
守护进程：
    守护主进程，挡住进程结束后，守护进程亦会结束。
进程锁：
    Lock
进程间通信：
    进程间数据不共享
    Queue 通信
        先进先出，单向通信，只能接收或发送
        方法：
            qsize()队列长度、empty()队列是否为空、full()队列是否已满、队列是动态的，这些数据只代表某一时刻的状态
            get()获取队列数据、put()向队列中添加数据、
            get_nowait()获取队列数据，队列为空则抛出异常、put_nowait()向队列中添加数据，队列已满则抛出异常
    进程池使用 Manager().Queue 队列
        进程池的专属队列
    Pipe 双向通信
        方法：
            send()向管道中发送数据、recv()接收管道数据
            可以同时发送、接收 数据

线程：
什么是线程：
    线程是处理器任务调度和执行的基本单位
    一个进程至少有一个线程
    同一进程下的多个线程之间共享数据
创建线程：
    threding.Thread(group=None, target=None, name=None, args=(), kwargs={}, *, daemon=None):
        target：线程执行的函数
        name：线程的名字
        args：传递给函数的参数
        kwargs：传递给函数的参数
        daemon：线程是否是守护线程
    继承Thread类
        重写 run 方法
    线程池：
        concurrent.futures.ThreadPoolExecutor(max_workers=None, 
        thread_name_prefix="", 
        initializer=None, initargs=())
            max_workers：线程池中线程的数量，默认CPU核心
            thread_name_prefix：线程名字的前缀
            initializer：线程启动时默认调起的初始化函数
            initargs：初始化函数的参数
        线程池常用方法：
            submit(func, *args, **kwargs) 返回 Future 对象
                通过 Future.result() 获取结果
            map(func, *iterables, timeout=None, chunksize=1) 批量提交任务给线程池
            
            shutdown(wait=True, cancel_futures=False) 停止线程池，等待所有任务完成
                wait：是否等待所有任务完成
                cancel_futures：是否取消尚未开始的任务
    线程锁：
        threading.Lock()
            lock.acquire() 获取锁
            lock.release() 释放锁

使用线程：IO密集型任务
使用进程：CPU密集型任务

正则表达式
re模块
    文档地址：https://docs.python.org/zh-cn/3.13/library/re.html#module-re
re.search(pattern, string, flags) 
"""
# class 类名(object)