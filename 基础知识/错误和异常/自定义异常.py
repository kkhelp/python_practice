"""
@Author: 匿名用户
@Date: 2026/12/11 17:01
@Desc: 自定义异常

创建异常类 继承 其它异常类
"""
class IdError(TypeError):
    pass

book_id = 0
if not isinstance(book_id, str):
    raise IdError("id 必须是字符串")
