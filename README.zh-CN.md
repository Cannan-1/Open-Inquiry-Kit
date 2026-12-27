# Open Inquiry Kit（v3.3.0）

[English](README.md) · **中文主页** · **[技术报告](ARCHITECTURE.zh-CN.md)** · [中文指南 (PDF)](guide/开放问题研究使用指南.pdf) · [写作示例 (PDF)](guide/写作示例.pdf) · [长任务手册](guide/长任务与复核.md) · [FQH 实战案例](showcase/fqh-letter/README.md) · [验证套件](VALIDATION.zh-CN.md) · [更新日志](CHANGELOG.md) · [MIT 许可](LICENSE)

`$open-inquiry` 是一套安装在研究项目本地的开放科研工作流与学术出版技能包，适用于理论推导、数学与算法构造、理论物理、小规模数据分析、文献创新审查以及学术论文写作。

研究方法由问题本身决定；作者掌握原始科学问题、硬条件、任务规模路由、预算上限与最终发表决策。关于研究记忆、双轨哈希与底层状态机实现，请参阅 [技术报告](ARCHITECTURE.zh-CN.md)。

---

## 核心研究闭环

```mermaid
%%{init: {'theme': 'base', 'flowchart': {'curve': 'basis', 'padding': 12, 'nodeSpacing': 18, 'rankSpacing': 26, 'wrappingWidth': 220}, 'themeVariables': {'primaryColor': '#f8fafc', 'primaryTextColor': '#0f172a', 'primaryBorderColor': '#64748b', 'lineColor': '#475569', 'secondaryColor': '#f1f5f9', 'tertiaryColor': '#ffffff', 'edgeLabelBackground': '#ffffff'}}}%%
flowchart TD
    A(["原始科学问题"]):::auth --> B["结构探索与判别"]:::agent
    B --> C["核验证据与适用范围"]:::kern
    C --> D["提炼核心成果与缺口"]:::kern
    D --> E{{"下游推论有何变化？"}}:::gate
    E -->|"获得新条件"| F["回看搁置路线"]:::agent
    E -->|"仍受同一障碍所限"| H["检验新表征"]:::agent
    F --> I{{"值得继续且预算允许？"}}:::gate
    H --> I
    E -->|"达到目标或停止条件"| G(["最终审计与交付"]):::ok
    I -->|"是"| B
    I -->|"否"| G
    classDef auth fill:#eef2ff,stroke:#4f46e5,stroke-width:1.5px,color:#1e1b4b;
    classDef kern fill:#f1f5f9,stroke:#334155,stroke-width:1.5px,color:#0f172a;
    classDef agent fill:#f0f9ff,stroke:#0284c7,stroke-width:1.5px,color:#0c4a6e;
    classDef gate fill:#fffbeb,stroke:#d97706,stroke-width:1.5px,color:#78350f;
    classDef ok fill:#ecfdf5,stroke:#059669,stroke-width:1.5px,color:#064e3b;
```

1. **立题与探索**：在 `problem-card.md` 中固定原题、量词、极限顺序与硬条件，围绕未固定自由度、表征切换与跨领域抽象迁移展开探索。引理受阻时，定位第一处失效步骤并从下游调用处倒推实际所需的弱估计。
2. **双轨核验与存档**：对承重步骤执行冷重建与对抗挑错，通过双轨哈希将科学证据与论文展示文件分开追踪——润色文字不影响已证定理，修改底层证明则自动拦截成稿交付。
3. **按科学价值深化**：取得经核验的结果后，评估继续追问机制、边界刚性、分类或物理/算法实现能否显著抬升科学价值，将延伸内容单独立项。
3. **提炼主线与深化**　把新结果代回最早卡住的那一步。若它放宽了必要假设或使一条旧路线重新可行，优先检验这处衔接。若连续改进都留下同一个缺口，回到下游核查真正需要的估计。

---

## 快速开始

在解压后的工具包根目录运行安装脚本。安装器与治理内核仅使用 **Python 3.10+ 标准库**（原生兼容 Windows 与 POSIX，完全离线）；Windows 下可将 `python3` 换为 `python`。

```bash
python3 install.py ../my-inquiry --with-card --lang zh
```

脚本会将技能安装到 `../my-inquiry/.agents/skills/open-inquiry/`（也可通过 `--target .claude/skills` 指定目录），演示案例与测试集留在包内不污染你的工作区。打开 `../my-inquiry/problem-card.md` 写下题目（也可先用自带的[方差练习卡](examples/problem-card.md)试跑），再把下面的话发给助手：

