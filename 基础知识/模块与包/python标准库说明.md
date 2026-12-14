以下是 Python 标准库中主要模块的完整梳理，按功能领域分类。标准库数量庞大（通常超过 200 个模块与包），这里覆盖了**日常开发与面试中最核心、最常被提及的模块**，并标注了部分已在较新版本中移除或弃用的模块，避免误用。

> 依据：Python 官方文档“标准库”总览与模块索引，并结合中文社区整理的 200+ 模块清单。

---

## 📝 文本处理

| 模块 | 作用 |
|---|---|
| `string` | 通用字符串常量与模板操作 |
| `re` | 正则表达式匹配、搜索与替换 |
| `difflib` | 计算序列（尤其是文本）差异，生成差异化报告 |
| `textwrap` | 文本自动换行与填充 |
| `unicodedata` | 访问 Unicode 字符数据库（类别、名称、规范化等） |
| `stringprep` | 互联网字符串预处理（RFC 3454） |
| `readline` | GNU readline 接口，用于交互式行编辑（类 Unix） |
| `rlcompleter` | 为 readline 提供 Python 标识符补全 |


## 🔢 二进制数据与编解码

| 模块 | 作用 |
|---|---|
| `struct` | 在 Python 值与 C 风格二进制打包数据之间转换 |
| `codecs` | 编解码器注册表与基类，统一管理文本编码 |
| `base64` | Base16 / Base32 / Base64 / Base85 编码 |
| `binascii` | 二进制与 ASCII 编码二进制表示之间的底层转换 |
| `quopri` | MIME quoted-printable 数据的编码与解码 |


## 📅 数据类型与容器

| 模块 | 作用 |
|---|---|
| `datetime` | 日期、时间、时间间隔与日期运算 |
| `zoneinfo` | IANA 时区支持（Python 3.9+） |
| `calendar` | 通用日历相关函数（月份、闰年等） |
| `collections` | 专用容器类型：`deque`、`Counter`、`OrderedDict`、`namedtuple` 等 |
| `collections.abc` | 容器的抽象基类，用于类型检查与自定义容器 |
| `heapq` | 堆队列算法（优先队列） |
| `bisect` | 有序数组的二分查找与插入 |
| `array` | 高效的同类型数值数组（比 `list` 更省内存） |
| `weakref` | 弱引用，用于缓存与避免循环引用 |
| `types` | 动态类型创建与内置类型名称的访问 |
| `copy` | 浅拷贝（`copy.copy`）与深拷贝（`copy.deepcopy`） |
| `pprint` | 数据美化输出（Pretty Print） |
| `reprlib` | 替代内置 `repr()` 的可控长度实现 |
| `enum` | 枚举类型支持 |
| `graphlib` | 操作类似图的结构（拓扑排序等，Python 3.9+） |


## 🧮 数字与数学

| 模块 | 作用 |
|---|---|
| `numbers` | 数字抽象基类（`Integral`、`Real`、`Complex` 等） |
| `math` | 浮点数学函数（三角函数、对数、取整等） |
| `cmath` | 复数专用的数学函数 |
| `decimal` | 十进制定点与浮点算术，适合财务计算 |
| `fractions` | 有理数（分数）运算 |
| `random` | 生成伪随机数与随机选择 |
| `statistics` | 数学统计函数（均值、中位数、方差、标准差等） |


## 🔗 函数式编程与迭代工具

| 模块 | 作用 |
|---|---|
| `itertools` | 为高效循环创建迭代器（排列、组合、无限迭代等） |
| `functools` | 高阶函数与可调用对象操作（`partial`、`lru_cache`、`reduce` 等） |
| `operator` | 标准运算符对应的函数形式，便于与 `map`/`reduce` 配合 |


## 📁 文件、目录与操作系统

