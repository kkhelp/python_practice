Python 的文件操作是一个分层体系，从最基础的 `open()` 到高层级的 `shutil`、`pathlib`，各有其适用场景。下面按**操作层级**和**模块**分类梳理。

---

## 一、内置函数 `open()`：一切的起点

`open()` 是所有文件操作的入口，返回一个**文件对象（File Object）**。

```python
f = open("demo.txt", "r", encoding="utf-8")
```

**常用模式**：

| 模式 | 含义 |
|---|---|
| `"r"` | 只读（默认），文件必须存在 |
| `"w"` | 只写，**清空**或创建 |
| `"a"` | 追加，不存在则创建 |
| `"x"` | 独占创建，文件已存在则报错 |
| `"b"` | 二进制模式（如 `"rb"`, `"wb"`） |
| `"t"` | 文本模式（默认） |
| `"+"` | 读写（如 `"r+"`, `"w+"`） |

**强烈建议用 `with` 语句**，保证文件正确关闭：

```python
with open("demo.txt", "r", encoding="utf-8") as f:
    content = f.read()
# 离开 with 块后自动关闭
```

---

## 二、文件对象（File Object）方法

由 `open()` 返回的对象，用于实际的读写操作。

### 读操作

| 方法 | 作用 |
|---|---|
| `f.read([size])` | 读取至多 `size` 字节/字符；省略或为负则读到底 |
| `f.readline([size])` | 读取一行（含换行符） |
| `f.readlines([hint])` | 读取所有行，返回列表 |
| `f.readinto(buffer)` | 将字节读入预分配的缓冲区（二进制） |

### 写操作

| 方法 | 作用 |
|---|---|
| `f.write(s)` | 写入字符串或字节，返回写入长度 |
| `f.writelines(lines)` | 写入多行（**不添加**换行符） |
| `f.flush()` | 刷新缓冲区，强制写入磁盘 |

### 位置与状态

| 方法 / 属性 | 作用 |
|---|---|
| `f.seek(offset[, whence])` | 移动读写位置；`whence`：0 开头、1 当前、2 末尾 |
| `f.tell()` | 返回当前位置 |
| `f.truncate([size])` | 截断文件到指定大小 |
| `f.closed` | 文件是否已关闭（只读属性） |
| `f.mode` | 打开模式（只读属性） |
| `f.name` | 文件名（只读属性） |

### 其他

| 方法 | 作用 |
|---|---|
| `f.close()` | 关闭文件，可重复调用 |
| `f.fileno()` | 返回底层文件描述符（整数） |
| `f.isatty()` | 是否连接到终端设备 |
| `f.readable()` / `f.writable()` / `f.seekable()` | 能力查询 |

> **迭代文件对象**是最推荐的逐行读取方式，内存友好：

```python
with open("demo.txt", "r", encoding="utf-8") as f:
    for line in f:
        print(line.rstrip())
```

---

## 三、`os` 模块：底层文件系统操作

`os` 提供**偏底层、偏操作系统级**的文件与目录操作。

### 文件操作

| 方法 | 作用 |
|---|---|
| `os.remove(path)` / `os.unlink(path)` | 删除文件 |
| `os.rename(src, dst)` | 重命名或移动文件/目录 |
| `os.replace(src, dst)` | 强制替换目标（跨平台原子操作） |
| `os.stat(path)` | 获取文件状态（大小、时间、权限等） |
| `os.chmod(path, mode)` | 修改权限 |
| `os.chown(path, uid, gid)` | 修改所有者（Unix） |
| `os.access(path, mode)` | 检查访问权限 |
| `os.link(src, dst)` / `os.symlink(src, dst)` | 创建硬链接 / 符号链接 |
| `os.readlink(path)` | 读取符号链接指向 |
| `os.truncate(path, length)` | 截断文件 |
| `os.utime(path, times)` | 修改访问/修改时间 |

### 目录操作

