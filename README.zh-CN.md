# Open Inquiry Kit（v3.0.0）

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24684471.svg)](https://doi.org/10.5281/zenodo.24684471)

[English](README.md) · **中文文档** · [中文指南 (PDF)](guide/开放问题研究使用指南.pdf) · [English Guide (PDF)](guide/USER_GUIDE.pdf) · [FQH 实战案例](showcase/fqh-letter/) · [验证套件](VALIDATION.zh-CN.md) · [更新日志](CHANGELOG.md) · [MIT 许可](LICENSE)

**项目级开放研究工作流、命题依赖治理与模块化科学出版技能包（`$open-inquiry`）**——面向理论推导、数学/算法构造、理论物理、小规模经验数据分析、对抗性文献定位以及出版级论文写作。

研究方法由问题本身决定；作者始终掌握原始科学问题、不可放宽的硬条件、预算上限与最终发表决策。

---

## 核心研究闭环

```mermaid
flowchart TD
    A["原始科学问题"] --> B["结构探索与判别"]
    B --> C["取得实质性结果"]
    C --> D["验证结果与适用范围"]
    D --> E{"是否存在显著提高科学价值的下一步？"}
    E -->|有且预算允许| F["机制、刚性、分类或物理实现"]
    F --> B
    E -->|没有或达到预留线| G["最终审计与交付"]
```

1. **立题与结构探索（`A → B`）**：在 `problem-card.md` 中固定原始问题、量词、硬条件与预算；围绕未固定自由度、表征/对偶切换与跨领域工具迁移展开判别性探索；遇阻时定位第一处失效蕴含并做结构性转向，而非盲目重复试错。
2. **取得结果并核验适用范围（`C → D`）**：对承重步骤执行冷重建与对抗挑错，通过 `inquiry/claims.json` 追踪引理与证据的传递依赖，并用 SHA-256 原子检查点固化阶段性进展。
3. **价值驱动的纵深深化（`D → E → F → B`）**：在固化已得答案的前提下，判断进一步揭示**机制、刚性、分类边界或物理/算法实现**能否显著提升科学价值；若值得且预算允许，则带着更尖锐的子问题进入下一轮探索与判别。
4. **最终审计与三轨交付（`E → G`）**：触及交付预留线或完成预定目标时，按需选择 **Option A**（单栏讨论稿 PDF）、**Option B**（期刊/arXiv LaTeX 与 Letter + 独立 SM）或 **Option C**（对抗创新审查后的文献定位与创新性专报 PDF）。

---

## v3.0.0 核心进化亮点

- **补齐完整科研迭代闭环**：新增[自主发现](skills/open-inquiry/references/discovery.md)、[持续攻坚](skills/open-inquiry/references/persistence.md)与[结果深化](skills/open-inquiry/references/deepening.md)三大模块，并在 [tests.md](skills/open-inquiry/references/tests.md) 中明确分离探索（Explore）、判别（Discriminate）与确认（Confirm）三档证据标准。
- **命题依赖图与 Schema 3 三态解耦**：新增 [`claims.py`](skills/open-inquiry/scripts/claims.py)（`affected` / `ack` / `check`）自动拦截环依赖、非法跨态依赖与多层证据过期；检查点将 `status`、`audit`、`delivery` 拆为独立硬校验枚举（支持为边界清晰的 `OPEN` 目标完成 `DELIVERED` 交付并记录 `stop_reason`）。
- **原生 Windows + POSIX 跨平台日志与防回滚保护**：`journal.py` 新增 Windows 原生字节锁（`msvcrt`）并与 POSIX `flock` + `fsync` 并行；引入 `.research-journal/HEAD` 高水位标记，即使最新检查点整份丢失或损坏也能触发 `RECOVERY_PENDING_CONFIRMATION` 挂起旧授权。
- **强模块化写作契约与反防御约束**：重写 [`writing.md`](skills/open-inquiry/references/writing.md)，确立 Module A–I 逐节契约（职责、内部槽位、上下游交接、明确禁区与验收门禁）、7 条针对 GPT 防御性写作与 AI 腔的硬约束、段落级三槽微架构及四遍精修流水线。
- **三轨出版与交付（Option A / B / C）**：内置 Markdown → PDF 讨论稿渲染器（**Option A**）、升级版期刊/arXiv LaTeX 与 Letter 规范（**Option B**），以及全新 **Option C**（[`profiles/Positioning.md`](skills/open-inquiry/profiles/Positioning.md)）——在对抗创新审查后输出含 P3 前人路线思维导图+矩阵、P5 四级先例 vs 新贡献可视化图+拆账表与审稿问答的深度定位 PDF 专报。

完整变更与迁移指南见 [CHANGELOG.md](CHANGELOG.md)。

---

## 快速开始

在解压后的工具包根目录运行。安装器、检查点日志与命题依赖脚本仅依赖 **Python 3.10+ 标准库（原生支持 Windows 与 POSIX）**；Windows 下可将 `python3` 换为 `python`。

```bash
# 安装技能并生成中文题目卡模板（英文模板可去掉 --lang zh）
python3 install.py ../my-inquiry --with-card --lang zh
```

技能将安装至目标项目的 `.agents/skills/open-inquiry/`（其他项目路径可指定 `--target .claude/skills`），历史案例与测试套件保留在工具包内不污染研究目录。

编辑项目内的 [`problem-card.md`](examples/problem-card.template.zh-CN.md) 写明核心问题、硬条件、判定标准、预算与读者（也可先用[方差练习](examples/problem-card.md)熟悉流程），打开客户端后按需选用入口指令：

| 场景 | 启动指令 |
|---|---|
| **开始研究** | `使用 $open-inquiry，按 problem-card.md 开展研究。保持原始目标和硬条件不变，探索竞争机制并做判别检验；遇阻时定位第一处缺口并做结构性转向；拿到实质结论后，若机制、刚性、分类或实现方向能显著提升科学价值且预算允许，则继续深化。留出审计与交付预算。` |
| **中断后接续** | `使用 $open-inquiry，核验检查点、工作区变动、运行中任务与剩余预算，从上次成立的结论接着推进，并说明什么新证据值得重开此前搁置的路线。` |
| **只改稿 / 仅精修** | `使用 $open-inquiry，按模块化写作流程重写所附稿件的摘要、引言、讨论与结论。面向懂本领域基础但未看过笔记的读者，清除防御性垫话与碎句电报风，保留改变结论的硬条件与证据位置，直接交付改好的正文。` |
| **Option C 文献定位专报** | `使用 $open-inquiry 并加载 Option C（profiles/Positioning.md）。对照已核实原始文献完成对抗性创新与优先权审查，交付独立 PDF 专报：展开开放问题溯源与痛点、P3 前人路线思维导图与坐标表、为何之前没人做成、P5 先例 vs 新贡献四级可视化图与拆账表、痛点解决映射及硬核审稿问答。` |

一次性改稿与独立的 Option C 文献定位专报均无需新建研究日志。

---

## 架构与按需加载模块

单一技能 `$open-inquiry` 按当前阶段按需加载对应模块：

| 阶段 | 模块 | 核心职责 |
|---|---|---|
| **总控调度** | [SKILL.md](skills/open-inquiry/SKILL.md) | 识别立题、研究、接续、仅改稿/审稿与 Option A/B/C 交付路由，统一结论枚举 |
| **立题界定** | [scoping.md](skills/open-inquiry/references/scoping.md) | 将宽泛线索或文献方向收束为精确可检验的 `problem-card.md` |
| **自主发现** | [discovery.md](skills/open-inquiry/references/discovery.md) | 变动未固定自由度、切换表征/对偶、去名词跨领域借用工具并推导分离预言 |
| **理论与检验** | [theory.md](skills/open-inquiry/references/theory.md) · [tests.md](skills/open-inquiry/references/tests.md) | 固定量词、极限顺序与外引假设映射；区分探索、判别与确认三档证据 |
| **持续攻坚** | [persistence.md](skills/open-inquiry/references/persistence.md) | 遇阻定位第一处失效蕴含，保留有效成果，执行结构性转向 |
| **结果深化** | [deepening.md](skills/open-inquiry/references/deepening.md) | 评估机制区分、刚性、分类边界或物理/算法实现是否显著抬升科学价值 |
| **独立审计** | [audit.md](skills/open-inquiry/references/audit.md) | 冷重建 + 对抗挑错，并衔接对抗性创新与优先权审查 |
| **依赖与状态** | [claims.md](skills/open-inquiry/references/claims.md) · [state.md](skills/open-inquiry/references/state.md) | 命题 DAG 校验（`claims.py`）与跨平台原子检查点/防回滚恢复（`journal.py`） |
| **写作与验收** | [writing.md](skills/open-inquiry/references/writing.md) · [delivery.md](skills/open-inquiry/references/delivery.md) | Module A–I 写作契约、7 条反防御约束、四遍精修、视觉检查与五问冷读 |

---

## 三轨出版与交付选项（A / B / C）

可单独交付，也可“主稿（A 或 B）+ 配套文献定位专报（C）”组合交付：

| 交付选项 | 规范入口 | 交付形态与核心特色 |
|---|---|---|
| **Option A — 讨论稿 / 技术报告 PDF** | [pdf.md](skills/open-inquiry/references/pdf.md) · [`render_pdf.py`](skills/open-inquiry/scripts/render_pdf.py) | 本地单栏 UTF-8 Markdown → PDF，支持 KaTeX 公式、页边界与公式编号防碰撞检查、字体嵌入、页脚与书签。排版配置见 [guide/README.md](guide/README.md)，完整示范见[《初始衰减率相同，弛豫能慢多少？》](guide/写作示例.pdf)。 |
| **Option B — 期刊 / arXiv LaTeX 与 Letter** | [profiles/Letter.md](skills/open-inquiry/profiles/Letter.md) | 正式学术出版规范：首页低门槛入口、显眼章节层级、四段式机制讨论、真实栏宽矢量图检、引用角色分层审计、带 Claim-to-Proof 索引的独立 Supplemental Material 与干净隔离编译验收。 |
| **Option C — 文献定位与创新性专报 PDF** | [profiles/Positioning.md](skills/open-inquiry/profiles/Positioning.md) | 对抗创新审查后的深度专报（P1–P7 七大模块）：问题谱系与痛点由来、**P3** 前人路线思维导图（`.svg`）+ 精确停驻线坐标表、障碍解剖（为何之前没人做成）、**P5** 四级先例 vs 新贡献可视化图（`.svg`）+ 拆账表、痛点解决映射、硬核审稿问答与原始文献账本。 |

---

## 实战案例与验证套件

### 1. 前沿理论物理 Letter 实战（[`showcase/fqh-letter/`](showcase/fqh-letter/README.md)）

围绕 $\nu = 1/3$ Laughlin 分数量子霍尔相六阶引导中心结构因子猜想（固定四阶剪切 $s_4 \ge 1/12$ 下 $s_6 \le 5/144$），并列收录 **Open Inquiry Kit v2.1.1 自主直出基线**与**作者完全重写的 2026-12-15 修订版正文及补充材料**：

> **AI 使用声明**：早期草稿由 `GPT-6.2 Astra` 在 *Open Inquiry Kit* **v2.1.1** 工作流中辅助生成（归档于 [Zenodo: 10.5281/zenodo.24684472](https://doi.org/10.5281/zenodo.24684472)）。**修订版主文 Letter（[`main.pdf`](showcase/fqh-letter/final-letter/main.pdf)，6 页）与补充材料（[`supplement.pdf`](showcase/fqh-letter/final-letter/supplement.pdf)，31 页）均由作者（Hongyi Liu，西湖大学理学院）重新完全撰写**，新增高斯屏蔽库仑势排除定理、修订全部证明与配图，并独立核验全部代数与有限球面计算；**作者对新版正文与补充材料的全部科学内容承担完全责任**。`GPT-6.2 Sol` 与 `Gemini 4 Neon` 参与了审校、编辑以及核验/绘图脚本修订。本稿未经同行评审，REVTeX `prb` 仅作排版格式使用。

| 阶段 | 随附文件 | 核心科学产出 |
|---|---|---|
| **阶段 1：v2.1.1 自主直出基线** | [baseline main.pdf](showcase/fqh-letter/baseline-autonomous/main.pdf)（5 页）· [supplement.pdf](showcase/fqh-letter/baseline-autonomous/supplement.pdf)（15 页） | **Open Inquiry Kit v2.1.1**（`GPT-6.2 Astra`）自主直出结果：证明固定双圆剪切权重的等谱准局域反例族（$s_4 = s_4^0 + \epsilon$，$\Delta s_6/R^4 \to \epsilon/24$）与应变空间 $(U,V)$ 伸缩律，同时保持全部对称扇区有限球面能谱完全一致。 |
| **阶段 2：作者完全重写修订版（2026-12-21）** | [main.pdf](showcase/fqh-letter/final-letter/main.pdf)（6 页）· [supplement.pdf](showcase/fqh-letter/final-letter/supplement.pdf)（31 页）——作者自写修订版，仅收录编译 PDF（LaTeX 源码不随包发布） | **正文与 31 页补充材料均由作者完全重写并独立核验**：等谱固定剪切族（Secs. S1–S7）、$H_1$ 处普适六阶线性驻定定理（Secs. S8–S9）、正半定三体 $V_R$ 上穿与排斥环状二体 $A_0(R)$ 下弯解析解释前人数值（Secs. S10–S12）、精确饱和径向二体条件刚性及新增**高斯屏蔽库仑势排除定理** $s_4 > 1/12$（Sec. S14）、实空间计数窗口（Sec. S13）、有限球面弦长/测地检验（Sec. S15）与密度对孔径探测（Sec. S16）。 |

### 2. 迁移研究与自动化场景验证

- **加权环谱隙迁移研究（[`validation/transfer/`](validation/transfer/README.md)）**：跨会话检查点恢复（含中途 `UPDATE.md` 修订）、制图脚本与两页独立编译报告（[report.pdf](validation/transfer/report.pdf)）。
- **v3 场景快照（[`validation/v3/`](validation/v3/README.md)）**：5 组完整案例，覆盖构造性证明、不完整记录反驳、全称不可能证明与深化、开放问题规范交付与无日志改稿。

---

## 升级、检查点与一键复核

```bash
# 对比差异并原子升级已有项目（保留题目卡与研究日志）
python3 install.py ../my-inquiry --diff
python3 install.py ../my-inquiry --upgrade

# 在研究项目根目录核验检查点与命题依赖
python3 .agents/skills/open-inquiry/scripts/journal.py --root . status
python3 .agents/skills/open-inquiry/scripts/journal.py --root . verify
python3 .agents/skills/open-inquiry/scripts/journal.py --root . inspect
python3 .agents/skills/open-inquiry/scripts/claims.py --root . check
```

在工具包根目录运行全套自动化复核（详见 [VALIDATION.zh-CN.md](VALIDATION.zh-CN.md)）：

```bash
python3 validation/check_release.py
python3 validation/test_recovery.py
python3 validation/test_v3.py
python3 guide/build.py --check   # 可选：需配置 PDF 排版环境
```

---

## 引用与许可

本项目采用 [MIT 许可](LICENSE)。引用信息见 [`CITATION.cff`](CITATION.cff)：

```bibtex
@software{liu2026openinquirykit,
  author       = {Liu, Hongyi},
  title        = {Open Inquiry Kit: Autonomous Research, Evidence Review and Scientific Writing},
  version      = {3.0.0},
  year         = {2026},
  month        = dec,
  affiliation  = {Westlake University},
  license      = {MIT},
  url          = {https://github.com/Cannan-1/Open-Inquiry-Kit}
}
```
