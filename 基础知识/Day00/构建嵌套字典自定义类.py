"""
@Author: 匿名用户
@Date: 2026/12/17 15:25
@Desc: 构建嵌套字典自定义类
维护的数据结构
{
    "id": { "id": id, .... }
}
其中 id 作为主键存在
访问时，外部将其当作嵌套字典的列表正常访问
行为描述：
    当使用索引访问时：与列表相似
    使用切片访问时：表现与列表相似
    当使用键访问时：匹配字典中键对应的值。没有值返回None，有返回集合
"""
import warnings


class NestedDict:
    def __init__(self):
        self.data: dict[str, dict] = {}

    def __len__(self):
        return len(self.data)
    def __repr__(self):
        return "\n".join(map(lambda x: str(x), self.data.values()))
    def __getitem__(self, item):
        if isinstance(item, str): # 匹配键
            return self.fetch_by_key(item)
        return list(self.data.values())[item]

    def fetch_by_key(self, key):
        if len(self.data) == 0:
            return None
        if key == "id":
            return list(self.data.keys())
        try:
            vals_set = set(map(lambda x: x[key], self.data.values()))
            vals_set.discard(None)
        except KeyError:
            warnings.warn(f"键 {key} 不存在")
            return None
        return vals_set
d1 = {
    "1": { "id": 1, "name": "张三" },
    "2": { "id": 2, "name": "李四" },
    "3": { "id": 3, "name": "王五" },
    "4": { "id": 4, "name": "王五" }
}
# print('\n'.join(map(lambda x: str(x), d1.values())))
# print(list(d1.values()))
values = set(map(lambda x: x.get("name"), d1.values()))
values.discard(None)
print(values)
# set().discard(None)