| 方法 | 作用 |
|---|---|
| `os.mkdir(path[, mode])` | 创建**单层**目录 |
| `os.makedirs(path[, mode, exist_ok])` | 递归创建目录 |
| `os.rmdir(path)` | 删除**空**目录 |
| `os.removedirs(path)` | 递归删除空目录 |
| `os.listdir(path)` | 列出目录内容（名称列表） |
| `os.scandir(path)` | 返回迭代器，含 `DirEntry`（性能更好） |
| `os.walk(top)` | 递归遍历目录树，产出 `(root, dirs, files)` |
| `os.getcwd()` / `os.chdir(path)` | 获取 / 切换当前工作目录 |

### 低级文件描述符操作

这些绕过文件对象，直接操作**文件描述符（fd）**：

`os.open()`、`os.read()`、`os.write()`、`os.close()`、`os.lseek()`、`os.fstat()`、`os.fdopen()` 等。日常开发中除非做系统编程，否则不常用。

---

## 四、`pathlib` 模块：面向对象的现代方式（首选）

`pathlib` 把路径封装为 `Path` 对象，**读写、查询、增删改都通过方法调用完成**，是目前推荐的主流方式。

### 读写文件（快捷方法）

| 方法 | 作用 |
|---|---|
| `p.read_text(encoding=None, errors=None, newline=None)` | 读文本，返回 `str` |
| `p.write_text(data, encoding=None, errors=None, newline=None)` | 写文本，**覆盖**原文件 |
| `p.read_bytes()` | 读二进制，返回 `bytes` |
| `p.write_bytes(data)` | 写二进制，**覆盖**原文件 |
| `p.open(mode="r", ...)` | 等价于内置 `open()`，返回文件对象 |

```python
from pathlib import Path

p = Path("demo.txt")
p.write_text("hello", encoding="utf-8")
print(p.read_text(encoding="utf-8"))
```

### 查询与判断

| 方法 / 属性 | 作用 |
|---|---|
| `p.exists()` | 路径是否存在 |
| `p.is_file()` / `p.is_dir()` | 是文件 / 是目录 |
| `p.is_symlink()` | 是否是符号链接 |
| `p.stat()` | 文件状态（`st_size`, `st_mtime` 等） |
| `p.suffix` / `p.stem` / `p.name` / `p.parent` | 扩展名 / 主干 / 文件名 / 父目录 |
| `p.resolve()` | 解析为绝对路径（消除符号链接和 `..`） |
| `p.absolute()` | 绝对路径（不解析符号链接） |
| `p.samefile(other)` | 是否指向同一文件 |

### 创建、删除、重命名

| 方法 | 作用 |
|---|---|
| `p.mkdir(parents=False, exist_ok=False)` | 创建目录 |
| `p.rmdir()` | 删除空目录 |
| `p.unlink(missing_ok=False)` | 删除文件 / 符号链接 |
| `p.rename(target)` | 重命名 |
| `p.replace(target)` | 强制替换重命名 |
| `p.touch(mode=0o666, exist_ok=True)` | 创建空文件或更新修改时间 |
| `p.chmod(mode)` | 修改权限 |

### 目录遍历

| 方法 | 作用 |
|---|---|
| `p.iterdir()` | 迭代目录下的直接子项 |
| `p.glob(pattern)` | 按模式匹配（支持 `**` 递归） |
| `p.rglob(pattern)` | 递归匹配（等价于 `glob("**/" + pattern)`） |

```python
for py_file in Path(".").rglob("*.py"):
    print(py_file)
```

> **`pathlib` 与 `os` 的关系**：`pathlib` 在内部大量使用 `os`，但提供了更一致、更安全的面向对象接口。**新代码优先用 `pathlib`**；需要与只接受字符串路径的旧库交互时，用 `str(p)` 或 `os.fspath(p)` 转换。

---

## 五、`shutil` 模块：高层文件操作

