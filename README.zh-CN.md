# Open Inquiry Kit — 开放问题研究工具包（v2.1.1）

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24684472.svg)](https://doi.org/10.5281/zenodo.24684472)

**DOI:** [10.5281/zenodo.24684472](https://doi.org/10.5281/zenodo.24684472)（Zenodo 归档）

[English README (Default)](README.md) · **中文文档** · [English User Guide (PDF)](guide/USER_GUIDE.pdf) · [中文使用指南 (PDF)](guide/开放问题研究使用指南.pdf) · [FQH Letter 实战案例](showcase/fqh-letter/) · [开源协议 (MIT)](LICENSE)

**专为理论物理、数学、计算理论及小型定量理论开放问题设计的 AI 自主研究工作流与技能包（`$open-inquiry`）**——适用于具有精确定义、量词、极限顺序与可验证解析证明、精确证书、反例或判别性有限计算的研究课题。

---

## 实战案例：分数量子霍尔效应 Letter 稿件（含直出基线与终稿对照；未经同行评审）

本仓库在 [`showcase/fqh-letter/`](showcase/fqh-letter/) 中收录了一项使用本框架完成的真实前沿理论物理研究（$\nu = 1/3$ Laughlin 相六阶引导中心结构因子猜想 $s_6 \le 5/144$）：

> **题目**：*Unbounded Sixth-Order Structure-Factor Coefficient at Fixed Shear in the Laughlin Phase*

### AI 辅助研究声明

> **AI 辅助研究声明：本稿件基于 Open Inquiry Kit 框架、使用 GPT-6.2 Astra 完成（总成本约为 100 美元 Pro 周额度的 50%）。Letter 终稿正文（[`main.tex`](showcase/fqh-letter/final-letter/main.tex) / [`main.pdf`](showcase/fqh-letter/final-letter/main.pdf)）已充分经过作者（Hongyi Liu，西湖大学理学院）审阅、核验并人工改写；55 页补充材料（[`supplement.pdf`](showcase/fqh-letter/final-letter/supplement.pdf)）仍为 AI 撰写，尚未经过人工润色。作者对全部科学论断、推导与结论承担完全责任。** **本 Letter 未投稿至任何期刊、未经同行评审；REVTeX 的 `prl` 文档类选项仅作为排版规范使用。**

### 为什么同时收录“Harness+Skills 直出基线”与“终稿”？

为避免外界误以为单靠框架直出即可直接达到终稿投稿水准，我们同时放出了直出基线与已署名终稿 Letter：

| 阶段 | 包含文件 | 实际已经证明了什么 | 后续人工引导新增了什么 |
|---|---|---|---|
| **阶段 1：Harness + Skills 直出基线**（[`baseline-autonomous/`](showcase/fqh-letter/baseline-autonomous/)） | [main.pdf](showcase/fqh-letter/baseline-autonomous/main.pdf)（5 页）· [supplement.pdf](showcase/fqh-letter/baseline-autonomous/supplement.pdf)（15 页） | 自主链路直接证明了**等谱准局域反例族**（基线正文 Eq. (2)）：同时固定两个手性剪切权重（$s_4 = s_4^0 + \epsilon$，$\epsilon > 0$）且 $\Delta s_6 / R^4 \to \epsilon / 24$，并给出平滑交换轮廓的应变空间 $(U, V)$ 伸缩律，同时保持每个对称扇区有限球面能谱完全一致与局域收敛到种子态。 | 尚未证明 $H_1$ 处普适六阶驻定定理；尚未解析解释普通排斥二体径向壳层为何压低 $s_6$；尚无静态正半定投影三体反例；精确饱和点（$s_4 = 1/12$）未闭合；缺少实空间计数窗口/孔径读数、Letter End Matter 与作者人工改写。 |
| **阶段 2：人工引导攻坚 + 作者改写终稿**（[`final-letter/`](showcase/fqh-letter/final-letter/)） | 已署名 Letter 独立源码（[main.tex](showcase/fqh-letter/final-letter/main.tex)、[references.bib](showcase/fqh-letter/final-letter/references.bib)、`figures/fig1–4.pdf`）· 已编译 7 页正文 [main.pdf](showcase/fqh-letter/final-letter/main.pdf) · 55 页 [supplement.pdf](showcase/fqh-letter/final-letter/supplement.pdf)（AI 撰写未润色） | 在后续人工引导轮次与作者人工改写正文后，在阶段 1 基础上新增五项核心突破：**① 普适六阶驻定定理**（$H_1$ 处 $\partial_t s_4\vert_0 = \partial_t s_6\vert_0 = 0$，Thm. S9.2）；**② 普通排斥二体径向壳层下弯**（$A_0(R)$ 使 $s_6$ 严格下弯，$-I_h R^3/12$，Thm. S12.1），解析解释 Kumar–Haldane 数值；**③ 静态正半定投影三体相互作用**在有限大 $R$ 越过 $5/144$（Thm. S11.1）；**④ 精确饱和点径向二体母哈密顿量条件刚性定理**（$s_4 = 1/12$，$w_- = 0$，Thm. S14.1）；**⑤ 实空间不交计数窗口（Sec. S13）、软密度对孔径读数（Sec. S16）**、38 篇核验文献与 2 页 Letter End Matter。 | 一般多体精确饱和刚性仍诚实标注为 `OPEN`；55 页 SM 保持 AI 原始证明稿形态未人工润色。 |

编译命令详见 [`showcase/fqh-letter/README.md`](showcase/fqh-letter/README.md)（注：SM 中提及的辅助有限球面数值表与符号审计脚本未随公开发行包打包，可向作者合理索取）。另附一道独立盲测的**加权环谱隙迁移题两页报告**（[PDF](validation/transfer/report.pdf)）。

---

## 适用范围与核心模块

- **适用领域**：理论物理、数学、计算理论（TCS）及小型定量理论开放问题。
- **不直接适用**：纯软件工程开发，或超大规模经验调参的机器学习基准测试。

单一项目级技能 `$open-inquiry` 按需加载以下模块：

| 模块 | 文件 | 核心作用 |
|---|---|---|
| **总控入口** | [SKILL.md](skills/open-inquiry/SKILL.md) | 识别筛题/启动/恢复模式；在重大决策与资源投入节点应用判别性行动规则，同时允许有明确预算边界的自由推导与新结构探索；严格区分状态（未闭合证明一律 `OPEN`，仅在明确新增假设下已完成完整证明才标 `CONDITIONAL`）。 |
| **选题筛查** | [scoping.md](skills/open-inquiry/references/scoping.md) | 只有大方向时，核对原始文献并产出 2–4 个候选命题与推荐 `problem-card.md`。 |
| **理论与文献** | [theory.md](skills/open-inquiry/references/theory.md) | 写清量词与极限顺序、映射外引定理假设、开展有界结构探索与破除简并探针、区分逼近与精确达界。 |
| **实验与证书** | [tests.md](skills/open-inquiry/references/tests.md) | 预注册判别算例，完整保留原始与不利数据，严格分离有限观测、精确证书与目标类定理。 |
| **独立审计** | [audit.md](skills/open-inquiry/references/audit.md) | 冻结候选证明与依赖，优先在新上下文盲做冷重建再对抗挑错；单上下文受限时强制标注 `SELF-CHECK`。 |
| **状态与恢复** | [state.md](skills/open-inquiry/references/state.md) + [journal.py](skills/open-inquiry/scripts/journal.py) | SHA-256 原子检查点、大文件纯哈希索引，以及 **`RECOVERY_PENDING_CONFIRMATION`** 授权回退保护（最新检查点损坏时仅恢复较早科学证据，挂起旧授权/预算/下一步）。 |
| **交付与冷读** | [delivery.md](skills/open-inquiry/references/delivery.md) | 围绕单一核心问题组织可读交付、按栏宽检查图形、独立冷读复述修订。 |
| **Letter 选配** | [Letter.md](skills/open-inquiry/profiles/Letter.md) | 仅按作者要求加载：正文主线、概念先于符号、显眼独立章节、四页双栏 REVTeX 正文、四段式 Discussion 与前人机制对比、独立 Conclusion、≥3 矢量图、独立 SM 与 PDF-only 冷读五问。 |

---

## 客户端实测范围与三步上手

- **已端到端实测**：**WSL / Linux + Python 3.10+ + Codex CLI**（实测原生 `skills/list` 发现、`codex exec` / `codex exec resume` 独立审计、跨会话磁盘恢复，以及一次 **9 秒只读** TUI `/goal` 启动加载验证——该短时检查**不构成完整长程无人值守运行保证**）。
- **仅安装路径兼容**：通过 `--target .claude/skills` 可安装到 Claude Code 等读取 `SKILL.md` 的客户端目录，但其运行期发现与多会话恢复**未经本包实测**。

```bash
# 1. 安装到新项目并生成题目卡模板（中文用户可改复制 examples/problem-card.template.zh-CN.md）
project_dir="$HOME/research/my-first-inquiry"
mkdir -p "$project_dir"
git -C "$project_dir" init -q
python3 install.py "$project_dir" --with-card

# 2. 编辑 problem-card.md 后启动代理
cd "$project_dir"
codex
```

随后发送启动指令：

```text
/goal 使用 $open-inquiry，按 problem-card.md 研究并交付。开始实际执行。
```

### 常用指令速查
- **只有方向先筛题**：`$open-inquiry 我关心 [方向/论文]。请先进入选题筛查模式，核对原始文献后提出 2–4 个候选命题并起草 problem-card.md，先不要启动重计算。`
- **日常追问进展**：`请只说明当前已确认的结论、最关键的未闭合步骤，以及下一步怎样区分两种可能（或在多大预算内探索什么新结构）。说明后继续执行原目标。`
- **中途改目标**：`更新授权：增加 [新要求]，[保留/替换] 原要求，原预算与交付截止不变。请先写入检查点再继续。`
- **跨会话恢复**：`$open-inquiry 从最近有效检查点恢复。先核对磁盘新产物、最新授权、运行中的任务和剩余原预算，再继续未闭合步骤。`
- **冻结收尾**：`停止扩题，冻结当前证据、证明与剩余开放问题，整理成可读交付与复现入口，并保存最终检查点。`

---

## 手动核验检查点与 `verify` 校验范围

```bash
python3 .agents/skills/open-inquiry/scripts/journal.py --root . status
python3 .agents/skills/open-inquiry/scripts/journal.py --root . verify
python3 .agents/skills/open-inquiry/scripts/journal.py --root . inspect
python3 .agents/skills/open-inquiry/scripts/journal.py --root . restore
```

- **`verify` 校验范围**：核对最新序号记录无更新损坏阻挡、规范 JSON SHA-256、其全部 `inline` 归档字节与 `hash-only` 元信息，以及 `STATE.md` 精确一致；**不**比对实时工作区文件（用 `inspect`）、不回溯更早历史记录、不验证科学真伪或外部账户额度。
- **授权回退保护**：若最新检查点损坏，`restore` 进入 `RECOVERY_PENDING_CONFIRMATION`，仅恢复较早科学证据并挂起旧 `authorization`/`budget`/`next`；必须重新确认后使用 `save --base <N> --confirm-recovery` 解除挂起。

---

## 仓库导览与许可

| 入口 | 链接 |
|---|---|
| 完整使用指南（中英文 Markdown + PDF） | [English PDF](guide/USER_GUIDE.pdf) · [中文 PDF](guide/开放问题研究使用指南.pdf) · [中文 Markdown](guide/开放问题研究使用指南.md) |
| 实战 Letter 案例（直出基线 + 终稿源码/PDF） | [showcase/fqh-letter/README.md](showcase/fqh-letter/README.md) |
| 验收记录与诚实边界 | [VALIDATION.md (EN)](VALIDATION.md) · [VALIDATION.zh-CN.md (中文)](VALIDATION.zh-CN.md) · [加权环报告 PDF](validation/transfer/report.pdf) |
| 题目卡模板与样例 | [英文示例](examples/problem-card.md) · [英文模板](examples/problem-card.template.md) · [中文模板](examples/problem-card.template.zh-CN.md) |
| 协议、引用与版本记录 | [LICENSE (MIT)](LICENSE) · [CITATION.cff](CITATION.cff) · [RELEASE.md](RELEASE.md) |

公开发行包不含私有研究日志（`retrospective/`）。运行 `sha256sum -c SHA256SUMS` 可校验全包文件完整性。
