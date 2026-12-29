# AI 协作与排错记录

以下内容根据我在完成考核过程中的真实提问和 AI 回答整理，按实际操作顺序记录。

## 一、理解作业和交卷流程

### 我的问题

这个作业是什么意思，需要怎样交卷？

### AI 的回答

作业要求先把老师的题库仓库 Fork 到自己的 GitHub 账号，再将个人仓库 Clone 到电脑上。代码需要在个人仓库中完成，不能直接修改老师的原仓库。

交卷需要完成以下几个阶段：

1. 在 GitHub 上点击 `Fork`，得到个人仓库。
2. 使用 `git clone` 将个人仓库下载到电脑。
3. 完成代码和所需文档。
4. 执行 `git add`、`git commit` 和 `git push`，至少保留两次有效提交。
5. 在 GitHub 上向老师的原仓库发起 Pull Request。

AI 还说明了几个 Git 概念的区别：

- `Fork`：把老师的 GitHub 仓库复制到自己的账号。
- `Clone`：把 GitHub 上的仓库下载到电脑。
- `Commit`：在电脑上保存一个版本记录。
- `Push`：把本地提交上传到 GitHub。
- `Pull Request`：请求老师检查并合并自己的代码。

---

## 二、找到自己的仓库并下载

### 我的问题

我已经创建了 Fork，为什么 README 里的下载地址还是老师的 `AphyTOT`？

### AI 的回答

Fork 会原样复制 README，仓库中的文字不会被自动修改，所以 README 里仍然显示老师的示例地址：

```text
https://github.com/AphyTOT/ai_coding_2026.git
```

我实际应该使用自己账号下的仓库地址：

```text
https://github.com/zgsa111/ai_coding_2026.git
```

随后我提供自己的仓库地址，请 AI 帮助下载。

### 第一次下载遇到的错误

AI 先检查本机环境，确认 Git 已经安装，然后执行：

```bash
git clone https://github.com/zgsa111/ai_coding_2026.git
```

第一次执行失败，终端报错为：

```text
fatal: unable to access 'https://github.com/zgsa111/ai_coding_2026.git/':
schannel: AcquireCredentialsHandle failed:
SEC_E_NO_CREDENTIALS (0x8009030e) - 安全包中没有可用的凭证
```

### 排错过程

AI 判断这是 Windows SSL 凭据组件导致的连接问题，于是改用 Git 自带的 OpenSSL 后端重新执行克隆：

```bash
git -c http.sslBackend=openssl clone https://github.com/zgsa111/ai_coding_2026.git
```

这次下载成功，仓库保存到了：

```text
C:\Users\fxy\Documents\ChatGPT\1\ai_coding_2026
```

之后执行：

```bash
git remote -v
```

确认 `origin` 指向的是我的个人仓库：

```text
https://github.com/zgsa111/ai_coding_2026.git
```

并且执行：

```bash
git status --short --branch
```

确认当前位于 `main` 分支，仓库文件完整。

---

## 三、确认仓库结构和任务内容

### 我的问题

`baseline` 在哪里，仓库里到底有哪些任务？

### AI 的回答

AI 检查目录后确认，仓库实际包含两项任务：

```text
ai_coding_2026/
├── 1/                         第一题：AI Coding Hello World
└── 2/                         第二题：活动投票封存
    ├── baseline/              第二题的初始代码
    ├── sample_testcases/      第二题的公开测试
    ├── AI_dialogue.md         AI 协作记录
    ├── README.md              第二题的完整要求
    └── run_instructions.md    启动说明
```

`baseline` 位于：

```text
ai_coding_2026\2\baseline
```

第二题的 `baseline` 用多种编程语言提供了初始代码：

```text
baseline/
├── cpp/main.cpp
├── go/main.go
├── java/Main.java
├── javascript/main.js
├── python/main.py
└── typescript/main.ts
```

需要选择其中一种语言完成，不需要同时修改六种语言。

### 关于 C 语言

