# 远征日志 — 项目说明（给未来的我 / 未来的 Claude 看）

一个纯前端的学习积分 / 奖励兑换小工具，帮 Yijia 把 AI 转型学习计划（ARENA、PL-300、Python 练习、自建项目、求职、规划复盘）游戏化：做一件事记一次积分，攒够积分兑换真实奖励。

**技术栈**：纯静态 HTML/CSS/JS（无构建步骤，无框架）+ Firebase（Auth 登录 + Firestore 数据库）+ GitHub Pages 托管。数据只存在 Yijia 自己的 Firebase 项目里，不经过 Claude 或任何第三方；手机和电脑用同一个 Google 账号登录，实时同步。

## ⚠️ 改动日志规则（每次都要遵守）

**每次改动（代码、课程内容、数据结构、配置）都要在 [`CHANGELOG.md`](CHANGELOG.md) 最上面记一笔**，写清楚：日期、一句话标题（和 commit 说明一致）、用户能看到的变化、改了哪些文件 / 数据结构、需要注意的事（迁移、要手动做的操作、已知问题）。没记日志的改动不算完成。

**出新课程 / 补章节 / 重写旧章节**：先读 [`docs/COURSE_AUTHORING.md`](docs/COURSE_AUTHORING.md) 第「〇」节（**现行的出课格式 v3**：每节怎么写、渲染规则、质量检查、脚本写法），再按后面的流程做，工具在 `tools/course/`。

## 学习顺序（十四门课，分必修 / 选修 / 方向课）

页面「我的课程」按三组显示：**必修**（想自己开始做研究必须有的基础）、**选修**（按需学）、**方向课**（选定方向后再学）。每张卡片上的「第 N 步」读 `course.json` 的 `order` / `order_note`，分组读 `tier`（`core` / `elective` / `track`），方向课另有 `track`（世界模型 / LLM / AI 安全）；小时数由各节 `minutes` 加总。

必修（目标：能读懂论文、能自己复现和做实验）

| 步骤 | 课程 | 约多久 | 说明 |
|---|---|---|---|
| 1 | `py-0` Python 软件基础（27 节） | 约 18 小时 | 后面所有课都要写代码 |
| 2 | `prob-0` 概率统计补漏（12 节） | 约 7 小时 | 概率、信息论（交叉熵） |
| 3 | `arena-0.0` ARENA 前置知识（45 节） | 约 27 小时 | 主线技术课：线性代数、PyTorch、工具 |
| 4 | `ml-0` 机器学习入门（24 节） | 约 15 小时 | 泛化、正则化、树模型、训练实践，全部 NumPy 从零实现 |
| 5 | `proj-a` 项目 A：Karpathy 反向传播与字符级语言模型（13 节，**占位**） | 约 11 小时 | ml-0 之后趁热做 |
| 6 | `dl-0` 深度学习主干（9 节，**u01 已上线**，其余占位） | 约 7.5 小时 | CNN、序列模型、Transformer |
| 7 | `proj-b` 项目 B：Karpathy 从零写 GPT（10 节，**占位**） | 约 8 小时 | dl-0 之后亲手敲出来 |
| 8 | `rs-0` 研究技能：读论文、复现与写作（7 节，**占位**） | 约 6 小时 | 从 ml-0 之后开始，一边学一边练 |

选修