`shutil` 处理 `os` 不擅长的**高阶操作**：拷贝、移动、删除目录树、归档等。

### 拷贝

| 方法 | 作用 |
|---|---|
| `shutil.copyfile(src, dst)` | 拷贝文件内容（不含元数据） |
| `shutil.copy(src, dst)` | 拷贝内容 + **权限** |
| `shutil.copy2(src, dst)` | 拷贝内容 + **尽可能多的元数据** |
| `shutil.copyfileobj(fsrc, fdst[, length])` | 拷贝两个**文件对象**之间的内容 |
| `shutil.copymode(src, dst)` | 只拷贝权限位 |
| `shutil.copystat(src, dst)` | 拷贝权限 + 时间 + 旗标 |
| `shutil.copytree(src, dst, ...)` | 递归拷贝整个目录树 |

### 移动与删除

| 方法 | 作用 |
|---|---|
| `shutil.move(src, dst)` | 移动文件或目录（跨文件系统也支持） |
| `shutil.rmtree(path, ignore_errors=False, ...)` | **递归删除**整个目录树 |
| `shutil.rmtree.avoids_symlink_attacks` | 安全提示属性 |

### 磁盘与归档

| 方法 | 作用 |
|---|---|
| `shutil.disk_usage(path)` | 返回磁盘总量、已用、可用 |
| `shutil.which(cmd)` | 查找可执行文件路径 |
| `shutil.make_archive(base_name, format, root_dir, ...)` | 创建归档（zip/tar 等） |
| `shutil.unpack_archive(filename, extract_dir, format)` | 解压归档 |
| `shutil.get_archive_formats()` / `get_unpack_formats()` | 查询支持的格式 |

---

## 六、专用模块

### `tempfile`：临时文件与目录

用于创建**安全、自动清理**的临时文件/目录。

| 方法 / 类 | 作用 |
|---|---|
| `tempfile.TemporaryFile(...)` | 创建匿名临时文件对象（关闭即删） |
| `tempfile.NamedTemporaryFile(...)` | 创建**有名字**的临时文件（关闭即删，可 `delete=False`） |
| `tempfile.TemporaryDirectory(...)` | 创建临时目录（上下文管理器，退出即删） |
| `tempfile.mkstemp(...)` | 返回 `(fd, path)`，**不自动删除** |
| `tempfile.mkdtemp(...)` | 创建临时目录，**不自动删除** |
| `tempfile.gettempdir()` | 返回系统临时目录路径 |
| `tempfile.gettempprefix()` | 返回临时文件名前缀 |

```python
from tempfile import TemporaryDirectory

with TemporaryDirectory() as tmpdir:
    Path(tmpdir, "file.txt").write_text("temp")
# 退出后目录自动删除
```

### `fileinput`：多文件逐行迭代

用于**统一遍历多个文件或标准输入**，支持原地修改。

| 方法 / 属性 | 作用 |
|---|---|
| `fileinput.input(files=None, inplace=False, backup="", ...)` | 主入口，返回可迭代对象 |
| `fileinput.filename()` | 当前文件名 |
| `fileinput.lineno()` | 累计行号 |
| `fileinput.filelineno()` | 当前文件内行号 |
| `fileinput.isfirstline()` | 是否当前文件第一行 |
| `fileinput.isstdin()` | 是否来自标准输入 |
| `fileinput.nextfile()` | 跳到下一个文件 |
| `fileinput.close()` | 关闭序列 |

```python
import fileinput

with fileinput.input(files=("a.txt", "b.txt")) as f:
    for line in f:
        print(f"{f.filename()}:{f.filelineno()}: {line.rstrip()}")
```

### `glob`：通配符文件匹配

`glob` 用 Unix shell 风格的模式查找文件。

| 方法 | 作用 |
|---|---|
| `glob.glob(pattern, *, root_dir=None, recursive=False, ...)` | 返回匹配路径**列表** |
| `glob.iglob(pattern, ...)` | 返回**迭代器**（内存友好） |
| `glob.escape(pathname)` | 转义特殊字符 |

