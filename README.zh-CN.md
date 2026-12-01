<div align="center">

<img src="docs/assets/banner.zh.svg" width="100%" alt="aisync：多智能体上下文管理、协调与可观测性"/>

# aisync：多智能体上下文管理、协调与可观测性

**Claude Code、Codex、Cursor 共用一套规则、一本日志和一张“谁在改哪个文件”的认领表，干活途中就能知道别的工具刚做了什么。**

[![ci](https://github.com/MaxonT/aisync/actions/workflows/ci.yml/badge.svg)](https://github.com/MaxonT/aisync/actions/workflows/ci.yml)
[![release](https://img.shields.io/github/v/release/MaxonT/aisync)](https://github.com/MaxonT/aisync/releases)
![python](https://img.shields.io/badge/python-3.11%2B-blue)
![deps](https://img.shields.io/badge/dependencies-0-brightgreen)
![license](https://img.shields.io/badge/license-MIT-green)
[![PyPI](https://img.shields.io/pypi/v/aisync-cli?label=PyPI&logo=pypi&logoColor=white)](https://pypi.org/project/aisync-cli/)
[![npm](https://img.shields.io/npm/v/%40mingyang2026%2Faisync-cli?label=npm&logo=npm&logoColor=white)](https://www.npmjs.com/package/@mingyang2026/aisync-cli)
[![Homebrew](https://img.shields.io/badge/Homebrew-maxont%2Ftap-FBB040?logo=homebrew&logoColor=white)](https://github.com/MaxonT/homebrew-tap)
[![GHCR](https://img.shields.io/badge/GHCR-container-2496ED?logo=docker&logoColor=white)](https://github.com/MaxonT/aisync/pkgs/container/aisync)
[![GitHub stars](https://img.shields.io/github/stars/MaxonT/aisync.svg?style=social)](https://github.com/MaxonT/aisync/stargazers)

[English](README.md) · **中文** · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [网站](https://maxont.github.io/aisync/) · [演示看板](https://maxont.github.io/aisync/board/)

</div>

> [!NOTE]
> **你的 AI 工具各带一份自己的上下文，互相看不见。aisync 是它们共用的上下文管理中枢。**
> aisync 是一个**本地、可校验的中枢**（`~/.ai-sync/`，一个 git 仓库）。它把每个工具的规则、经验和实时状态
> 放在一处（谁在改哪个文件、别的工具刚做了什么），只把正在运行的会话需要的那部分送进去。
>
> - **协作式认领：** 文件认领是协作式的，不是操作系统强制的锁：agent 必须使用认领协议；撞车时命令返回退出码 3。
> - **可校验：** 每个决定、受阻和提交都记进**哈希链日志**。`aisync verify` 能发现被改动的事件，以及后面还有事件指向的被删事件；删掉日志最后几行它发现不了（0.2.10 实测，把中心仓库放进 git 可以发现），也不能证明每个声明的操作都真的发生过。
> - **只送相关的：** hook 注入别的工具刚做的事，有新消息时才注入。

<p align="center"><img src="docs/assets/cli.zh.png" alt="在终端里运行 aisync：渐变的 AISYNC 像素大字，下面按「开始、每次会话、查看、精简规则、保持运行」分组列出所有命令" width="720"></p>

**试一试**（需要 [uv](https://docs.astral.sh/uv/)；在临时目录里的一次性演示 hub 上运行 `aisync demo`，数据是合成的，不会动你自己的 hub）：

```sh
uvx --from aisync-cli aisync demo
```

## 适合谁用

同时运行 **两个或更多 AI 编程 agent** 的开发者，尤其是 agent 会并发工作、交接任务，或需要一份共享的决定与受阻记录的时候。aisync 不是又一个编程 agent，也不是任务编排器：它是这些 agent 可以共用的**共享上下文与协调层**。

## 看一眼

<div align="center">

### The Agent Swarm Floor：一层楼的 agent 在协作

<video src="https://github.com/user-attachments/assets/33d74b85-13b8-483b-905e-18a6bf6c137d" width="360" controls></video>

</div>


## 集成方式：原生 hook 不是兼容的边界

| 集成方式 | 谁能用 | 能期待什么 |
|---|---|---|
| **原生 hook** | Claude Code、Codex、Cursor | 在支持的 hook 事件上自动送达上下文和消息，并可使用 aisync 的协调与日志命令 |
| **MCP 服务器** | 兼容 MCP 的 agent | 暴露规则、规则新增、日志、认领、释放、消息、状态和整理；需要 agent 主动调用工具 |
| **CLI** | 能运行 shell 命令的 agent | 直接调用中枢操作，例如 `aisync claim`、`aisync news`、`aisync log` 和 `aisync verify` |
| **共享指令文件** | 会读取受支持指令文件的 agent | 只提供常驻规则和上下文；不提供会话中的自动消息或文件认领强制 |

**兼容不等于自动集成。** 没有原生 hook 的 agent，功能取决于它如何使用 MCP/CLI 以及它的配置。aisync 不会自动拦截所有编辑，也不保证每个 agent 都会遵守文件认领。

## 安装

**交给你的 AI。** 它会读安装页，先 dry run，改任何东西之前都会先问你：

```text
Read https://maxont.github.io/aisync/install and install aisync for me.
```

**或者在终端里。** 用 uv、pipx 或 pip 安装，绝不改你的 shell 配置：

```bash
curl -fsSL https://maxont.github.io/aisync/install.sh | bash
```

需要 Python 3.11+ 和 git，macOS 或 Linux。别的都不需要：aisync 只用 Python 标准库。

**📦 也可以用包管理器装。** 命令仍然是 `aisync`：

```bash
pipx install aisync-cli           # 🐍 PyPI（或 uv tool install aisync-cli）
npx @mingyang2026/aisync-cli --version   # npm 0.2.9
brew install maxont/tap/aisync    # 🍺 Homebrew tap（先装 Python 3.14）
docker run --rm ghcr.io/maxont/aisync --version   # 🐳 GHCR 镜像
```

### 两个 agent，同一个文件

<div align="center">

### 两个 agent，同一个文件

<img src="docs/assets/demo.zh.gif" width="100%" alt="真实终端：aisync demo 打印一个 hub 的状态；claude-code 认领 app/api/refunds.py；codex 认领同一个文件，被 OVERLAP 拦下并返回退出码 3；codex 记一条受阻；claude-code 通过 aisync news 得知；释放文件后 codex 认领成功"/>

<sub>真实终端录屏：先 `aisync demo`（合成数据），再看两个工具同时伸手去改一个文件。
逐步讲解：[工作原理](https://maxont.github.io/aisync/how-it-works/zh.html) · 同一个演示 hub 的
[状态看板](https://maxont.github.io/aisync/board/)（英文页面）。</sub>

</div>

| 多智能体需求 | aisync 提供什么 |
|---|---|
| **上下文管理** | 三方同步的规则、分层的规则加载，以及通过 hook 送达的相关会话中消息 |
| **多智能体协调** | 协作式的文件认领与释放、撞车检测（退出码 3）、受阻与活动更新 |
| **可观测与校验** | 哈希链事件日志、`aisync verify`、`status`、`report`、`tail` 以及静态 `board` 看板 |

规则同步 aisync 也做：一份规则块复制进每个工具自己的规则文件，三方同步，有冲突绝不覆盖。

**自己先用过：** 作者自己的 hub 上有 13,000+ 条日志事件（2026-12-01 统计）。

## 为什么不只用 AGENTS.md？

AGENTS.md 适合写仓库长期有效的说明。aisync 与它并存，补上单个文件做不到的部分：agent 工作时不断变化的上下文。

| | AGENTS.md | aisync |
|---|---|---|
| 范围 | 每个仓库一份，手写 | 所有 AI 工具和仓库放在一个中枢 |
| 何时读取 | 会话开始时 | 开始时，并通过 hook 在会话中途更新 |
| 谁在改哪个文件 | 不管 | 文件认领：撞车返回退出码 3，agent 停下 |
| 防篡改 | 无 | 哈希链日志：`aisync verify` 能发现被改动或中间被删的事件（不含最后几行） |
| 每个会话的上下文 | 整份文件，每次都送 | 只送触发的规则：常驻规则 20,673 → 7,876 token* |

<sub>\* 在一位作者自己的 hub 上测过一次（2026-11-08），比较的是分层加载前后的常驻规则。这是一台机器上的数字，不是基准测试，你的数字会不同。`aisync tidy` 会报告你自己的规则预算和没人引用的规则。</sub>

## 用法

```bash
aisync demo            # 一个临时 hub，带两周的合成日志
aisync init            # 创建 ~/.ai-sync（可用 AISYNC_HOME 改位置）
aisync install-hooks   # 先用 diff 列出要改的每个工具配置，再问你
aisync watch &         # 事件驱动的同步循环（或手动跑 aisync sync）
```

agent 在一次会话里会这样用：

```bash
aisync claim   -a codex -p api -f app/payments/ -m "SDK upgrade"  # 3 = 有人占着
aisync log     -a codex -p api -m "SDK 5.0, retries kept"
aisync rule add -a codex --when "changing an API" --do "add a contract test"
aisync release -a codex -p api
```

| 命令 | 作用 |
|---|---|
| `init` | 创建 hub：共享规则、日志、配置、本地 git 仓库 |
| `log` | 追加一条事件（`dev_log`、`decision`、`blocked`、`unblocked`、`rule_change`、`note`） |
| `rule add` / `rule list` | 任何 agent 都能加一条共享规则（`--when/--do/--not`、`--topic`、`--replaces R-012`），下次同步时每个工具的副本都会拿到 |
| `rule lint` / `rule rewrite` / `rule enforcement` | 列出不符合 When/Do/Not 格式的规则 / 按编号改写且不丢任何事实 / 每条规则由哪个测试或 hook 守着 |
| `rule enforce` | 给一条已有的规则登记它靠什么守：`rule enforce R-012 --enforced-by tests/test_x.py`、`--judgment-only "<原因>"`，或者检查写得出来但还没写时用 `--planned "<要写的检查>" --size S\|M\|L`。之后 `rule enforcement` 逐行列出还开着的缺口和下一步：执行者文件没了、计划过期（S 7 天、M 30 天、L 90 天）、规则没有计划。计划的时钟只往前走：改晚、改大或改成 judgment-only 都要 `--reason`，并留下记录 |
| `tidy` | 规则文员：疑似重复、最近没人引用的规则、核心层超预算；只提建议，由你勾选 |
| `rulecheck` | 证明一次规则整理没丢掉硬事实（路径、数字、命令、编号） |
| `instinct` | 可选的习惯清单，从过去的错误里长出来，每次会话开头注入 |
| `gate` | 推送时的测试闸门：`gate check` 对某个提交运行 `./check.sh --fast`；git pre-push hook 调用 `gate pre-push`（需主动开启，见下文） |
| `web-inbox` | 立即从 `web-inbox` 分支导入网页版 Claude 的事件（`--no-fetch` 使用上次拉取的副本） |
| `guard` | Claude Code hook：每个仓库只允许一个会话；另一个会话占用该仓库时拒绝编辑（需主动开启，见下文） |
| `lease` | 查看哪个会话占用哪个仓库（`lease status`），或手动释放（`lease release --key`） |
| `wt` | 会话自己的 git worktree：`wt start` 打开；`wt land` 把它合并到 main，需要 `--yes`（不带则只是演练） |
| `mcp` | 通过 stdio 把 hub 提供给任何 MCP agent（`pip install 'aisync-cli[mcp]'`） |
| `claim` / `release` / `claims` | 此刻谁在改哪些文件；撞车 = 退出码 3 |
| `news` | 这个会话上次看过之后，别的工具做了什么 |
| `hook <tool>` | Claude Code、Codex、Cursor 的 hook 入口（读 hook JSON，永不报错退出） |
| `install-hooks` | 接好 hook、写入规则块、加 git `Agent:` 尾注 hook；先给 diff，写之前先问（`--dry-run`、`--yes`） |
| `status` | 健康、冲突、认领、受阻、指标（需要你处理时退出码为 1） |
| `board` | 把 hub 写成一个静态 HTML 页面：认领、受阻、谁做了什么、时间线 |
| `report` | 只读自检：沉默的工具、缺 `Agent:` 尾注的提交、过期的受阻 |
| `tail` | 最近的日志事件 |
| `verify` | 校验哈希链 |
| `sync` / `watch` | 跑一次同步 / 防抖的事件驱动循环 |
| `resolve` / `resume` | 裁决规则冲突 / 暂停后清零失败计数 |
| `demo` | 上面那个临时 hub |
| `version` / `-v` / `-V` / `--version` | 打印版本号 |
| `help [命令]` | 本页帮助，或某个命令的选项（`aisync help log`） |
| `update` | 查 GitHub 上有没有新版本，并打印升级命令（uv、pipx、install.sh、brew 或 pip）；它自己不安装 |
| `doctor` | 检查 python、git、hub 目录和日志哈希链（任一项失败则退出码为 1） |
| `completion` | 打印 bash、zsh 或 fish 的补全脚本：`eval "$(aisync completion zsh)"` |

## 0.2.0 新增：规则写成接口，分层加载

规则文件会一直变长，直到每个会话都要为它付 token，却没人真读。0.2.0 把一条规则当成一个 API：

- **When / Do / Not。** 每条规则一行，带稳定编号：`[R-087] When: <触发>. Do: <动作>. Not: <禁止>.`
  原因写进日志，不写进规则。`rule_spec = true` 时别的写法一律拒收；`rule lint` 列出不合格的；
  `rule rewrite` 按编号改写旧规则，改写丢了路径、数字或命令就拒绝。
- **分层。** 把某个工具副本标成 `layer = "core"`：`core_topics` 全文保留，其余每个主题折成一行。
  提示词或工具调用碰到某个主题的关键词（`[shelf]`）时，hook 在本会话里把这个主题注入一次。
  在作者自己的 hub 上，常驻规则从 20,673 降到 7,876 tokens。
- **稳定前缀。** `progress_file` 把实时进度表移出共享页面，页面保持逐字节不变，提示缓存一直命中：
  日志有新事件后的下一个会话，仍然命中提示缓存。
- **文员，不是清洁工。** `aisync tidy` 只提建议（重复、没人引用、超预算），从不改动；被取代的规则
  带着编号移进 `rules-archive.md`，什么都不删。
- **任何 agent。** 三扇门：AGENTS.md 页面、CLI、`aisync mcp`（工具：rules、rule_add、log、claim、
  release、news、status、tidy）。核心仍然只用标准库；MCP SDK 是可选的 `aisync-cli[mcp]`。

## 工作原理

<p align="center"><img src="docs/assets/how-it-works.zh.gif" width="100%" alt="六步：工具 A 认领文件，工具 B 被退出码 3 拦下，B 记下受阻，hook 在会话中告诉 A，A 释放，B 继续"/></p>
<p align="center"><sub><a href="https://maxont.github.io/aisync/how-it-works/zh.html">按自己的节奏一步步看</a>（播放、暂停、← →）</sub></p>

一次同步依次是 `harvest`（被监视仓库里的新 git 提交变成日志事件，按 `Agent:` 尾注归属）→ `rules`
（`rule_sources` 里列出的仓库的新规则）→ `distribute`（把规则块三方同步进每个工具文件）→ `render`
（进度页）→ `flush`（提交 hub，可选推送）。每一步相互隔离：一步失败不会挡住其他步骤。

规则块是三方同步的。只有源头改了，就覆盖各个副本（留备份）；只有某个副本被改、别处都没动，就把这个改动推广到所有地方；两边都改了，什么都不覆盖，记成冲突等你裁决。

可靠性和可观测性：每个 git 调用都有超时和退避重试；按步骤、按项目隔离失败；连续失败
`fail_threshold` 次后自动暂停，写 `ALERT.md` 并弹桌面通知；每次同步写一行运行日志
（`state/runs.jsonl`）；hook 调用统计；`aisync status` 汇总这一切。

## 配置

`~/.ai-sync/config.toml`（设 `AISYNC_HOME` 可以把 hub 放在任何地方）：

```toml
roster = ["claude-code", "codex", "cursor"]   # report 期望收到消息的工具
scan_dirs = ["~/projects"]                    # 里面的每个 git 仓库都会被监视
rule_sources = []                             # 这些仓库 AGENTS.md 里的 "## Meta rule" 会变成共享规则
remote = ""                                   # 例如 "origin"，同时推送 hub

progress_file = "progress.md"                 # agents.md 保持不变；进度在会话开始时由 hook 注入
rule_spec = true                              # rule add 只收 When/Do/Not 格式
require_enforcer = false                      # true：每条新规则都要写 --enforced-by 或 --judgment-only
core_topics = ["Safety", "Meta"]              # 分层副本里全文保留的主题标题
instincts_path = ""                           # 可选的习惯文件，会话开始时注入
tidy_daily = false                            # watcher 每天启动一次 `aisync tidy --write`
tidy_usage_globs = []                         # 这些文件里出现 R-### 就算这条规则被用过
gate_hook = false                            # 可选：git pre-push 钩子跑测试闸门（gate.py）
guard_hook = false                           # 可选：Claude Code 跑“一仓一会话”守卫（guard.py）
web_inbox_secs = 0                           # 0 = 关闭；否则按这个秒数轮询 web-inbox 分支

[shelf]                                       # 折叠的主题 -> 把它拉进会话的关键词
Deploys = ["deploy", "terraform", "rollback"]

[[target]]                                    # 带共享规则块的文件
label = "claude-code"
path = "~/.claude/CLAUDE.md"
layer = "core"                                # 可选：非核心主题折叠，按需注入
```

想让 `aisync watch` 一直运行，可以放进登录项、systemd 用户单元或 launchd agent；创建
`~/.ai-sync/STOP` 可以让它干净地停下。

**可选功能（默认全部关闭）。** `gate_hook`、`guard_hook`、`web_inbox_secs` 会改变 hub 之外的行为，所以要你自己打开。守卫会拒绝编辑：如果会话被锁住，先运行 `aisync lease status`；确认持锁的会话已经结束后，运行 `aisync lease release --key <repo>`。要撤销守卫，就从 `~/.claude/settings.json` 里删掉命令以 ` guard` 结尾的 `PreToolUse` 和 `SessionEnd` 条目。

## 站在这些项目的肩膀上

> aisync：多智能体上下文管理、协调与可观测性。AGENTS.md 是最初的出发点。

| 项目 | 对 aisync 的影响 |
|---|---|
| [![AGENTS.md stars](https://img.shields.io/github/stars/agentsmd/agents.md?style=social&label=AGENTS.md)](https://github.com/agentsmd/agents.md) | 出发点：一个每个 agent 都会读的纯文本说明文件，不需要 SDK。aisync 用同样的形式管共享规则（一份规则块复制进各工具自己的 AGENTS.md / CLAUDE.md），并补上静态文件说不了的东西：此刻谁在改什么，会话开始后又变了什么。 |
| [![Claude Code stars](https://img.shields.io/github/stars/anthropics/claude-code?style=social&label=Claude%20Code)](https://github.com/anthropics/claude-code) | 会话中消息基于 Claude Code hooks：`aisync install-hooks` 在 ~/.claude/settings.json 里加 SessionStart、UserPromptSubmit、PostToolUse，`aisync hook claude-code` 只在别的工具改了东西时用 hookSpecificOutput.additionalContext 回话。 |
| [![Codex stars](https://img.shields.io/github/stars/openai/codex?style=social&label=Codex)](https://github.com/openai/codex) | Codex 会读 ~/.codex/AGENTS.md，aisync 正是把共享规则块写在这里；它的 hooks.json 支持同样的 SessionStart / UserPromptSubmit / PostToolUse 事件，所以 `aisync hook codex` 复用 Claude Code 的回复格式。 |
| [Cursor](https://cursor.com/docs/agent/hooks) | Cursor hooks（~/.cursor/hooks.json）在 sessionStart 送上规则和进度，在每次 postToolUse 之后通过 additional_context 送上消息，因为 Cursor 的 User Rules 存在应用内部，不是 aisync 能同步的文件。 |
| [![git stars](https://img.shields.io/github/stars/git/git?style=social&label=git)](https://github.com/git/git) | 日志借用了 git 的哈希链：每条事件记下上一条的 id，自己的 id 是这条链接加内容的 SHA-256，所以 `aisync verify` 能发现被改的行，以及后面还有行指向的丢失或重排的行（删掉最后一行发现不了）。hub 本身也是一个本地 git 仓库。 |

aisync 是独立项目，与上述项目没有隶属关系。

## 开发

```bash
python3 -m unittest discover -s tests   # 含 wheel -> 全新 venv -> demo
```

这些图片都是生成的：终端 GIF 录的是 [`.github/refine/demo-terminal.zh.json`](.github/refine/demo-terminal.zh.json)
的真实运行，工作原理动画来自 [`.github/refine/how-it-works.stages.zh.json`](.github/refine/how-it-works.stages.zh.json)，
上面的致谢来自 [`.github/refine/lineage.json`](.github/refine/lineage.json)。所有演示数据都是合成的。

**参与贡献。** 见 [CONTRIBUTING.md](CONTRIBUTING.md)。可以直接接手的活：
[good first issue](https://github.com/MaxonT/aisync/issues?q=is%3Aopen+label%3A%22good+first+issue%22) 和
[help wanted](https://github.com/MaxonT/aisync/issues?q=is%3Aopen+label%3A%22help+wanted%22)。已知缺口都带复现步骤开成了 issue，
例如 [#23](https://github.com/MaxonT/aisync/issues/23)（`verify` 查不出被删的最后一行）。问题和想法请到 [Discussions](https://github.com/MaxonT/aisync/discussions)。

MIT 许可证。

## 更多视频（如果你想看）

https://github.com/user-attachments/assets/5ea7928b-4985-4700-8551-90477a84df40

https://github.com/user-attachments/assets/91385ac4-714c-4a16-908b-1859ef1c78e2


https://github.com/user-attachments/assets/bf661d5c-b7b1-4876-8469-2e11dd95b232



https://github.com/user-attachments/assets/d32f3abd-2986-4fbf-83a2-be287f0185a7