| 步骤 | 课程 | 约多久 | 说明 |
|---|---|---|---|
| 18 | `gre-zr` 张巍GRE阅读机经（前200篇，40节413题） | 约13小时20分钟 | 每节5篇，建议20分钟；纯文字、保留原文高亮，整节提交看答案；复核更正1题、9题待核对不计分，11道选句自评；仅更正及争议题附核对说明，无截图；详见`docs/GRE_ZR_ANSWER_REVIEW.md`；生成：`tools/course/grzr/build.py` |
| 18 | `gre-zr-201` 张巍GRE阅读机经（第201–440篇，48节480题） | 约16小时 | 每节5篇、建议20分钟；纯文字、整节提交后核对；独立复核更正3题、16题不确定不计分，9道选句自评；仅更正及不确定题附说明，无截图；详见`docs/GRE_ZR_201_ANSWER_REVIEW.md`；生成：`tools/course/grzr201/build.py` |
| 19 | `gre-zq170` 张巍GRE数学170难题（13节，169道数学题） | 约4小时55分钟 | 6组12题21分钟＋15题26分钟，末尾7题13分钟补充；第170项为词汇提醒不计分；保留公式图表，整节提交后核对答案；169题已独立验算，57题另经程序复算，均与配套答案一致；详见`docs/GRE_ZQ170_ANSWER_REVIEW.md`；生成：`tools/course/grzq170/build.py` |
| 17 | `gre-zt` 张巍GRE填空机经（前100个Section，700题） | 约25小时 | Test 1–50，每个Section一节，每节7题；整节提交后看答案及全部选项中文释义，重做时隐藏释义，暂不附讲解；答案来自本地配套TXT，纯文字题目与选项；释义维护见`docs/GRE_ZT_OPTION_MEANINGS.md`；生成：`tools/course/grzt/build.py` |
| 17 | `gre-zt-101` 张巍GRE填空机经（第101–200个Section，700题） | 约25小时 | Test 51–100，每个Section一节，每节7题；整节提交后看答案及全部选项中文释义，重做时隐藏释义，暂不附讲解；答案来自本地配套TXT，纯文字题目与选项；释义维护见`docs/GRE_ZT_OPTION_MEANINGS.md`；提交后显示全部选项中文释义，重做时隐藏；生成：`tools/course/grzt/build.py` |
| 17 | `gre-zt-201` 张巍GRE填空机经（第201–286个Section，602题） | 约21.5小时 | Test 101–143（全书最后一部分），每个Section一节，每节7题；整节提交后看答案及全部选项中文释义，重做时隐藏释义，暂不附讲解；答案来自本地配套TXT，纯文字题目与选项；释义维护见`docs/GRE_ZT_OPTION_MEANINGS.md`；提交后显示全部选项中文释义，重做时隐藏；生成：`tools/course/grzt/build.py` |
| 9 | `dsa-0` 数据结构与算法（25 节） | 约 16 小时 | 研究本身不一定用，但申请 Master 常被当作先修 |
| 10 | `opt-0` 优化与进阶数学（8 节，**占位**） | 约 7 小时 | 读论文遇到推导时回来补 |
| 15 | `gre-v` GRE 核心词汇 S 级（30 节 × 40 词） | 约 25 小时 | 申请准备：「再要你命 3000」里同时在机经出现过的 1196 个词，乱序；中英释义、近/反义词、点音标发音、例句短文、每节 5 题；可与主线穿插学 |
| 15 | `gre-pw` GRE 常见词僻义（2 节：做题时遇到的 + 高频补充） | 约 50 分钟 | 申请准备：常见词在 GRE 里考的不常见意思；单词卡写常见意思 vs GRE 意思、完整例句（错题原句）+ 中文 + 出处；第 1 组随做题追加；数据 `tools/course/grepw/words.py`，生成：`tools/course/grepw/build.py` |
| 15 | `gre-vr` GRE Verbal 官方练习题（12 套 150 题） | 约 8 小时 | 申请准备：ETS 官方 Verbal 真题，阅读 / 文本补全 / 句子等价各低·中·高三套 + 混合 3 套；做完整套再「提交」才显示对错、官方解析和本套总结；生成：`tools/course/grvp/build.py` |
| 16 | `gre-vx` GRE Verbal 2025 年真题回忆（25 套 · 50 节 · 674 题） | 约 15 小时 | 申请准备：2025 年 1–4 月考场回忆真题的 Verbal 部分，每个 section 一节（12 题 18 分钟 / 15 题 23 分钟）；题目文字由 OCR 抽出显示（674 题全部提供文字；同时保留考场截屏 `courses/gre-vx/img/`，原图都留在「看原图」里），题型有单选 / 多选 / 选两个 / 多空填空 / 选句子（直接点选文章句子，自评不计分），做完整节再「提交」；答案来自原整理者的答案表，没有官方解析，个别答案可能有误；生成：`tools/course/grvx/build.py` |
| 17 | `gre-qx` GRE Quant 2025 年真题回忆（24 套 · 48 节 · 646 题） | 约 15 小时 | 申请准备：2025 年 1–4 月考场回忆真题的 Quant 部分，每个 section 一节（12 题 18 分钟 / 15 题 23 分钟）；题型有数量比较 / 单选 / 多选 / 数值填空（含分数），做完整节再「提交」；答案来自原整理者的答案表，没有官方解析；1 月 14 日那套的 Quant 答案表和题目对不上，未收；生成：`tools/course/grqx/build.py` |
| 15 | `gre-q` GRE Quant 官方练习题（7 套 150 题） | 约 5 小时 | 申请准备：ETS 官方 Quant 真题（算术 / 代数 / 几何 / 数据分析各一套 + 混合 3 套，原书没标难度）；题目和解析是 PDF 截图（`courses/gre-q/img/`），下面放作答区（数量比较 / 单选 / 多选 / 数值·分数填空），做完整套再「提交」；生成：`tools/course/grq/build.py`（切图脚本在 `tools/course/grq/extract/`） |
| 15 | `gre-aw` GRE 写作官方练习（3 节：Issue 3 题；Argument 2023 年起已不考，不收） | 约 2.3 小时 | 申请准备：ETS 官方 Analytical Writing 题目；页面里 30 分钟计时 + 打字（自动保存，存在 `studyNotes` 的 `…__essay` 文档 + 本机），写完才看官方评分标准、6–1 分样文和阅卷评语（英文原文）；生成：`tools/course/grw/build.py`（`extract.py` 从 PDF 文本层抽取）|
| 16 | `pl300-0` PL-300：Power BI 数据分析师认证备考（13 节） | 约 9.5 小时 | 求职与技能证明：按微软官方 PL-300 考试大纲的四个技能域整理，每节用 Python 模拟 DAX / Power Query 语义，最后用官方免费练习评估量起点；不影响主线 |
| 17 | `ba-0` BA 入门：一个项目从头到尾（10 节） | 约 7 小时 | 求职支持：业务分析师每一步做什么（找谁开会、问什么、写什么），用 SOC Automation 当对照案例；只引用 BABOK 概念；不影响主线 |
| 18 | `sql-0` SQL 实战：从会写到敢上岗（10 节） | 约 7.3 小时 | 求职与上岗准备：同一个演示库在浏览器里练 SQLite，覆盖查询、聚合、JOIN、子查询、窗口函数、改数据、排查对账，对照 Oracle / JDE，给出 SQL 证书路线，最后两节是面试实战（含进阶题）；不影响主线 |