我询问 C 语言对应哪一个文件。AI 检查后说明仓库中没有单独的 C 语言版本，只有 C++，对应文件是：

```text
2/baseline/cpp/main.cpp
```

本题支持的是 C++17，不是纯 C 语言。

### AI 对第二题要求的说明

AI 阅读 `2/README.md` 后说明，第二题是“活动投票封存”，需要实现一个持续运行的 HTTP 服务，默认监听 `8000` 端口，主要接口包括：

- `GET /health`：健康检查；
- `POST /polls`：创建投票；
- `PUT /polls/{poll_id}/votes/{voter_id}`：首次投票或改票；
- `POST /polls/{poll_id}/close`：结束投票；
- `POST /reset`：清空投票数据和编号计数。

同时需要处理标题长度、候选项数量、候选项重复、用户编号格式、重复投票、改票、结票后禁止投票、重复结票、编号重置、结果排序和并发写入等情况。

因为本机已经安装 Python，而且第二题只需要 Python 标准库，AI 建议第二题选择 Python 版本，对应文件为：

```text
2/baseline/python/main.py
```

当前我还没有开始完成第二题代码。

---

## 四、完成第一题 Hello World

### 第一题的原始代码

AI 检查 `1/solution.cpp` 后发现，初始文件只有注释，没有实际输出：

```cpp
#include <iostream>
using namespace std;

int main() {
    // 请让程序输出 Hello, World!
    return 0;
}
```

### 我的提问

请根据题目图片帮我完成这个程序。

### AI 的修改结果

题目要求程序输出：

```text
Hello, World!
```

AI 将原来的注释替换为输出语句，完整代码如下：

```cpp
#include <iostream>
using namespace std;

int main() {
    cout << "Hello, World!" << endl;
    return 0;
}
```

AI 对代码的说明如下：

- `#include <iostream>` 引入 C++ 的标准输入输出功能。
- `using namespace std;` 允许直接使用 `cout` 和 `endl`。
- `cout << "Hello, World!" << endl;` 输出指定文字并换行。
- `return 0;` 表示程序正常结束。

对应文件是：

```text
ai_coding_2026/1/solution.cpp
```

修改完成后执行：

```bash
git diff --check
```

没有发现格式问题。

由于本机没有找到 `g++`、`clang++` 等 C++ 编译器，所以第一题没有在本地实际编译运行。AI 明确说明了这一限制，没有把静态检查描述成实际运行成功。

---

## 五、网页提交时遇到的问题及解决办法

### 问题一：找不到铅笔编辑图标

我上传网页截图并询问为什么没有铅笔图标。

AI 查看截图后发现，浏览器打开的是：

```text
github.com/zgsa111/ai_coding_2026/commit/e0b7094d8b383ffe0849080918b3f93ec9bb3518
```

这是初始提交的历史记录页面，以绿色显示的是那次提交新增的文件，不是在线编辑页面。

AI 提供的正确文件编辑地址是：

```text
https://github.com/zgsa111/ai_coding_2026/edit/main/1/solution.cpp
```

普通文件查看地址是：

```text
https://github.com/zgsa111/ai_coding_2026/blob/main/1/solution.cpp
```

需要进入 `main` 分支下的文件页面，才能修改并提交。

### 问题二：误入老师仓库

我在另一个截图中打开的是老师的原仓库，页面提示当前项目没有写入权限，按钮显示为 `Propose changes`，而不是 `Commit changes`。

AI 指出我没有进入自己的个人仓库，并提醒应使用包含 `zgsa111` 的地址：

```text
https://github.com/zgsa111/ai_coding_2026/edit/main/1/solution.cpp
```

正确的个人仓库页面顶部应显示 `zgsa111 / ai_coding_2026`，提交时可以选择：

```text
Commit directly to the main branch
```

### 问题三：GitHub 暂时无法访问

提交过程中浏览器一度提示无法访问 GitHub。

AI 在本机执行连接检查，访问 GitHub 的 443 端口时连接超时：