```python
import glob
for path in glob.iglob("**/*.py", recursive=True):
    print(path)
```

> 在 `pathlib` 中，`Path.glob()` / `Path.rglob()` 已覆盖大部分需求，`glob` 模块更适合需要**字符串路径列表**的场景。

### `io`：内存中的文件型对象

`io` 模块定义了文件对象的**抽象基类**，并提供内存流。

| 类 | 作用 |
|---|---|
| `io.StringIO(initial_value="")` | 内存中的**文本**流，像文件一样读写 `str` |
| `io.BytesIO(initial_bytes=b"")` | 内存中的**二进制**流，像文件一样读写 `bytes` |
| `io.TextIOWrapper(buffer, ...)` | 将二进制流包装为文本流 |
| `io.BufferedReader` / `BufferedWriter` / `BufferedRandom` | 缓冲 I/O 基类 |
| `io.RawIOBase` / `FileIO` | 原始（无缓冲）I/O |

```python
import io

buf = io.StringIO()
buf.write("hello\nworld")
buf.seek(0)
print(buf.read())       # hello\nworld
```

### 其他辅助模块

| 模块 | 用途 |
|---|---|
| `os.path` | 路径字符串操作（`join`, `basename`, `dirname`, `split`, `splitext`, `exists`, `isfile`, `getsize` 等），是 `pathlib` 的前身，仍广泛使用 |
| `filecmp` | 比较文件/目录（`cmp`, `cmpfiles`, `dircmp`） |
| `stat` | 解释 `os.stat()` / `Path.stat()` 的结果（`S_ISDIR`, `S_ISREG`, `S_IMODE` 等） |
| `linecache` | 随机访问文本文件的某一行（常用于 traceback 源码显示） |
| `fnmatch` | Unix 文件名模式匹配（`fnmatch`, `fnmatchcase`, `filter`） |

---

## 七、速查总表

| 需求 | 首选方式 |
|---|---|
| 读写文件内容 | `with open(...) as f:` → `f.read()` / `f.write()` |
| 逐行读取 | `for line in f:`（文件对象直接迭代） |
| 快速读写整个文本 | `Path.read_text()` / `Path.write_text()` |
| 快速读写整个二进制 | `Path.read_bytes()` / `Path.write_bytes()` |
| 路径拼接、判断、解析 | `pathlib.Path`（`/`, `.exists()`, `.suffix`, `.resolve()`） |
| 删除单个文件 | `Path.unlink()` 或 `os.remove()` |
| 删除整个目录树 | `shutil.rmtree()` |
| 拷贝文件 | `shutil.copy2()`（保留元数据） |
| 拷贝目录树 | `shutil.copytree()` |
| 移动 / 重命名 | `Path.rename()` / `shutil.move()` |
| 创建临时文件/目录 | `tempfile.TemporaryDirectory()` / `NamedTemporaryFile()` |
| 多文件逐行处理 | `fileinput.input()` |
| 通配符查找文件 | `Path.rglob()` 或 `glob.iglob()` |
| 内存中模拟文件 | `io.StringIO` / `io.BytesIO` |
| 遍历目录树 | `Path.rglob("*")` 或 `os.walk()` |

---

## 八、关键选择原则

1. **新代码优先 `pathlib`**：路径操作和快捷读写都更清晰，且跨平台一致。
2. **文件对象负责“内容”，`pathlib`/`os` 负责“存在与路径”**：不要把两者混在一起写。
3. **`os` 用于底层或需要文件描述符的场景**；`shutil` 用于拷贝、移动、删除目录树等“高阶”操作。
4. **`with` 是标配**：无论用 `open()` 还是 `Path.open()`，都用上下文管理器保证关闭。
5. **文本文件显式指定 `encoding="utf-8"`**，避免平台默认编码不一致导致乱码或错误。