方向课（选定方向再学）

| 步骤 | 课程 | 方向 | 约多久 | 说明 |
|---|---|---|---|---|
| 11 | `wm-0` 通往世界模型（25 节） | 世界模型 | 约 16 小时 | 强化学习、VAE、状态空间模型、Dreamer / JEPA |
| 12 | `proj-c` 项目 C：从零搭一个世界模型（9 节，**占位**） | 世界模型 | 约 7.5 小时 | wm-0 之后做 |
| 13 | `llm-0` 大语言模型专项（6 节，**占位**） | LLM | 约 5 小时 | |
| 14 | `safety-0` AI 安全入门（6 节，**占位**） | AI 安全 | 约 5 小时 | 配合 ARENA 可解释性 |

**每个小节不超过 50 分钟**（整节在小节边界拆成 2–4 个，进度和积分按小节算，每个小节有自己的「想一想」和 2–5 道小测验）。顺序是建议，改动方法见 `docs/COURSE_AUTHORING.md` 第 0.6 节。

## 下回怎么开始（接手的人先读这一节）

当前状态（2026-10-09）：py-0、prob-0、arena-0.0、ml-0、dsa-0、wm-0 已有内容，`gre-v`（GRE 核心词汇，30 节，用 `tools/course/grev/build.py` 生成）、`gre-vr`（GRE Verbal 官方练习题，12 套，`practice: true`，用 `tools/course/grvp/build.py` 生成）、`gre-q`（GRE Quant 官方练习题，7 套，block 类型 `gre-qset`，用 `tools/course/grq/build.py` 生成）、`gre-vx`（GRE Verbal 2025 年真题回忆，50 节，同样用 `gre-qset`，用 `tools/course/grvx/build.py` 生成）、`gre-qx`（GRE Quant 2025 年真题回忆，48 节，用 `tools/course/grqx/build.py` 生成）、`gre-aw`（GRE 写作官方练习，3 节，block 类型 `gre-essay`，用 `tools/course/grw/build.py` 生成）、`pl300-0`（PL-300，13 节）和 `ba-0`（BA 入门，10 节）和 `sql-0`（SQL 实战，10 节）、`sql-case`（SQL 面试冲刺：速查 + Case Study 练习，7 节，block 类型 `sql-lab`，用 `tools/course/sqlcase/build.py` 生成）也已写好（均直接按 ≤50 分钟写），dl-0 的 u01「卷积神经网络」也已写好（直接按 50 分钟写，`direct: true`，用 `dump(..., n_questions=5)`），全部拆成 ≤50 分钟的小节；`proj-a`、`dl-0`（u02–u09）、`proj-b`、`proj-c`、`llm-0`、`safety-0`、`opt-0`、`rs-0` 是**占位课**（小节的 `file` 为空，用 `covers` 写这节要讲什么，页面显示「即将上线」）。

建议顺序（先问 Yijia 想先出哪个）：

1. 先读 `docs/COURSE_AUTHORING.md` 第〇节（尤其 0.8、0.9：代码块规则、**每个小节 ≤50 分钟**、测验题干里的代码必须放进代码块）和 CHANGELOG 最上面几条。**不要运行任何 git 命令**（会留下删不掉的 `.git/index.lock`）；少用子 agent（她要求，最多 3 个）。
2. 她还没有给奖励价格（东南亚近距离穷游约 2 个月、摩托车约 4–5 个月达到）。小节数从 62 涨到 134 以后积分涨得更快，要和 `LEVEL_STEP`（现为 800）、奖励价格一起重新对：先问她价格，再用 `js/core/study.js` 的积分规则估算。
3. 出占位课的内容，推荐顺序：`dl-0`（读论文和 ARENA 的底子）→ `proj-a`、`proj-b`（Karpathy 的 Zero to Hero，**先用 `tools/course/yt.py verify` 核实各集标题、时长、可否嵌入**；项目课不用 10 道测验的 v3 讲义格式，写成「看一段 + 敲代码 + 改动练习」，具体格式先跟她商量）→ `proj-c`（**先打开 `worldmodel-from-scratch`、`ankitmis/build-a-world-model-from-scratch`、`LearningWorldModels`、`le-wm` 等仓库核实质量和能否在 CPU 上跑，再选底子**，别凭搜索结果的简介下结论）→ `rs-0`、`llm-0`、`safety-0`、`opt-0`。
4. 出整节内容的流程：写整节（约 90–100 分钟）→ 复制到 `tools/course/whole/<课程>/` → `python3 tools/course/split.py <课程> [节号…]` 自动拆成 ≤50 分钟的小节 → `validate.py` → 浏览器里抽测运行块。要改内容时改整节，不要直接改拆出来的小节文件。
5. 其他待办：ml-0 和 py-0 新增的 u07–u09 在手机上的显示、公司网络能否访问 cdn.jsdelivr.net（网页运行 Python 需要）、各视频的实际内容都还没核实；NUS/NTU 的回复（提醒日期 2026-10-13）。