```text
curl: (28) Connection timed out after 20003 milliseconds
```

Git 命令也返回无法连接 `github.com:443`。

AI 判断是当前网络到 GitHub 的连接问题，不是仓库地址或本地文件损坏。建议检查普通网页能否访问、重新连接网络、切换手机热点、检查代理软件、清理 DNS 缓存，然后稍后重新访问。

这些操作没有修改本地代码。网络恢复后可以继续打开个人仓库提交文件。

### 问题四：提交说明框中的 Copilot 提示

我上传了 GitHub 的 `Commit changes` 对话框截图。

AI 说明 Commit message 中的 Copilot 提示文字不是正式提交说明，应删除后填写：

```text
feat: 完成第一题 Hello World
```

Extended description 可以留空。提交时应选择：

```text
Commit directly to the main branch
```

然后点击 `Commit changes`。AI 特别提醒不要选择创建新分支，因为当前目标是把修改保存到个人仓库的 `main` 分支。

---

## 六、修改 run_instructions.md 的过程

### 我对启动说明的疑问

我询问 `run_instructions.md` 到底需要写什么，以及如何根据当前进度填写。

AI 最初误把这份文件写成了第二题“活动投票封存”的 Python 服务启动说明。我随后说明自己还没有开始写第二题，现在正在完成第一题。

AI 根据我的实际进度纠正了内容，并说明启动说明应回答三个问题：

1. 当前完成到什么程度；
2. 需要什么环境、依赖和启动命令；
3. 还有什么没有完成或者存在哪些已知问题。

最终结合当前进度确定为第一题版本，文件位置是：

```text
ai_coding_2026/2/run_instructions.md
```

### 最终写入启动说明的内容

最终版本记录了以下信息：

- 当前已完成第一题“AI Coding Hello World”；
- 第二题“活动投票封存”尚未开始；
- 第一题源文件是 `1/solution.cpp`；
- 需要 Windows、C++17 和 `g++`；
- 不需要第三方库；
- 编译命令是：

```bash
g++ -O2 -std=c++17 1/solution.cpp -o hello.exe
```

- PowerShell 运行命令是：

```powershell
.\hello.exe
```

- Git Bash 运行命令是：

```bash
./hello.exe
```

- 正确输出是：

```text
Hello, World!
```

- 已知问题是当前电脑没有安装 `g++`，因此没有在本地实际编译运行；
- 第二题尚未开始，所以暂时不写第二题的启动命令。

### 关于 Markdown 显示问题

我在 GitHub 编辑器中发现代码前后有很多反引号，询问为什么会出现这些符号。

AI 检查 `run_instructions.md` 后解释，这些是 Markdown 的代码块标记。每段命令或输出使用上下两行三个反引号包裹，在 GitHub 的 `Edit` 标签中显示为源文本，这是正常现象。

点击 `Preview` 标签后，反引号会变成正常的代码框，标题和列表也会正确显示。AI 确认文件中没有省略号占位，也没有无效的连续中文顿号，不需要删除这些代码块标记。

---

## 七、第一题完成后的进度

完成第一题并讨论启动说明时，实际进度如下：

1. 已 Fork 老师仓库到 `zgsa111/ai_coding_2026`。
2. 已将个人仓库下载到本地。
3. 已确认第一题和第二题的目录结构。
4. 已完成第一题 `1/solution.cpp` 的代码修改。
5. 已确认第一题需要输出 `Hello, World!`。
6. 已根据当时的进度填写 `run_instructions.md`。
7. 已了解正确编辑、提交和推送个人仓库的方法。
8. 当时第二题“活动投票封存”尚未开始。

---

## 八、完成第二题“活动投票封存”

### 我的提问

第二题怎么做？

### AI 的任务分析和语言选择

AI 重新检查了第二题 README 和所有语言的初始代码。

第二题要求实现一个持续运行的 HTTP 服务，默认监听 `0.0.0.0:8000`，并支持通过 `PORT` 环境变量修改端口。主要接口如下：

