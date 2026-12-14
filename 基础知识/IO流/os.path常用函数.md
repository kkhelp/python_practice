下面按功能列出 Python `os.path` 中常用的函数/属性。严格说 `os.path` 不是一个类，而是一组**路径处理函数和常量**；在 POSIX 和 Windows 上分别由 `posixpath`、`ntpath` 实现，因此部分行为有平台差异。参数通常支持 `str`、`bytes` 和 `os.PathLike`。

## 1. 路径拼接与拆分

| 函数 | 含义 | 备注 |
|---|---|---|
| `os.path.join(path, *paths)` | 将多个路径组件拼接成一个路径 | 遇到绝对路径组件时会重置前面部分；不会检查路径是否存在 |
| `os.path.basename(path)` | 返回路径的最后一部分 | 等价于 `split(path)[1]` |
| `os.path.dirname(path)` | 返回路径的目录部分 | 等价于 `split(path)[0]` |
| `os.path.split(path)` | 拆分为 `(head, tail)` | `tail` 是最后组件，`head` 是前面部分 |
| `os.path.splitdrive(path)` | 拆分为 `(drive, tail)` | Windows 下可识别盘符/UNC；Unix 下 `drive` 通常为空 |
| `os.path.splitext(path)` | 拆分为 `(root, ext)` | 以最后一个点划分扩展名；`.bashrc` 的扩展名为空 |
| `os.path.splitroot(path)` | 拆分为 `(drive, root, tail)` | Python 3.12+ 新增 |
| `os.path.commonpath(paths)` | 返回多个路径的最长公共子路径 | Python 3.5+；是路径感知的 |
| `os.path.commonprefix(list)` | 返回多个字符串的最长公共前缀 | **按字符比较，不是按路径组件比较**，容易误用 |

## 2. 路径判断与查询

| 函数 | 含义 | 备注 |
|---|---|---|
| `os.path.exists(path)` | 路径是否存在 | 跟随符号链接；断链返回 `False` |
| `os.path.lexists(path)` | 路径是否存在 | 不跟随符号链接；断链也返回 `True` |
| `os.path.isfile(path)` | 是否为普通文件 | 跟随符号链接 |
| `os.path.isdir(path)` | 是否为目录 | 跟随符号链接 |
| `os.path.islink(path)` | 是否为符号链接 | 不跟随链接本身 |
| `os.path.ismount(path)` | 是否为挂载点 | 平台相关 |
| `os.path.isabs(path)` | 是否为绝对路径 | 平台相关 |
| `os.path.isjunction(path)` | 是否为 Windows junction | Python 3.12+，仅 Windows |
| `os.path.isdevdrive(path)` | 是否位于 Windows Dev Drive | Python 3.12+，仅 Windows |
| `os.path.samefile(path1, path2)` | 两个路径是否指向同一文件 | 依赖 `os.stat`，路径不存在时可能抛异常 |
| `os.path.sameopenfile(fd1, fd2)` | 两个文件描述符是否指向同一文件 | 依赖 `os.fstat` |
| `os.path.samestat(stat1, stat2)` | 两个 `stat` 结果是否表示同一文件 | 传入 `os.stat()` 返回值 |
| `os.path.supports_unicode_filenames` | 当前平台是否支持 Unicode 文件名 | 布尔属性 |

## 3. 规范化、转换与相对路径

| 函数 | 含义 | 备注 |
|---|---|---|
| `os.path.abspath(path)` | 返回绝对路径 | 会规范化，但**不解析符号链接** |
| `os.path.realpath(path)` | 返回真实路径 | 会解析符号链接、`..` 等 |
| `os.path.normpath(path)` | 规范化路径 | 折叠 `.`、`..` 和多余分隔符；不访问文件系统 |
| `os.path.normcase(path)` | 规范化大小写和分隔符 | Windows 下转小写并把 `/` 转 `\`；Unix 下通常原样返回 |
| `os.path.relpath(path, start=os.curdir)` | 返回从 `start` 到 `path` 的相对路径 | 默认相对于当前工作目录 |
| `os.path.expanduser(path)` | 展开 `~` 和 `~user` | 依赖用户目录信息 |
| `os.path.expandvars(path)` | 展开路径中的环境变量 | 如 `$HOME`、`%TEMP%` |

## 4. 文件时间与大小

| 函数 | 含义 | 备注 |
|---|---|---|
| `os.path.getsize(path)` | 返回文件大小，单位字节 | 路径不存在时抛异常 |
| `os.path.getatime(path)` | 返回最后访问时间 | 浮点秒时间戳 |
| `os.path.getmtime(path)` | 返回最后修改时间 | 浮点秒时间戳 |
| `os.path.getctime(path)` | 返回 ctime | Windows 下通常是创建时间；Unix 下是元数据变更时间 |

## 5. 常用常量属性

| 属性 | 含义 |
|---|---|
| `os.path.sep` | 当前平台路径分隔符，如 `/` 或 `\` |
| `os.path.altsep` | 备用路径分隔符，可能为 `None` |
| `os.path.pathsep` | 环境变量中路径列表分隔符，如 `:` 或 `;` |
| `os.path.extsep` | 扩展名分隔符，通常是 `.` |
| `os.path.curdir` | 当前目录，通常是 `'.'` |
| `os.path.pardir` | 父目录，通常是 `'..'` |
| `os.path.devnull` | 空设备路径，如 `/dev/null` 或 `nul` |
| `os.path.defpath` | 默认搜索路径 |
| `os.path.supports_unicode_filenames` | 是否支持 Unicode 文件名 |

## 注意事项

- `os.path.exists()`、`isfile()`、`isdir()` 通常**跟随符号链接**；`lexists()` 和 `islink()` 不跟随。
- `abspath()` **不解析符号链接**，需要解析真实路径时用 `realpath()`。
- `commonprefix()` 是字符串前缀，不是路径公共目录；需要路径语义时用 `commonpath()`。
- `getctime()` 在不同平台含义不同，不要假定它一定是“创建时间”。
- `splitroot()`、`isjunction()`、`isdevdrive()` 属于较新版本或平台特定功能，使用前注意 Python 版本和运行平台。