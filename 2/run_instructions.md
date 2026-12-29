# 启动说明

## 当前完成情况

- 第一题“AI Coding Hello World”已经完成。
- 第二题“活动投票封存”已经选择 Python 版本完成。
- 第二题只使用 Python 标准库，没有第三方依赖。

## 第二题：活动投票封存

### 入口文件

```text
2/baseline/python/main.py
```

### 环境要求

- 操作系统：Windows
- Python 版本：Python 3.10 或更高版本，建议使用 Python 3.11
- 第三方依赖：无
- 不需要执行 `pip install`

本次验证使用的本地版本是 Python 3.14.6。代码只使用 Python 标准库，并避开了仅在新版本中存在的语法。

### 启动步骤

从仓库根目录进入第二题的 Python 代码目录：

```bash
cd 2/baseline/python
```

使用默认端口启动服务：

```bash
python main.py
```

程序默认监听 `0.0.0.0:8000`。启动后服务会持续运行，按 `Ctrl+C` 可以停止。

在 Git Bash 中通过 `PORT` 环境变量指定端口：

```bash
PORT=8000 python main.py
```

在 Windows PowerShell 中通过 `PORT` 环境变量指定端口：

```powershell
$env:PORT = "8000"
python main.py
```

### 接口

服务启动后可以访问以下接口：

- `GET /health`：健康检查，返回 `{"status": "ok"}`
- `POST /polls`：创建投票
- `PUT /polls/{poll_id}/votes/{voter_id}`：首次投票或改票
- `POST /polls/{poll_id}/close`：结束投票
- `POST /reset`：清空全部数据并重置投票编号

默认访问地址：

```text
http://localhost:8000
```

健康检查地址：

```text
http://localhost:8000/health
```

### 运行公开测试

保持服务运行，另开一个 PowerShell 或 Git Bash 终端。从仓库根目录进入第二题目录：

```bash
cd 2
```

执行公开测试：

```bash
python sample_testcases/run_sample_testcases.py
```

如果使用了自定义端口，需要让测试脚本连接同一端口。

Git Bash：

```bash
PORT=8000 python sample_testcases/run_sample_testcases.py
```

Windows PowerShell：

```powershell
$env:PORT = "8000"
python sample_testcases/run_sample_testcases.py
```

### 本地验证结果

- Python 语法编译检查通过。
- 公开测试结果为 `3 passed, 0 failed`。
- 额外业务测试通过，覆盖标题和候选项长度边界、重复候选项、非法投票参数、首次投票、改票、重复投同一项、多用户计数、结票后拒绝投票、重复结票、重置编号和并列票数排序。
- HTTP 并发测试通过。50 名不同用户同时投票后，`total_votes` 为 50，三个候选项最终票数分别为 17、17、16。

## 第一题：AI Coding Hello World

### 源文件

```text
1/solution.cpp
```

### 环境要求

- 编程语言：C++17
- 编译器：`g++`
- 第三方库：无

### 编译命令

在仓库根目录执行：

```bash
g++ -O2 -std=c++17 1/solution.cpp -o hello.exe
```

### 运行命令

Windows PowerShell：

```powershell
.\hello.exe
```

Git Bash：

```bash
./hello.exe
```

正确输出：

```text
Hello, World!
```

## 尚未完成的内容与已知问题

- 第二题当前未发现已知功能问题。
- 第一题代码已经完成并通过 Git 差异格式检查。
- 当前电脑没有安装 `g++`，所以第一题没有在本地实际编译运行。