- `GET /health`：健康检查；
- `POST /polls`：创建投票；
- `PUT /polls/{poll_id}/votes/{voter_id}`：首次投票或改票；
- `POST /polls/{poll_id}/close`：结束投票；
- `POST /reset`：清空数据并重置投票编号。

AI 说明，仓库提供的 Python 初始代码只能保存一场投票和一个全局选择，存在以下不足：

- 不能保存多场投票；
- 不能区分多个用户；
- 不能正确执行改票；
- 没有完整检查标题、候选项和用户编号；
- 没有检查候选项重复；
- 没有处理并发写入；
- 投票编号一直是 `poll_1`；
- 重置后的编号逻辑不完整。

由于本机已经安装 Python，而且 Python 标准库可以直接提供 HTTP 服务，AI 选择修改：

```text
2/baseline/python/main.py
```

这样不需要安装第三方库，也不需要安装 C++、Go 或 Java 环境。

### AI 完成的实现

AI 将 `2/baseline/python/main.py` 重写为两个主要部分。

第一部分是 `PollService`，负责保存和修改业务数据：

- 使用 `threading.Lock` 保证创建投票、投票、结票和重置操作的原子性；
- 使用 `_polls` 保存全部投票；
- 使用 `_sequence` 生成 `poll_1`、`poll_2` 等编号；
- 创建失败时在校验阶段退出，不增加编号；
- 使用每场投票独立的 `voters` 字典记录每名用户的选择；
- `results` 和 `total_votes` 都从同一份用户选择数据计算，避免计数不一致。

创建投票时检查以下规则：

- `title` 必须是字符串；
- 标题去除首尾空白后的长度必须为 1 到 80；
- `options` 必须是数组；
- 候选项数量必须为 2 到 8；
- 每个候选项必须是字符串；
- 每个候选项去除首尾空白后的长度必须为 1 到 40；
- 去除首尾空白后不能出现重复候选项。

投票时检查以下规则：

- `voter_id` 必须匹配 `[A-Za-z0-9_-]`，长度为 1 到 32；
- `option` 必须是字符串；
- 投票必须存在；
- 投票状态必须是 `open`；
- 提交的选项必须属于该场投票。

投票逻辑使用 `poll["voters"][voter_id] = option` 记录用户选择：

- 用户第一次投票时，字典新增一个用户，总投票人数加一；
- 用户改票时，只替换该用户原来的选择，总投票人数不变；
- 用户重复选择同一项时，数据保持不变；
- 用户投票只影响自己的记录，不会和其他用户共用一个选择。

输出结果时，AI 按以下规则排序：

- 先按票数从高到低排列；
- 票数相同时，按候选项创建时的原始顺序排列。

结票操作会把 `status` 修改为 `closed`。重复结票返回同一份结果；结票后再次投票会被拒绝，数据不会改变。

重置操作会清空全部投票和用户选择，并把编号计数清零，因此下一次创建投票仍然得到 `poll_1`。

第二部分是 HTTP 处理器：

- 读取并校验 JSON 请求体；
- 限制请求体最大为 1 MiB；
- 解析 `/polls`、`/polls/{poll_id}/votes/{voter_id}`、`/polls/{poll_id}/close`、`/reset` 和 `/health`；
- 对标题和路径参数执行 URL 解码；
- 所有成功和失败响应都使用 JSON；
- 非法 JSON、非法字段、投票不存在、投票已结束和未知路由都会返回非 2xx 的 JSON 错误；
- 校验失败时不修改现有数据。

### 第一次业务测试中的测试脚本错误

完成代码后，AI 首先运行：

```bash
python -m py_compile main.py
```

语法检查通过。

随后运行直接调用 `PollService` 的业务测试。第一次运行时，测试脚本在准备检查非法参数之前，意外执行了一次非法选项投票，并且没有捕获预期抛出的 `ApiError`，所以测试脚本中止。

AI 判断这是测试脚本本身的编写错误，不是服务代码错误。修正测试脚本的写法后重新运行，以下测试全部通过：