## 文件

- `index.html` — 主页面的 HTML 骨架（弹窗也在这里），不含样式和逻辑。左上角「📚 学习区」进入学习区
- `study.html` — **学习区**（独立页面），见下面「学习区」一节
- `journal.html` — **日记**（独立页面，和记录 / 学习区平行），见下面「日记」一节；`css/journal.css`、`js/journal/main.js`、`js/data/journal.js`、`js/core/journal.js`
- `map.html` — **城邦**（项目地图：3D 小游戏，每个项目一条从首都往外长的路，每步一座城，做完点亮），见 CHANGELOG 2026-10-07；`css/map.css`、`js/map/main.js`、`js/map/scene.js`、`js/data/map.js`、`js/core/map.js`
- `css/study.css` — 学习区专用样式
- `courses/` — 学习区的课程内容（JSON），**推送即发布**
- `css/base.css` — 所有页面共用：颜色变量（含深色模式）、登录页、按钮、弹窗、提示、庆祝动画
- `css/app.css` — 主页面专用：顶部状态栏、Tab、任务 / 奖励卡片、记录列表
- `js/` — 全部逻辑，浏览器原生 ES 模块（`<script type="module">`），**没有构建步骤**，推上去就能用。结构见下面「代码结构」
- `tests/core.test.js` — `js/core/` 纯逻辑的测试，跑 `npm test`（只需要装了 Node.js，不需要 npm install）
- `package.json` — 只用来声明 ES 模块和 `npm test` / `npm run serve` 两个命令，没有依赖
- `firebase-config.js` — Yijia 自己 Firebase 项目的连接信息（apiKey 等，不是密钥，允许公开）
- `firestore.rules` — Firestore 安全规则的存档（**真正生效的是 Firebase 控制台里的那份**，改规则要去控制台发布，然后同步回这里）
- `README.md` — 这份文件
- `CHANGELOG.md` — **改动日志**，从第一版到现在每次改了什么（最新在上）
- `docs/COURSE_AUTHORING.md` — **出课流程与格式**：现行的 v3 格式、怎么选视频、写内容、出测验、检查、验收（下次出课先读它）
- `tools/course/` — 出课工具（Python，不参与网页运行）：`yt.py` 搜索 / 核实 YouTube 视频，`unitlib.py` 写章节的辅助函数和检查，`validate.py` 检查所有课程，`unit_template.py` 新章节模板

**线上地址**：`https://rosiegrandfather.github.io/quest-log/`
**本地路径（Yijia 电脑上）**：`C:\projects\quest-log-project\quest-log-project\quest-log`（挂载后是 `$HOME/mnt/quest-log/`）

---

## 项目里有什么功能（现状）

### 1. 顶部状态栏
- 连续打卡天数（🔥 streak，`computeStreak()`）
- 等级名 + Lv.数字 + 经验条（`levelInfo()`，见下面「等级系统」）
- 经验条（纯进度条，之前的魔杖挥舞特效已按用户要求移除，不要再加回来）
- 三个统计数字：可用积分 / 累计获得 / 记录次数
- **每日上线奖励**：每天第一次打开（登录状态下）自动 +5 分（`DAILY_LOGIN_POINTS`，`ensureDailyLoginBonus()`）。写进 `log` 集合，文档 ID 固定为 `daily-YYYY-MM-DD`，用事务保证多设备同时打开每天也只加一次；页面跨零点或从后台切回时会补发。`category:'daily'` 的记录计入积分和连续打卡天数（每天上线就算连续），但**不计入「记录次数」**。

### 2. 「记录」Tab —— 任务（像奖励商店一样的卡片式）
- 按板块分组显示任务卡片。**板块全部存在数据库 `sections` 集合里**（代码里没有写死的板块了），按 `ts` 排序
- 每张卡片：自动分配的小图标（`iconForTask()`，图标库是 `TASK_ICONS`，10 个通用学习/成就主题图标）+ 任务名 + 积分
- 卡片按钮：**编辑**（弹窗改名称/类别/积分）、**删除**（点一下变"确认删除？"，4 秒内再点才真删）、**完成 ✓**（点了弹二次确认 → 确认后写入一条 `log` 记录并弹庆祝弹窗+撒花动画，文案："你太棒了！完成了一次「XX」任务 🎉 已添加 X 积分！"）
- **板块管理**：底部「＋ 添加自定义板块」新建板块；每个板块标题右侧有「改名」「删除板块」（删除同样要点两次；板块里还有任务时不让删）。空板块也会显示。万一有任务找不到所属板块，会显示在最后一个「未分类」组里（不可改名/删除）
- 底部「＋ 添加自定义任务」可以新增任务，**积分允许填 0**（比如"心安理得摸鱼"类的 0 分任务，用户明确要求过）
- 新用户首次登录：`ensureUserData()` → `seedNewUser()` 把 `SEED_SECTIONS` / `SEED_TASKS` / `SEED_REWARDS` 写进这个用户自己的数据库（3 个板块：精神食粮 / 身体 / 生活，每个 2 条任务；4 个通用奖励）。之后只读数据库，改代码里的模板不影响已有用户
- 下面还有「最近记录」列表（`renderRecent()`）