| 你想做的事 | 可直接发送的启动指令 |
|---|---|
| **攻克研究题目** | `用 $open-inquiry 研究 problem-card.md。开工前先问我选择轻量模式还是长程攻坚模式并由我签名确认；保持原题和硬条件不变，若引理卡住就从下游调用处倒推实际需要的估计，留出核验与成稿预算。` |
| **从现象找问题** | `用 $open-inquiry 看这几组观测，提出一个最值得研究的问题，并指出哪条尚未看过的判别性观测能区分两种竞争解释。先给方案。` |
| **中断后接续** | `用 $open-inquiry 查看当前路由与进度摘要，核对检查点、文件改动与剩余预算，指出上次最后证到哪一步再接着推。` |
| **只改稿（免建档）** | `用 $open-inquiry 按模块化写作规范改写这份稿件的摘要、引言、讨论与结论。去掉防御性垫话，保留原有口吻、硬条件与证据位置，直接给我改后正文。` |
| **文献定位专报（免建档）** | `用 $open-inquiry 加载 Option C（profiles/Positioning.md）。先从最近先例直接试推检验新意，再交付含问题溯源、前人路线图与停止线表、障碍解剖、四档先例 vs 新贡献图与台账的独立 PDF 专报。` |

---

## 任务规模路由与按需加载

为避免重型审稿流程拖慢中小课题，新开研究项目时模型会在实质推导前停下来向用户确认规模档位，经用户确认签名后记录在 `inquiry/route.json`（代码层拦截模型自填占位署名）：

- **`compact` 中小课题轻量模式（默认）**：仅启用题目卡、原子检查点日志和按需轻量依赖图（Schema 2），底层代码禁用多路径原文回执与多角色审稿包。
- **`campaign` 长程攻坚模式（按需启用）**：面向跨多会话、长补充材料或多人盲审的项目，按用户签名勾选启用跨会话防漂移（`focus.json`）、多路径契约截断证明图（Schema 3）或物理盲推审稿包（`scope.json`）。
- **无日志直通**：局部改稿、独立审阅与独立 Option C 文献定位专报直接加载对应模块，无需建档或路由。

入口文件 [`SKILL.md`](skills/open-inquiry/SKILL.md) 全文为 **746 tokens**（`o200k_base`）。20 份专题说明和 2 份出版规范按需读取。

## 长任务中的研究记忆

一条为控制余项得到的估计，也可能恰好够用来证明另一条路线中的级数收敛。要找回这层联系，停下第一条路线时，就要写清它到底缺哪个估计。

在 `compact` 或 `campaign` 下，主线发生变化时把少量 [`memory_delta`](skills/open-inquiry/assets/memory.example.json) 写进本次检查点草稿。平时照常保存。接续时先读 `inquiry.py brief`，按需要再查以下四项。

| 命令 | 用途 |
|---|---|
| `inquiry.py memory` | 查看筛选后的准确陈述、必要假设、证明出处和复核线索 |
| `inquiry.py obstacles` | 查看哪些不同路线在等待同一条件 |
| `inquiry.py connections` | 回看新结果可能接通的旧路线，逐项检查适用范围的差异 |
| `inquiry.py strategy` | 检查局部改进是否跨过下游门槛，决定下一步值得做什么 |

这四个命令均只读。标签匹配后仍须回代原证明，原题和复核状态保持独立。启用 `packets` 的 `campaign` 还可在总审通过后预览一项[复核后加强任务](guide/长任务与复核.md)，新推导须另行复核。详见[技术报告](ARCHITECTURE.zh-CN.md)和[操作手册](guide/长任务与复核.md)。

---

## 交付方式（Option A / B / C）

三种交付可单独使用，也可采用“主论文（A 或 B）+ 配套文献定位专报（C）”组合交付（本地排版依赖见 [`guide/README.md`](guide/README.md)）：

| 选项 | 规范入口 | 适用形态与特点 |
|---|---|---|
| **Option A — 讨论稿 / 技术报告 PDF** | [pdf.md](skills/open-inquiry/references/pdf.md) | 本地离线单栏 Markdown → PDF，内置 KaTeX 公式、页宽越界与公式撞号自动拦截、字体内嵌核验与书签。成品示范见[《写作示例》](guide/写作示例.pdf)。 |
| **Option B — 期刊 Letter / arXiv LaTeX** | [profiles/Letter.md](skills/open-inquiry/profiles/Letter.md) | 首页低门槛切入、主线删减测试、真实栏宽矢量图检、引用角色核查，以及带 **Claim-to-Proof Index** 的自包含补充材料（SM）。 |
| **Option C — 文献定位与创新性专报 PDF** | [profiles/Positioning.md](skills/open-inquiry/profiles/Positioning.md) | 先例试推审查后的深度档案（P1–P7）：问题溯源与痛点、**P3** 前人路线矢量导图 + 停止线矩阵、障碍机制解剖、**P5** 四档先例 vs. 新贡献矢量图 + 台账及尖锐审稿问答。 |