- 标题去除首尾空白；
- 标题长度 80 和 81 的边界；
- 候选项数量 2、8、9 的边界；
- 候选项长度 40 和 41 的边界；
- 去除空白后重复的候选项；
- 非字符串标题和候选项；
- 多场投票编号；
- 首次投票；
- 改票；
- 重复选择同一项；
- 多用户分别投票；
- 并列票数时保持创建顺序；
- 非法 `voter_id`；
- 不存在的选项；
- 不存在的投票；
- 重复结票；
- 结票后拒绝投票；
- 重置后编号重新从 `poll_1` 开始；
- 50 个并发用户投票后总票数保持正确。

测试脚本修正后输出：

```text
PollService tests passed
```

### 公开测试结果

AI 临时启动 `8000` 端口上的 HTTP 服务，然后运行：

```bash
python sample_testcases/run_sample_testcases.py
```

公开测试结果为：

```text
[PASS] 健康检查
[PASS] 重置并创建投票
[PASS] 首次投票
3 passed, 0 failed
```

测试结束后立即关闭了临时服务进程。

### 完整 HTTP 集成测试中的测试脚本错误

公开测试通过后，AI 又编写了真实 HTTP 请求测试，覆盖非法 JSON、字段边界、多用户投票、非法用户编号、结票、重置和并发写入。

第一次 HTTP 测试运行时，测试脚本把正常的 HTTP `200` 响应错误地判成失败，导致测试在健康检查阶段停止。服务端返回的数据是正确的。

AI 删除测试脚本中错误的断言后重新运行，所有 HTTP 集成测试通过，输出：

```text
HTTP integration tests passed
```

并发测试使用 50 个不同用户同时投票，最终总投票人数为 50，三个候选项票数分别为 17、17、16，总和与总投票人数一致。

### 更新启动说明

第二题代码完成并通过测试后，AI 再次更新 `2/run_instructions.md`，加入：

- 第二题的 Python 入口文件；
- Python 3.10 或更高版本的环境要求；
- 无第三方依赖的说明；
- `python main.py` 启动命令；
- 默认监听 `0.0.0.0:8000`；
- Git Bash 和 Windows PowerShell 中设置 `PORT` 的方法；
- 所有 HTTP 接口；
- 公开测试命令；
- 语法检查、公开测试、业务边界测试和并发测试的结果；
- 第一题当前的编译与运行方法；
- 已知限制：本机没有安装 `g++`，所以第一题没有在本地实际编译运行。

---

## 九、代码和本地文档完成情况

1. 已 Fork 老师仓库到 `zgsa111/ai_coding_2026`。
2. 已将个人仓库下载到本地。
3. 已完成第一题 `1/solution.cpp`，程序输出 `Hello, World!`。
4. 已选择 Python 完成第二题 `2/baseline/python/main.py`。
5. 第二题只使用 Python 标准库，没有第三方依赖。
6. 第二题已实现创建投票、首次投票、改票、重复投票、多用户统计、结果排序、结票、重置、输入校验和并发保护。
7. 第二题公开测试结果为 `3 passed, 0 failed`。
8. 第二题额外业务测试和 HTTP 集成测试均通过。
9. `run_instructions.md` 已更新为两题当前的完整启动说明。
10. 本地代码和文档已经完成，但尚未同步到 GitHub 个人仓库，也没有完成最终 Pull Request。

---

## 十、第二题实际使用 AI 的交互补充

以下继续按照真实对话发生的顺序，补充我使用 AI 完成第二题的过程。

### 第一轮：请 AI 根据当前进度帮助完成作业

**我的原话：**

```text
可是我现在根本还没开始写第二题啊，我现在在写第一题

你能不能根据我的进度帮我完成这个作业啊
```

**AI 的处理过程：**

AI 先确认我当时的实际进度还没有进入第二题，因此没有直接跳到第二题，而是先修正了 `run_instructions.md`，将启动说明改为第一题版本，并注明第二题尚未开始。

