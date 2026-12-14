# Python 生成器详解

## 1. 什么是生成器

生成器（Generator）是 Python 中一种**惰性求值**的迭代器实现方式。它不会一次性把所有结果计算并存入内存，而是每次被请求时产生一个值，产生后暂停，下次请求时从暂停处继续执行。

生成器通常有两种形式：

1. **生成器函数**：函数体内包含 `yield` 关键字。
2. **生成器表达式**：类似列表推导式，但使用圆括号。

```python
def gen():
    yield 1
    yield 2
    yield 3

g = gen()
print(type(g))      # <class 'generator'>
print(next(g))      # 1
print(next(g))      # 2
print(next(g))      # 3
```

生成器表达式：

```python
g = (x * x for x in range(5))
print(next(g))      # 0
print(list(g))      # [1, 4, 9, 16]
```

---

## 2. 生成器的核心作用

### 2.1 惰性求值，节省内存

生成器不会一次性构造完整结果集，而是按需产生元素。适合处理大数据、文件流、数据库查询结果等。

```python
def read_large_file(path):
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            yield line.strip()

for line in read_large_file("big.txt"):
    print(line)
```

相比 `f.readlines()`，生成器不会一次性把整个文件读入内存。

### 2.2 支持无限序列

生成器可以表示无限序列，因为只在需要时计算下一个值。

```python
def natural_numbers():
    n = 1
    while True:
        yield n
        n += 1

nums = natural_numbers()
print(next(nums))  # 1
print(next(nums))  # 2
```

### 2.3 保存执行状态

生成器函数在 `yield` 处暂停，并保留局部变量、执行位置、异常状态等信息。下次 `next()` 时从暂停处继续。

```python
def counter():
    count = 0
    while True:
        yield count
        count += 1

c = counter()
print(next(c))  # 0
print(next(c))  # 1
print(next(c))  # 2
```

### 2.4 构建数据处理流水线

多个生成器可以串联，形成惰性数据管道。

```python
def numbers():
    for i in range(10):
        yield i

def square(it):
    for x in it:
        yield x * x

def even(it):
    for x in it:
        if x % 2 == 0:
            yield x

pipeline = even(square(numbers()))
print(list(pipeline))  # [0, 4, 16, 36, 64]
```

### 2.5 简化迭代器实现

如果自己实现迭代器，需要定义 `__iter__()` 和 `__next__()`，并手动维护状态。生成器自动完成这些工作。

```python
class MyIter:
    def __init__(self):
        self.n = 0

    def __iter__(self):
        return self

    def __next__(self):
        if self.n >= 3:
            raise StopIteration
        self.n += 1
        return self.n

def my_gen():
    yield 1
    yield 2
    yield 3
```

生成器写法更简洁。

### 2.6 支持协程式交互

生成器不仅是“生产者”，还可以通过 `send()` 接收外部值，通过 `throw()` 注入异常，通过 `close()` 关闭。

```python
def echo():
    while True:
        received = yield
        print("收到:", received)

g = echo()
next(g)          # 预激活到第一个 yield
g.send("hello")  # 收到: hello
g.send("world")  # 收到: world
g.close()
```

---

## 3. 生成器函数与普通函数的区别

| 对比项 | 普通函数 | 生成器函数 |
|---|---|---|
| 是否包含 `yield` | 否 | 是 |
| 调用结果 | 直接返回值 | 返回生成器对象 |
| 执行方式 | 调用时执行完 | 每次 `next()` 执行到下一个 `yield` |
| 内存占用 | 取决于返回对象 | 通常只保留当前状态 |
| 是否可多次迭代 | 返回值可复用 | 生成器对象通常只能迭代一次 |
| 异常结束 | `return` 返回 | 正常结束抛出 `StopIteration` |

示例：

```python
def normal():
    return [1, 2, 3]

def generator():
    yield 1
    yield 2
    yield 3

print(normal())     # [1, 2, 3]
print(generator())  # <generator object generator at ...>
```

---

## 4. 生成器的执行机制

### 4.1 `yield` 的工作过程

```python
def demo():
    print("开始")
    x = yield 1
    print("收到:", x)
    y = yield 2
    print("收到:", y)
    return "结束"

g = demo()
print(next(g))        # 开始 -> 1
print(g.send("A"))    # 收到: A -> 2
try:
    g.send("B")
except StopIteration as e:
    print("返回值:", e.value)  # 返回值: 结束
```