> 旧版本的「记录一次学习」表单弹窗（`openLogModal` / `submitLogEntry` 那套）已经彻底删除。要恢复"手动填表单记录"得重新写。

### 3. 「奖励商店」Tab
- 三档：小奖励 / 中奖励 / 大奖（`TIER_META`），新用户默认奖励见 `SEED_REWARDS`（奶茶/咖啡、看电影、买小东西、一次旅行）
- 每张卡片：自动分配的小图标（`iconForReward()`，图标库 `REWARD_ICONS`，10 个通用魔法/奇幻主题图标——魔杖、药水瓶、咒语书等，**同样是为了避开哈利波特商标图案而设计的通用款**）+ 名称 + 所需积分 + 攒够进度条
- 兑换：点"兑换"→ 二次确认弹窗 → 确认后从 `log` 里写一条 `spend` 记录 → 弹庆祝弹窗+撒花动画（"「XX」奖励已兑换 🎉 已扣除 X 积分。奖励商店欢迎下次光临！"）
- 编辑/删除跟任务同一套交互
- 「＋ 添加自定义奖励」可以新增奖励，**积分同样允许填 0**

### 4. 「历史」Tab
- 所有记录按日期分组显示（`renderHistory()`）

### 5. 等级系统
`LEVELS` 提供 20 个称号，按累计获得的总积分计算（兑换奖励不扣）。首次升级需 1600 XP，之后每次比上一次多需 800 XP：Lv.1(0) → Lv.2(1600) → Lv.3(4000) → Lv.4(7200) → Lv.5(11200)。4030 XP 刚进入第 3 级；初期按每天约 240 XP，约一个月升三级，之后逐渐放慢。超过第 20 级后保留最后一个称号，继续使用递增曲线，不封顶。参数见 `js/core/levels.js` 的 `LEVEL_FIRST_STEP` 和 `LEVEL_STEP_GROWTH`。

### 5b. 日记（`journal.html`）
- 主页面右上角「📔 日记」进入。**每天一页**：第一次打开当天就是空白的一页，当天再进来打开的还是同一页；一页分五块：**身体 / 心情 / 学习 / 工作 / 想说的**（`JOURNAL_SECTIONS`，哪块空着都行，输入框随内容自动变高），想写多少写多少，停手 0.8 秒自动保存；输入框提示语固定为 "What's on your mind today?"（`PLACEHOLDER`）
- **今天记录就自动 +5 分**（保存的内容去掉空白后不为空）（`log` 里 `journal-YYYY-MM-DD`，category `journal`，用 `awardOnce` 所以每天只发一次，手机电脑同时写也只一次）。清空再写、反复修改都不会重复发；只发「保存的日期就是今天」的，补写 / 修改以前的日记不加分
- 页面开着跨过零点会先存好旧的一页再翻到新的一页；**月历默认收起**，点页面右上角「🗓 历史记录」才展开（选了日期自动收起，不占版面）：写过日记的日子有圆点，点任意一天（今天以前）打开那天的日记看和改，‹ › 切换月份（按月读取，`loadJournalMonth`），「回到今天」回来；没写过的日子打开是空白页，可以补写
- 页头「连续写 N 天」是日记自己的连续天数（今天还没写时从昨天往前数）；主页面的连续打卡 / 积分 / 历史会照常包含日记的 +5
- **连续写日记有隐藏的小惊喜**（页面上不提前显示，到了才弹出）：第 3 天 +5、7 天 +15、14 天 +20、21 天 +30、30 天 +50、50 天 +50、66 天 +66、100 天 +100、200 天 +100、365 天 +200（`JOURNAL_STREAK_BONUS`，第一个月额外共 120）。在当天第一次拿到 +5 时计算，`log` 里 `journalstreak-日期-天数`（category `journalstreak`，小标签「日记连续」），同一天不会重复发，断签后重新连到同一天数会再发。要改金额只改 `js/core/journal.js` 里那张表
- 日记正文只存在 `users/{uid}/journal/{YYYY-MM-DD}`（`dateISO`、`sections`：`body`/`mood`/`study`/`work`/`free` 五块、`text`：把有内容的块拼成一份方便搜索、`createdAt`、`updatedAt`；老版本只有整段 `text` 的文档读出来归到「想说的」，`entryFromDoc`），不会进 `log`，`log` 里只有一条「写日记 +5」；安全规则对整个 `users/{uid}/**` 已经是只有本人能读写，不用改规则
- 日记页打开时同样会发每日签到奖励
- **每日弹窗**：页面右上角「💌 每日弹窗」，写一段自己想每天看到的话（提醒、目标、鼓励都行，最多 2000 字，保留换行）。之后**每次打开日记页**（登录后）都会先弹出来，点「知道了」关掉，点「编辑」修改；清空保存就不再弹出。只有一份、不分日期，不加分。存在 `users/{uid}/meta/journalNote`（`text`、`updatedAt`，`loadJournalNote` / `saveJournalNote`）；编辑时点遮罩或按 Esc 不会关闭，避免没保存的字丢掉