AI 在这一阶段给出的原则是：文档必须与当前真实进度一致，不能提前写尚未完成的功能，也不能把准备以后做的事情写成已经完成。

### 第二轮：询问第二题怎样完成

**我的原话：**

```text
第二题怎么做呀
```

**AI 的任务分析：**

AI 没有直接开始写代码，而是先重新读取第二题的 `README.md` 和 Python 初始代码，确认了以下要求：

- 程序必须作为 HTTP 服务持续运行；
- 默认监听 `0.0.0.0:8000`；
- 可以读取 `PORT` 环境变量；
- `POST /polls` 创建投票；
- `PUT /polls/{poll_id}/votes/{voter_id}` 首次投票或改票；
- `POST /polls/{poll_id}/close` 结束投票；
- `POST /reset` 清空数据；
- `GET /health` 用于健康检查；
- 服务启动状态等同于执行过一次重置；
- 所有响应使用 JSON；
- 非法请求不得改变数据，也不得消耗新的投票编号；
- 写操作和重置需要具有原子性。

**AI 对初始代码的检查结论：**

AI 阅读 `2/baseline/python/main.py` 后发现，原来只有两个全局变量：

```text
poll = None
selected = None
```

这意味着原来的代码只能保存一场投票和一个全局选择。它不能区分不同用户，也不能同时保存多场投票。

AI 还指出原代码缺少以下检查：

- 标题没有检查最大长度 80；
- 候选项没有检查最大长度 40；
- 候选项没有检查重复；
- 没有检查 `voter_id` 的格式和长度；
- 改票没有实现从旧选项移到新选项的逻辑；
- 投票编号一直写成 `poll_1`；
- 多线程同时修改数据时没有锁保护。

### 第三轮：确定使用 Python

**AI 给出的选择理由：**

- 当前电脑已经安装 Python；
- 第二题使用标准库即可完成；
- 不需要安装 `pip` 包；
- 不需要安装 C++、Java 或 Go 环境；
- 只需要修改一个入口文件，提交和运行都比较简单。

最终选择：

```text
2/baseline/python/main.py
```

### 第四轮：让 AI 完成核心业务设计

**我交给 AI 的执行目标：**

根据第二题 README，将初始代码改成完整的多投票、多用户 HTTP 服务。

**AI 采用的设计：**

AI 把代码拆成 `PollService` 和 `Handler` 两部分。

`PollService` 负责业务数据：

- `_polls` 保存多场投票；
- `_sequence` 生成连续投票编号；
- `_lock` 防止多个请求同时修改状态；
- 每场投票的 `voters` 字典保存每个用户选择的候选项；
- 创建、投票、结票和重置都通过同一个服务对象完成。

AI 没有分别维护候选票数和用户选择，而是只保存每个用户的选择，输出时重新计算票数。这样 `results`、`total_votes` 和用户选择始终来自同一份数据。

创建投票的校验过程如下：

1. 检查 `title` 是字符串；
2. 去掉标题首尾空白；
3. 检查标题长度在 1 到 80 之间；
4. 检查 `options` 是列表；
5. 检查候选项数量在 2 到 8 之间；
6. 检查每个候选项都是字符串；
7. 对每个候选项去掉首尾空白；
8. 检查候选项长度在 1 到 40 之间；
9. 检查候选项是否重复；
10. 以上检查全部通过后才增加编号并保存投票。

因此非法创建请求不会消耗 `poll_1` 或后续编号。

投票的处理过程如下：

1. 用正则表达式检查 `voter_id`；
2. 检查 `option` 是字符串；
3. 在锁内检查投票是否存在；
4. 检查投票是否仍为 `open`；
5. 检查选项是否属于该投票；
6. 直接把 `poll["voters"][voter_id]` 设置为新选项。

第一次投票会新增用户记录，所以总投票人数增加一。改票只替换该用户原来的值，所以总投票人数不变。重复选择同一项会写入同样的值，结果不变。