---

## 实战案例：分数量子霍尔效应 Letter（[`showcase/fqh-letter/`](showcase/fqh-letter/README.md)）

围绕 $\nu = 1/3$ Laughlin 分数量子霍尔相六阶引导中心结构因子猜想（固定四阶剪切 $s_4 \ge 1/12$ 下是否恒有 $s_6 \le 5/144$），包内并列归档了 **v2.1.1 自主直出初稿**与**作者完全重写并独立负责的正式修订版双 PDF**：

> **AI 使用与作者责任声明**：早期初稿由 `GPT-6.2 Astra` 在 *Open Inquiry Kit* **v2.1.1** 工作流中辅助生成（归档于 [Zenodo: 10.5281/zenodo.24684472](https://doi.org/10.5281/zenodo.24684472)）。**修订版主文 Letter（[`main.pdf`](showcase/fqh-letter/final-letter/main.pdf)，6 页）与补充材料（[`supplement.pdf`](showcase/fqh-letter/final-letter/supplement.pdf)，50 页）均由作者（Hongyi Liu，西湖大学理学院）全部重新撰写**，新增高斯屏蔽库仑势排除定理，修订全部证明与配图，并独立核验全部代数与有限球面计算；**作者对新版正文与补充材料的全部科学内容承担完全责任**。随包正文的 AI 使用声明列出 GPT-6.2 Astra、GPT-6.2 Sol、Gemini 4 Neon、GPT-6.3 Astra 和 OpenAI Codex，涉及起草、证明复核、配图与核验代码。稿件尚未同行评审，自写修订版仅随包分发编译后 PDF。

| 阶段 | 随附 PDF | 核心科学结果 |
|---|---|---|
| **阶段 1：v2.1.1 自主直出基线** | [baseline main.pdf](showcase/fqh-letter/baseline-autonomous/main.pdf)（5 页）· [supplement.pdf](showcase/fqh-letter/baseline-autonomous/supplement.pdf)（15 页） | **v2.1.1** 自主直出结果：构造出固定双圆剪切权重的等谱准局域反例族（$s_4 = s_4^0 + \epsilon$，$\Delta s_6/R^4 \to \epsilon/24$）与应变空间 $(U,V)$ 伸缩律，同时保持各对称扇区有限球面能谱完全一致。 |
| **阶段 2：作者完全重写修订版（2026-12-27）** | [final main.pdf](showcase/fqh-letter/final-letter/main.pdf)（6 页）· [supplement.pdf](showcase/fqh-letter/final-letter/supplement.pdf)（50 页） | 稿件给出，在任意充分小且固定的正超额 $\epsilon=s_4-1/12$ 下，允许作用程和强度依目标而变时，光滑径向二体排斥势可实现任意实数 $s_6$（定理 S12.1，S12–S17）。精确饱和时，快速衰减径向赝势的刚性结论以 (A1)–(A4) 为前提（定理 S18.1）。 |

---

## 升级与自动化测试

升级已有项目前先用 `--diff` 查看差异并备份本地改动，再用 `--upgrade` 原子替换技能目录（题目卡、日志与研究文件完整保留；迁移说明见 [RELEASE.md](RELEASE.md)）：

```bash
python3 install.py ../my-inquiry --diff
python3 install.py ../my-inquiry --upgrade
```

在工具包根目录可离线运行全部 **7 套自动化回归测试**（详见 [VALIDATION.zh-CN.md](VALIDATION.zh-CN.md)）：

```bash
python3 validation/check_release.py
python3 validation/test_recovery.py
python3 validation/test_v3.py
python3 validation/test_v31.py
python3 validation/test_v32.py
python3 validation/test_v33.py
python3 validation/test_guard.py
python3 guide/build.py --check   # 可选：需本地 PDF 排版环境
```

---

## 引用与许可

本项目采用 [MIT 许可](LICENSE) 开源，永久项目 DOI 为 [10.5281/zenodo.24684471](https://doi.org/10.5281/zenodo.24684471)。引用元数据见 [`CITATION.cff`](CITATION.cff)：

```bibtex
@software{liu2026openinquirykit,
  author       = {Liu, Hongyi},
  title        = {Open Inquiry Kit: Autonomous Research, Evidence Review and Scientific Writing},
  version      = {3.3.0},
  year         = {2026},
  month        = dec,
  affiliation  = {Westlake University},
  license      = {MIT},
  doi          = {10.5281/zenodo.24684471},
  url          = {https://github.com/Cannan-1/Open-Inquiry-Kit}
}
```