### 6. 学习区（`study.html`）
独立页面，只放学习内容。学完 / 测验达标 / 连续学习的积分自动写进同一个 `log`，回主页面积分、历史、🔥 连续打卡都会更新。
- 页面：课程列表 `#/` → 章节列表 `#/c/课程id` → 学习页 `#/c/课程id/u/章节id` → 测验 `…/quiz` → 回顾 `…/review`
- 章节不锁顺序；已学（绿色 + ✓）、未学（编号）、即将上线（半透明，`file` 为 null）一眼能分出来
- 学习页内容块：文字（Markdown + KaTeX 公式）、视频（YouTube / B站 嵌入 + 「在 XX 打开」备用链接）、图片、「想一想」折叠题、关键词表；讲义课底部「学完了 ✓」；练习课点击「提交」即记录成绩并学完，首次完成按课时奖励积分（15分钟为30分），直接弹出完成奖励，无第二个完成按钮
- **积分规则**（`js/core/study.js`，有测试）：
  - 学完一节按时长给分，每节只一次（log 文档 ID `study-{课程}__{章节}`）：45 分钟 = 100 分，按比例折算后四舍五入到 10 分（`unitPoints()`），例如 15 分钟 30 分、30 分钟 70 分；最少 10 分，最多 100 分（超过 45 分钟也只算 100，所以出课尽量不超过 45 分钟，50 分钟也可以）；课节没写 `minutes` 按 45 分钟算。改规则前已经发出的积分不变
  - 测验可无限重做；**第一次**达到 80 分 +50（`quiz-{课程}__{章节}`），当时跳过、之后补做达标也算
  - 连续学习：只有「当天首次学完了一节新章节」才算有效学习日。每满 7 天 +100；第 30 天 +500（只一次）；第 100 / 200 / 300 天各 +500；第 365 天 +1000。每次都有庆祝弹窗（`studystreak-{日期}-{天数}-{分值}`）
  - 同一天学完 3 节新章节：额外 +100，每天只一次（`studyday-{日期}`，category `studyday`），第 3 节的庆祝弹窗里会显示；前两节会提示「今天已学完 N 节」
  - 学习记录（category `study` / `quiz` / `studystreak`）也算主页面的 🔥 连续打卡
- **可运行的 Python 代码块**：学习页里的 ```python 块有「▶ 运行」，可以改代码再跑（Shift+Enter 也行），同一节里前面的块定义的变量后面能用，「清空变量」可重来；块末尾的真实输出显示成「预期输出」。用的是浏览器里的 Python（Pyodide，`js/study/runner.js` + `pyworker.js`，放在 Web Worker 里，死循环可点「停止」），第一次运行要从 cdn.jsdelivr.net 下载约 10 MB，之后浏览器缓存；支持 numpy，没有 torch / matplotlib。读写真实文件、子进程、装包的块写成 ```python-static，只显示。写法规则见 `docs/COURSE_AUTHORING.md` 0.8
- 笔记：每节一篇，点右下角「📝 笔记」弹出，停止输入 0.8 秒自动保存，只有本人可见
- 学习区打开时同样会发每日签到奖励

#### 课程内容怎么加 / 改
> 完整流程见 [`docs/COURSE_AUTHORING.md`](docs/COURSE_AUTHORING.md)；改完跑 `python tools/course/validate.py`。

课程是仓库里的 JSON，页面直接从网站读，**推送就上线**，不需要进 Firebase：
- `courses/index.json`：课程列表 `{"courses":[{"id","path"}]}`
- `courses/{path}/course.json`：`id`、`title`、`subtitle`、`source`（内容依据，链接）、`units`（`id`、`title`、`en`、`minutes`、`file`——还没写好的节 `file` 为 null）
- `courses/{path}/{file}`：一节的内容：`objectives`（学完能做到什么）、`blocks`、`references`、`quiz.questions`（`q`、4 个 `options`、`answer` 为正确选项下标、`explain`）
- block 类型：`text`（`md`）、`video`（`provider` 为 youtube / bilibili，`id`，可选 `start` / `end` 秒、`title`、`lang`、`minutes`）、`image`（`src`、`alt`、`caption`）、`think`（`q`、`a`）、`keywords`（`items`: [中文, English, 说明]）、`sql-lab`（浏览器里的 SQLite 练习：`db` 建表数据文件、可选 `case` 表说明、`items` 题目或示例，有 `answer` 的可「检查答案」自动判题；字段说明见 `js/study/sqllab.js` 开头，引擎是 sql.js，从 cdn.jsdelivr.net 加载）
- 公式用 `$...$` / `$$...$$`；JSON 里反斜杠要写两个（`\\sigma`）
- **ARENA 课程不放原文**（ARENA 仓库没有开源授权）：按他们的大纲和知识点、参考链接自编中文讲解，关键词标英文，每节附原文链接
- 视频链接加进课程前要核实存在、可嵌入（YouTube 可用 `https://www.youtube.com/oembed?url=…` 查，返回 200 即可嵌入）；公司网络会拦 B站，B站 编号请在手机上确认
- 已上线：**ARENA 0.0 全部 15 节**（2026-09-28）；**补基础三门课**（2026-10-03，`prob-0` 概率统计、`dsa-0` 数据结构与算法、`py-0` Python 软件基础）`prob-0` 全 6 节、`dsa-0` 全 11 节、`py-0` 全 6 节已写完（2026-10-03），大纲依据是大学公开课和开放教材，讲解自写。每节 = 学习目标 + 导读 + 1–3 个 YouTube 视频（均已用 oEmbed 核实可嵌入）+ 要点 + 3 个「想一想」+ 关键词表 + 10 道测验（正确答案分散在 A–D）+ 参考资料（链接已核实）
- 代码示例（第 10–15 节等）都在 Python 3.12 + numpy 2.5 + torch 2.14 + einops 0.8 上实际跑过，注释里的输出是真实输出；第 13–15 节的练习题是自编的，没有照搬 ARENA 的练习