| 模块 | 作用 |
|---|---|
| `os` | 多种操作系统接口（文件、进程、环境变量） |
| `pathlib` | 面向对象的文件系统路径操作 |
| `os.path` | 常用路径操作（拼接、拆分、判断存在等） |
| `shutil` | 高层级文件操作（复制、移动、删除目录树） |
| `tempfile` | 生成临时文件与目录 |
| `glob` | Unix 风格的路径名模式扩展（`*.py` 等） |
| `fnmatch` | Unix 文件名模式匹配 |
| `filecmp` | 文件与目录比较 |
| `stat` | 解释 `os.stat()` 返回的结果 |
| `fileinput` | 迭代来自多个输入流的行 |
| `linecache` | 随机访问文本行（调试时读取源码行） |


## 💾 数据持久化与数据库

| 模块 | 作用 |
|---|---|
| `pickle` | Python 对象序列化与反序列化 |
| `copyreg` | 为 `pickle` 注册自定义序列化支持函数 |
| `shelve` | 基于 `pickle` 的简单对象持久化（键值存储） |
| `marshal` | Python 内部对象序列化（不保证跨版本兼容） |
| `dbm` | Unix “数据库”接口（简单的键值数据库） |
| `sqlite3` | SQLite 数据库的 DB-API 2.0 接口 |


## 📦 数据压缩与归档

| 模块 | 作用 |
|---|---|
| `zlib` | 与 gzip 兼容的底层压缩 |
| `gzip` | 对 gzip 文件的支持 |
| `bz2` | 对 bzip2 压缩算法的支持 |
| `lzma` | 使用 LZMA 算法的压缩（`.xz` 文件） |
| `zipfile` | 操作 ZIP 归档文件 |
| `tarfile` | 读写 tar 归档文件 |


## 📄 文件格式解析

| 模块 | 作用 |
|---|---|
| `csv` | 读写 CSV（逗号分隔值）文件 |
| `configparser` | 解析 INI 风格配置文件 |
| `tomllib` | 解析 TOML 文件（Python 3.11+，只读） |
| `netrc` | 解析 `.netrc` 认证文件 |
| `plistlib` | 生成与解析 Apple `.plist` 文件 |


## 🔐 加密与安全

| 模块 | 作用 |
|---|---|
| `hashlib` | 安全哈希与消息摘要（MD5、SHA 系列等） |
| `hmac` | 用于消息认证的密钥哈希 |
| `secrets` | 生成密码学安全的随机数（适合令牌、密码） |


## ⚙️ 并发与并行

| 模块 | 作用 |
|---|---|
| `threading` | 基于线程的并行 |
| `multiprocessing` | 基于进程的并行，绕过 GIL 限制 |
| `concurrent.futures` | 高层级并行任务启动（线程池/进程池统一接口） |
| `subprocess` | 启动与管理子进程 |
| `sched` | 通用事件调度器 |
| `queue` | 同步队列类，用于线程间安全通信 |
| `contextvars` | 上下文变量，支持异步代码中的“上下文局部”状态 |
| `_thread` | 低层级多线程 API（`threading` 的底层基础） |


## 🌐 网络与进程间通信

| 模块 | 作用 |
|---|---|
| `asyncio` | 异步 I/O 框架（协程、事件循环） |
| `socket` | 低层级网络接口（TCP/UDP 套接字） |
| `ssl` | 为 socket 提供 TLS/SSL 加密包装 |
| `select` / `selectors` | I/O 多路复用（等待多个 I/O 就绪） |
| `signal` | 设置异步事件（信号）处理器 |
| `mmap` | 内存映射文件支持 |
| `socketserver` | 网络服务器框架，简化 TCP/UDP 服务器编写 |


## 📧 互联网数据处理与协议