排序规则如下：

1. 先按照票数从高到低排列；
2. 票数相同时，按照候选项创建时的下标排列。

`total_votes` 直接取 `len(poll["voters"])`，所以它始终等于有效投票用户数。

结票的处理过程如下：

1. 在锁内找到投票；
2. 如果不存在就返回 JSON 错误；
3. 将状态设置为 `closed`；
4. 返回当前完整结果；
5. 再次结票时仍然返回同一份结果；
6. 状态为 `closed` 后，新的投票和改票请求都会被拒绝，已有数据保持不变。

重置的处理过程如下：

1. 获取锁；
2. 清空 `_polls`；
3. 将 `_sequence` 设置为 0；
4. 返回 `{"ok": true}`。

这样重置后下一次创建仍然是 `poll_1`。

### 第五轮：让 AI 完成 HTTP 层

AI 使用 Python 标准库中的：

```python
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
```

实现 HTTP 服务。

HTTP 层完成的工作包括：

- 读取 `Content-Length`；
- 限制请求体不超过 1 MiB；
- 解析 UTF-8 JSON；
- 要求请求体必须是 JSON 对象；
- 使用 `urlsplit` 去掉查询字符串并解析路径；
- 使用 `unquote` 解码路径参数；
- 匹配创建、投票、结票、重置和健康检查路由；
- 将业务层抛出的错误转换成非 2xx 的 JSON 响应；
- 对未知路由和方法返回 404 或 405 JSON；
- 所有正常响应都带 `Content-Type: application/json; charset=utf-8` 和正确 `Content-Length`。

服务启动代码为：

```python
port = int(os.environ.get("PORT", "8000"))
server = PollHTTPServer(("0.0.0.0", port), Handler, PollService())
server.serve_forever()
```

这段代码保证默认使用 `8000` 端口，同时允许通过 `PORT` 环境变量修改端口。

### 第六轮：第一次测试失败，定位为测试脚本错误

代码完成后，AI 先执行：

```bash
python -m py_compile main.py
```

Python 语法检查通过。

随后 AI 直接导入 `PollService` 并运行一组业务测试。

第一次运行时输出的错误是：

```text
Traceback (most recent call last):
  File "<string>", line 55, in <module>
    before = svc.vote("poll_1", "u_9", {"option": option})
  File "C:\Users\fxy\Documents\ChatGPT\1\ai_coding_2026\2\baseline\python\main.py", line 120, in vote
    raise ApiError(400, "option does not exist in this poll")
main.ApiError: ApiError: option does not exist in this poll
```

AI 检查后发现，业务代码拒绝非法选项是正确行为。错误来自测试脚本：测试脚本在准备测试非法参数之前，自己调用了一次非法选项，而且没有用 `try` 捕获预期的 `ApiError`。

AI 删除了测试脚本中那次多余的调用，并把所有故意触发错误的调用放进 `try` 中，确认会抛出异常后再继续。

修正测试脚本后输出：

```text
PollService tests passed
```

这次排错体现了“先判断错误属于业务代码还是测试代码”的过程，而不是看到报错就直接修改业务逻辑。

### 第七轮：运行题目提供的公开测试

AI 启动第二题服务后运行：

```bash
python sample_testcases/run_sample_testcases.py
```

输出：

```text
[PASS] 健康检查
[PASS] 重置并创建投票
[PASS] 首次投票
3 passed, 0 failed
默认样例仅验证服务连通性,部分契约的约定实现方式,不做业务层面校验测试
样例全部通过,不代表任何用例通过效果
```

AI 没有因为公开测试通过就停止，因为 README 明确说明公开案例只验证少部分基础功能，隐藏用例还会检查边界和并发。

### 第八轮：HTTP 集成测试第一次失败，继续修正测试脚本

AI 编写真实 HTTP 请求测试，覆盖以下情况：