---

## 数据结构（Firestore）

所有数据都在 `users/{uid}/...` 下面，按 uid 隔离，安全规则只允许本人读写自己的数据（规则原文见 `firestore.rules`，2026-09-28 用规则测试平台验证过：别的账号读取被拒绝）。子集合：

- `users/{uid}/log`：每条学习记录或兑换记录。字段：`kind`（'earn' 或 'spend'）、`category`、`label`、`amount`、`note`、`dateISO`、`ts`
- `users/{uid}/rewards`：奖励定义。字段：`name`、`tier`（small/medium/big）、`cost`、`active`、`ts`
- `users/{uid}/tasks`：任务定义。字段：`name`、`category`（= 所属板块在 `sections` 里的文档 ID）、`points`、`active`、`ts`
- `users/{uid}/sections`：板块。文档 ID 就是板块 id。字段：`label`、`ts`（排序）、`short`（可选，历史记录小标签用的简称；老板块迁移时带上，改名后删除，之后标签显示全名）
- `users/{uid}/studyProgress/{课程}__{章节}`：测验成绩。`quizAttempts`、`quizBest`、`quizPassed`、`lastAttempt`（`answers` 数组、`score`、`ts`）、首次学完时的 `completedISO`。**「是否学完」以 log 里有没有 `study-…` 记录为准**
- `users/{uid}/studyNotes/{课程}__{章节}`：笔记 `text`、`updatedAt`
- `users/{uid}/vocabMarks/{课程}__{章节}`：词汇课每个词的「会 / 不会」，`marks`（`{词:'know'|'unknown'|''}`）、`updatedAt`；以后可按 `unknown` 汇总成「不会的词」表
- `users/{uid}/meta/journalNote`：日记页的每日弹窗，`text`（自己写的那段话，空串 = 不弹）、`updatedAt`
- `users/{uid}/journal/{YYYY-MM-DD}`：日记，`dateISO`、`sections`（五块）、`text`（拼起来的一份）、`createdAt`、`updatedAt`（有内容时 `log` 里另有 `journal-日期`，+5 分）
- `users/{uid}/meta/app`：`schemaVersion`（当前为 2）、`migratedAt`。`ensureUserData()` 看到版本已是最新就什么都不做

**2026-09 数据迁移（schemaVersion 1 → 2）**：老版本板块写死在代码里。老账号登录时 `migrateLegacySections()` 会：① 把原来 7 个板块（arena/pl300/python/project/job/review/custom，见 `LEGACY_SECTIONS`）用**原 id 当文档 ID** 写进 `sections`（已存在的不覆盖），所以老任务/老记录的 `category` 不用改；②把上一版自定义板块留下的 `'sec_'+文档ID` 格式的 `category`（任务和 log 里都有）统一去掉前缀。每一步都可以重复执行，完成后写 `meta/app`。`log` 里的 `category` 还可能是 `'reward'`（兑换）或 `'daily'`（签到），小标签见 `CAT_SHORT`。

积分/等级/连续打卡都是前端根据 `log` 集合实时算出来的（`computeStats()` / `levelInfo()` / `computeStreak()`），不是存好的字段。

---

## 代码结构

依赖方向：`core`（纯逻辑，不碰浏览器和 Firebase，可以测试） ← `data`（读写 Firebase） ← `ui` / `app`（界面）。以后的学习区页面（`study.html`）可以复用 `core` / `data` / `ui`。