| 模块 | 作用 |
|---|---|
| `email` | 电子邮件与 MIME 消息的构建、解析与处理 |
| `json` | JSON 编码与解码 |
| `base64` / `binascii` | 网络传输中二进制数据的文本编码（见“二进制数据”） |
| `mimetypes` | 将文件名映射到 MIME 类型 |
| `mailbox` | 操作多种格式的邮箱文件 |
| `urllib`（含 `urllib.request`、`urllib.parse` 等） | URL 处理与 HTTP 请求的基础工具集 |
| `http`（`http.client`、`http.server`） | HTTP 协议客户端与简单服务器 |
| `uuid` | 生成 RFC 4122 通用唯一标识符（UUID） |
| `ipaddress` | IPv4 / IPv6 地址操作与校验 |
| `ftplib` / `poplib` / `imaplib` / `smtplib` | FTP / POP3 / IMAP4 / SMTP 协议客户端 |


## 🏗️ 结构化标记处理（HTML / XML）

| 模块 | 作用 |
|---|---|
| `html` / `html.parser` | HTML 支持与简单 HTML/XHTML 解析器 |
| `xml.etree.ElementTree` | 轻量级 XML 树形 API（最常用） |
| `xml.dom` | 文档对象模型（DOM）API |
| `xml.sax` | SAX 流式 XML 解析 |


## 🛠️ 开发工具、调试与测试

| 模块 | 作用 |
|---|---|
| `pydoc` | 文档生成器与在线帮助系统 |
| `doctest` | 从文档字符串中的示例提取测试 |
| `unittest` / `unittest.mock` | 单元测试框架与模拟对象库 |
| `venv` | 虚拟环境创建 |
| `pdb` | Python 交互式调试器 |
| `timeit` | 小段代码执行时间的精确测量 |
| `trace` | Python 执行状态追踪 |
| `faulthandler` | 在崩溃时输出 Python 回溯信息 |


## 🖥️ 运行时、解释器与语言服务

| 模块 | 作用 |
|---|---|
| `sys` | 系统相关参数与函数（`argv`、`exit`、路径等） |
| `builtins` | 内置命名空间（`len`、`print` 等所在模块） |
| `warnings` | 警告控制与发出 |
| `contextlib` | 上下文管理器工具（`with` 语句支持） |
| `abc` | 抽象基类定义支持 |
| `atexit` | 注册程序退出时执行的函数 |
| `traceback` | 打印或读取调用栈回溯 |
| `gc` | 垃圾回收接口 |
| `inspect` | 检查存活对象（获取源码、签名、成员） |
| `importlib` | `import` 机制的实现与动态导入 |
| `ast` | 抽象语法树（AST）的解析与操作 |


## 🧑‍💻 命令行界面

| 模块 | 作用 |
|---|---|
| `argparse` | 命令行选项、参数和子命令解析（推荐） |
| `optparse` | 较旧风格的命令行选项解析器（仍可用，但不建议新项目使用） |
| `getpass` | 可移植的密码输入（不回显） |
| `curses` | 字符单元显示的终端处理（类 Unix） |


## 🎨 图形用户界面（Tk）

| 模块 | 作用 |
|---|---|
| `tkinter` | Tcl/Tk 图形界面接口（标准库中主要的 GUI 工具包） |
| `tkinter.ttk` | Tk 主题控件 |
| `turtle` | Turtle 图形库（适合教学与简单绘图） |


## ⚠️ 已在较新版本中移除的模块

以下模块曾属于标准库，但**已在 Python 3.12 / 3.13 中被移除**，不应用于新代码：

| 模块 | 状态与替代建议 |
|---|---|
| `asynchat` / `asyncore` | 已移除（3.12），建议使用 `asyncio` |
| `smtpd` | 已移除（3.12），建议使用 `aiosmtpd`（第三方） |
| `distutils` | 已移除（3.12），建议使用 `setuptools` / `pip` |
| `imp` | 已移除（3.12），建议使用 `importlib` |
| `cgi` / `cgitb` | 已移除（3.13），建议使用现代 Web 框架或 `multipart` 库 |
| `imghdr` | 已移除（3.13），建议使用 `filetype` 等第三方库 |


> 标准库的准确边界以你使用的 **Python 版本**为准。上述列表覆盖了核心与常见模块，若需要某个具体模块的详细用法，可以进一步说明。