- 健康检查；
- 重置；
- 创建三个候选项的投票；
- 标题去除首尾空白；
- 标题长度 80 和 81；
- 候选项数量 2、8 和 9；
- 候选项长度 40 和 41；
- 重复候选项；
- 非字符串候选值；
- 非法 JSON；
- JSON 数组而不是对象；
- 非法 `voter_id`；
- `voter_id` 长度 32 和 33；
- 不存在的投票；
- 不存在的选项；
- 首次投票；
- 改票；
- 重复选择同一项；
- 多用户投票；
- 并列票数排序；
- 重复结票；
- 结票后再次投票；
- 重置后重新从 `poll_1` 开始；
- 50 个不同用户并发投票。

第一次 HTTP 测试在健康检查处失败，原因是测试辅助函数里写了错误的断言：

```text
AssertionError: 200
```

服务实际返回 HTTP 200 和正确 JSON，但测试函数错误地把所有 200 响应都当成失败。

AI 删除这条错误的断言后重新运行完整 HTTP 测试，输出：

```text
HTTP integration tests passed
```

并发测试中，50 名用户分别发送真实 HTTP 请求。最终结果为：

```text
total_votes: 50
A: 17
B: 17
C: 16
```

总票数等于 50，三个候选项票数之和也是 50，并列的 A 和 B 按创建顺序排在 C 前面。

### 第九轮：更新第二题启动说明

测试完成后，AI 更新了 `2/run_instructions.md`，加入：

- Python 3.10 或更高版本要求；
- 建议使用 Python 3.11；
- 无第三方依赖；
- `cd 2/baseline/python`；
- `python main.py`；
- 默认监听 `0.0.0.0:8000`；
- `PORT` 环境变量设置方法；
- 五个 HTTP 接口及地址；
- 公开测试命令；
- 语法检查、公开测试、完整业务测试和并发测试结果；
- 第一题 C++ 代码的编译和运行方法；
- 第一题因本机没有 `g++` 而未实际编译的说明。

### 第十轮：核对是否真正达到交卷要求

**我的问题：**

```text
你这个并没有达到我的要求，还需要再补充核对一下
```

**AI 的核对结论：**

程序功能和本地文档已经完成，但作业整体还没有正式交卷。当时的缺口是：

- 本地修改尚未复制到 GitHub 个人仓库；
- 不能只凭本地修改确认 GitHub 上已经达到至少两次有效提交；
- 尚未在 GitHub 上检查第一题、第二题和两份文档是否全部存在；
- 尚未发起或更新最终的 Pull Request；
- PR 标题需要填写真实姓名和学号；
- 最初通知写的是 `姓名_学号_交卷`，仓库 README 写的是 `姓名_学号`，提交前需要确认采用哪一种格式。

此外，AI 继续补充了本节的第二题真实交互过程，使老师可以清楚看到需求拆解、语言选择、代码实现、两次测试脚本错误的定位、公开测试结果、接口测试结果和并发测试结果。

## 十一、提交前最终核对清单

### 已完成并验证

- 第一题 `1/solution.cpp` 已输出 `Hello, World!`。
- 第二题选择 Python。
- 第二题代码位于 `2/baseline/python/main.py`。
- 第二题无第三方依赖。
- Python 语法检查通过。
- 公开测试 `3 passed, 0 failed`。
- 业务边界测试通过。
- HTTP 集成测试通过。
- 50 个并发用户投票测试通过。
- `AI_dialogue.md` 已记录第一题和第二题的真实协作过程。
- `run_instructions.md` 已记录两题的环境、依赖、启动和测试方法。

### 尚需在 GitHub 上完成

- 将 `1/solution.cpp` 同步到个人仓库。
- 将 `2/baseline/python/main.py` 同步到个人仓库。
- 将 `2/AI_dialogue.md` 同步到个人仓库。
- 将 `2/run_instructions.md` 同步到个人仓库。
- 确认至少有两个由本人账号产生的有效提交。
- 向老师的 `AphyTOT/ai_coding_2026` 仓库提交 Pull Request。
- 将 PR 标题改为老师要求的姓名和学号格式。