```
js/
├─ firebase.js          初始化；auth、fs、FieldValue；userCols(uid) 返回 users/{uid}/ 下所有集合
├─ core/                纯逻辑
│  ├─ constants.js      SEED_*（新用户模板）、LEGACY_SECTIONS（老账号迁移）、SCHEMA_VERSION、
│  │                    CAT_SHORT、DAILY_LOGIN_POINTS、TIER_META、TIER_ICON_COLORS
│  ├─ levels.js         LEVELS 等级表 + levelInfo()
│  ├─ stats.js          computeStats() / computeStreak()（都接受可选的 now，方便测试）
│  ├─ dates.js          localISO() / fmtDateLabel()
│  ├─ icons.js          REWARD_ICONS / TASK_ICONS + 按 id 哈希分配图标
│  └─ html.js           escapeHTML()
├─ data/
│  ├─ userData.js       ensureUserData()：新用户写模板 / 老账号迁移，写 meta/app
│  ├─ awards.js         awardOnce(logCol, docId, entry)：固定文档 ID + 事务，保证只加一次分
│  └─ dailyBonus.js     每日签到（用 awardOnce）
├─ ui/
│  └─ common.js         showToast、openCelebrate(html)、closeOnBackdrop、makeConfirmDelete（点两次才删）
└─ app/                 主页面
   ├─ main.js           入口：登录 → ensureUserData → 实时订阅 → render；签到定时检查
   ├─ state.js          共享状态 S（uid、cols、logEntries、tasks、sections、rewards）
   ├─ render.js         render()：状态栏、最近记录、历史，再调各 Tab 的渲染
   ├─ tasks.js          记录 Tab：任务卡片、完成确认、任务增改删
   ├─ sections.js       板块增 / 改名 / 删
   └─ rewards.js        奖励商店 Tab：卡片、兑换确认、奖励增改删
js/core/journal.js      日记规则：JOURNAL_POINTS、hasContent、journalStreak、previewText
js/data/journal.js      日记读写 + 当天首次有内容 +5（awardOnce）
js/journal/main.js      日记页：每天一页、自动保存、跨零点翻页、月历（monthGrid / shiftMonth）
js/core/study.js        学习区规则：积分常量、scoreQuiz、studyStreak、streakBonuses
js/data/study.js        completeUnit / submitQuiz（都用 awardOnce）、笔记读写
js/study/               学习区页面
   ├─ main.js           入口：登录 → 订阅 study 记录和测验进度 → 按 # 路由渲染
   ├─ views.js          各界面（课程 / 章节列表 / 学习页 / 测验 / 回顾）；进度变化时只刷新学习页底部，不打断阅读和视频
   ├─ content.js        读 courses/ 下的 JSON（带缓存）
   ├─ render-content.js 内容块 → HTML；Markdown 用 marked，公式用 KaTeX（study.html 从 jsDelivr 引入）
   ├─ notes.js          笔记抽屉 + 自动保存
   └─ state.js          学习区共享状态 T
```

**本地预览**：ES 模块不能双击 `index.html` 用 `file://` 打开（浏览器会拦），要在项目目录跑 `npm run serve`（即 `python -m http.server 8000`），再打开 `http://localhost:8000`。注意 Google 登录要求域名在 Firebase 控制台 → Authentication → 设置 → 已授权网域 里，`localhost` 默认就在。

## ⚠️ IP / 版权注意事项

Yijia 喜欢哈利波特主题，多次要求"魔法/巫师"风格的视觉效果（图标、进度条动画等）。**已经明确讨论过并达成共识**：可以做同一氛围的通用奇幻/魔法元素（魔杖、药水瓶、星光、咒语书……），但**不能照抄哈利波特具体的商标视觉设计**（金色飞贼的球+翅膀造型、院徽、闪电疤痕、角色形象等）。以后再加类似的视觉元素，延续这个原则就行，不需要每次都重新问。

---

## 部署 / 怎么改代码立即上线

用的是 GitHub Desktop（不是命令行 git）。流程：
1. 在这台电脑上改代码（`index.html` / `css/` / `js/`，无论是 Yijia 自己改，还是让 Claude 直接改本地文件）
2. 打开 GitHub Desktop，仓库选 `quest-log`，能看到 `Changes` 里列出改动的文件和具体 diff
3. 左下角填一句 commit 说明 → 点 `Commit to main`
4. 点顶部的 `Push origin`，大概 30-60 秒后 GitHub Pages 自动重新部署
5. 浏览器强制刷新（Ctrl+Shift+R）就是最新版本。**推送后别马上登录测试**：GitHub Pages 部署要 1-2 分钟，浏览器还会缓存旧文件约 10 分钟，这段时间打开的可能还是旧版（2026-09-28 踩过：用旧版登录的新账号被写进了旧模板）

## Firebase 项目信息

- Firebase 项目：`yaz-quest-log`（Firestore 数据库选的是新加坡 `asia-southeast1`，标准版）
- 登录方式：仅 Google 登录（`firebase.auth.GoogleAuthProvider`）
- Firestore 安全规则：原文见仓库里的 `firestore.rules`。**改规则要去控制台粘贴并点"发布"才生效**（之前踩过一次"粘贴了但没发布"导致 `Missing or insufficient permissions` 的坑），发布后同步更新 `firestore.rules`

---

## 给下一次接手的 Claude 的话

先读这份 README，再按「代码结构」找到要改的模块。改完：
1. `node --check` 检查改过的 JS 文件，`npm test` 跑核心逻辑测试
2. 涉及界面或数据读写的改动，用假的 Firebase（内存实现 compat SDK 用到的那部分接口）在浏览器里实际跑一遍——Yijia 的真实 Firebase 我们连不上，也不该在真实数据上试
3. 涉及数据结构变化的，要考虑老账号迁移（参考 `ensureUserData()` + `SCHEMA_VERSION` 的做法，每一步都要能安全重复执行）
4. **在 `CHANGELOG.md` 最上面记一笔**（见上面「改动日志规则」）
5. 让 Yijia 自己 commit → push（她用 GitHub Desktop / 网页，不需要 Claude 推送）

已知历史 bug：2026-09-28 之前「＋ 添加自定义奖励」会把点击事件当成要编辑的奖励传进弹窗，导致新奖励存成空档位（`tier:''`）、页面上不显示。已修复；`renderRewards()` 会把空档位的奖励放进小奖励里显示，编辑一次就能改成正确档位。