关键点：

- `yield` 会暂停函数并返回一个值。
- `next(g)` 等价于 `g.send(None)`。
- `send(value)` 会把值赋给当前暂停的 `yield` 表达式。
- 生成器函数 `return value` 会结束生成器，并将 `value` 放入 `StopIteration.value`。

### 4.2 生成器的生命周期

1. 调用生成器函数，**不会执行函数体**，只创建生成器对象。
2. 第一次 `next()` 或 `send(None)` 开始执行，直到第一个 `yield`。
3. 后续每次 `next()` 从上次暂停处继续。
4. 函数执行完或遇到 `return`，抛出 `StopIteration`。
5. 可通过 `close()` 主动关闭，触发 `GeneratorExit`。

```python
def gen():
    try:
        yield 1
        yield 2
    finally:
        print("清理资源")

g = gen()
print(next(g))  # 1
g.close()       # 清理资源
```

---

## 5. 生成器表达式

生成器表达式语法：

```python
(expr for item in iterable if condition)
```

示例：

```python
g = (x * 2 for x in range(10) if x % 2 == 0)
print(list(g))  # [0, 4, 8, 12, 16]
```

与列表推导式对比：

```python
lst = [x * 2 for x in range(10)]  # 立即生成完整列表
gen = (x * 2 for x in range(10))  # 惰性生成
```

特点：

- 更省内存。
- 只能迭代一次。
- 适合直接传给 `sum()`、`max()`、`min()`、`any()`、`all()` 等函数。

```python
total = sum(x * x for x in range(1000000))
```

---

## 6. `yield from`

`yield from` 用于把迭代任务委托给另一个可迭代对象或生成器。

```python
def inner():
    yield 1
    yield 2

def outer():
    yield from inner()
    yield 3

print(list(outer()))  # [1, 2, 3]
```

作用：

1. 简化嵌套生成器写法。
2. 自动转发 `send()`、`throw()`、`close()`。
3. 可以获取子生成器的返回值。

```python
def inner():
    yield 1
    return "inner-result"

def outer():
    result = yield from inner()
    print("子生成器返回:", result)

g = outer()
print(next(g))  # 1
try:
    next(g)
except StopIteration:
    pass
# 输出：子生成器返回: inner-result
```

---

## 7. 生成器与迭代器、可迭代对象的关系

- **可迭代对象**：实现 `__iter__()`，可被 `for` 遍历，如 list、tuple、dict、生成器。
- **迭代器**：实现 `__iter__()` 和 `__next__()`，能逐个返回值。
- **生成器**：一种特殊的迭代器，由生成器函数或生成器表达式创建。

```python
g = (x for x in range(3))
print(iter(g) is g)  # True
```

生成器对象本身就是迭代器，`iter(g)` 返回自身。

---

## 8. 生成器的优点

### 8.1 内存效率高

按需计算，避免构建大型中间列表。

```python
# 不推荐：大列表
data = [i * i for i in range(10_000_000)]

# 推荐：生成器
data = (i * i for i in range(10_000_000))
```

### 8.2 延迟计算

只有在真正需要结果时才执行，适合副作用较大或耗时的计算。

### 8.3 代码简洁

用简单函数表达复杂迭代逻辑，如树遍历、分页读取、状态机。

### 8.4 支持无限或超大序列

不会因序列无限而内存爆炸。

### 8.5 天然适合流式处理

文件行读取、网络流、日志处理、ETL 管道等。

---

## 9. 生成器的限制与注意事项

### 9.1 只能迭代一次

生成器对象遍历完后不能自动重置。

```python
g = (x for x in range(3))
print(list(g))  # [0, 1, 2]
print(list(g))  # []
```

如果需要多次遍历，应重新创建生成器，或转换为列表。

### 9.2 惰性求值会延迟副作用

```python
def gen():
    print("开始计算")
    yield 1

g = gen()       # 此时不会打印
next(g)         # 此时才打印“开始计算”
```

### 9.3 不适合随机访问

生成器只能顺序前进，不能索引、切片、回退。

```python
g = (x for x in range(10))
# g[3]  # TypeError
```

### 9.4 调试相对困难

生成器执行被暂停和恢复，栈信息、调用过程可能不如普通函数直观。

### 9.5 性能不一定总是更快

生成器节省内存，但逐元素 `yield` 有额外开销。小数据、CPU 密集、需要多次访问时，列表可能更快。

### 9.6 异常与资源清理

生成器中的 `finally` 和 `with` 应正确处理资源释放。提前 `close()` 或垃圾回收会触发清理逻辑。

```python
def safe_gen(path):
    with open(path, encoding="utf-8") as f:
        for line in f:
            yield line

g = safe_gen("data.txt")
print(next(g))
g.close()  # 关闭生成器，with 会退出并关闭文件
```

### 9.7 不是线程安全的

生成器状态是共享的，多线程同时推进同一生成器需要额外同步。

---

## 10. 常见应用场景

### 10.1 大文件逐行处理

```python
def lines(path):
    with open(path, encoding="utf-8") as f:
        for line in f:
            yield line.rstrip("\n")
```

### 10.2 分页读取数据

```python
def paginate(fetch_page, page_size=100):
    page = 1
    while True:
        items = fetch_page(page, page_size)
        if not items:
            break
        yield from items
        page += 1
```

### 10.3 无限序列

```python
def fibonacci():
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b
```

### 10.4 树结构遍历

```python
def walk(node):
    yield node
    for child in node.get("children", []):
        yield from walk(child)
```

### 10.5 数据过滤与转换管道

```python
def read_data():
    for i in range(100):
        yield i

def filter_even(it):
    for x in it:
        if x % 2 == 0:
            yield x

def square(it):
    for x in it:
        yield x * x

result = square(filter_even(read_data()))
print(sum(result))
```

### 10.6 协程与状态机

现代异步编程通常使用 `async def` 和 `await`，但生成器的 `send()` 机制仍是理解协程、状态机、管道编程的重要基础。

```python
def state_machine():
    state = "start"
    while True:
        command = yield state
        if command == "go":
            state = "running"
        elif command == "stop":
            state = "stopped"
```

---

## 11. 生成器方法总结

| 方法/操作 | 作用 |
|---|---|
| `next(g)` | 获取下一个值，结束后抛 `StopIteration` |
| `g.send(value)` | 向暂停的 `yield` 表达式发送值 |
| `g.throw(exc)` | 在暂停处注入异常 |
| `g.close()` | 关闭生成器，触发 `GeneratorExit` |
| `yield from iterable` | 委托给子迭代器/子生成器 |
| `for x in g` | 自动迭代直到结束 |
| `list(g)` | 消耗生成器并生成列表 |

示例：

```python
def g():
    try:
        x = yield 1
        print("x =", x)
        yield 2
    except ValueError as e:
        print("捕获异常:", e)
    finally:
        print("结束清理")

gen = g()
print(next(gen))          # 1
print(gen.send(100))      # x = 100 -> 2
gen.throw(ValueError("boom"))
```

---

## 12. 生成器与列表的选择建议

| 场景 | 建议 |
|---|---|
| 数据量很大 | 优先生成器 |
| 只需遍历一次 | 优先生成器 |
| 需要无限序列 | 必须生成器 |
| 流式处理文件/网络 | 优先生成器 |
| 需要索引、切片、随机访问 | 使用列表 |
| 需要多次遍历 | 使用列表或重新创建生成器 |
| 小数据、性能敏感 | 实测后选择，列表可能更快 |
| 需要立即得到完整结果 | 使用列表 |

---

## 13. 总结

生成器的核心价值是：

1. **惰性计算**：用到才计算。
2. **节省内存**：不一次性构造完整结果。
3. **保存状态**：在 `yield` 处暂停和恢复。
4. **表达迭代逻辑简洁**：自动实现迭代器协议。
5. **支持无限序列和流式管道**。
6. **支持 `send()`、`throw()`、`close()`、`yield from` 等高级交互**。

使用生成器时要记住：

- 生成器通常**只能迭代一次**。
- 惰性求值会**延迟副作用和异常**。
- 不适合随机访问。
- 小数据或需要多次遍历时，列表可能更合适。
- 注意资源清理，必要时使用 `with`、`finally` 或 `close()`。

一句话概括：**生成器是用“暂停/恢复”的方式按需生产数据的迭代器，特别适合大数据流、无限序列和惰性处理管道。**