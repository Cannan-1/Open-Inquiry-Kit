# 验证套件与实战案例（Open Inquiry Kit 3.0.0）

[English](VALIDATION.md) · [中文说明](README.zh-CN.md) · [v3 场景记录](validation/v3/README.md)

## 自动化测试套件

在解压后的工具包根目录运行以下脚本（仅需 Python 3.10+ 标准库；Windows 下可将 `python3` 替换为 `python`）：

```bash
python3 validation/check_release.py
python3 validation/test_recovery.py
python3 validation/test_v3.py
```

- **[`validation/check_release.py`](validation/check_release.py)**：核对根目录与迁移研究的 `SHA256SUMS` 清单；在隔离临时副本中校验 4 组 v3 项目的检查点、工作文件与命题依赖图；检查只改稿输出，并独立复算有限组合与数值结论（924 种线性/环形平衡二元序列、41 种路由成功率差、货损范围、报警率差及相邻标签排列）。
- **[`validation/test_recovery.py`](validation/test_recovery.py)**：覆盖索引发布前中断、索引截断、归档证据损坏、检查点记录损坏、并发写入锁、旧基线拒绝、stdin 草稿、大文件纯哈希索引、旧版本日志兼容与安装升级流程。
- **[`validation/test_v3.py`](validation/test_v3.py)**：覆盖最新记录整份删除（含旧项目授权更新遗失）、`HEAD` 标记损坏 fail-closed、`status`/`audit`/`delivery` 枚举硬校验、`OPEN` 交付必填 `stop_reason`、多层依赖传递失效、8 类畸形图拦截、中文题目卡安装、`--diff` 空跑与技能内部链接完整性。
- **排版与指南校验**（[`guide/README.md`](guide/README.md)）：在排版环境中运行 `python3 guide/build.py --check`，重编中英文使用指南与中文写作示例（各 4 页），自动核查页边界、字体嵌入、文本提取、书签、页脚、重算矢量图及 108 dpi 逐页渲染一致性。

## 工作流场景快照（`validation/v3/`）

五组独立场景覆盖构造性证明、不完整记录反驳、全称不可能证明与深化、开放问题规范交付以及无日志纯改稿：

| 场景 | 产出结果 | 留存文件 |
|---|---|---|
| [相邻标签](validation/scenarios/ordering.md) | 从失败的周期重复排列转向，构造出 11 个互异相邻对并归纳推广至任意 $k \ge 3$ | [成稿](validation/v3/ordering/deliverables/adjacent-labels.md) · [验证脚本](validation/v3/ordering/inquiry/verify.py) |
| [汇总记录](validation/scenarios/records.md) | 刻画全部 41 种可行成功率差，并给出足以确定排名的最小三值汇总指标 | [成稿](validation/v3/records/deliverables/routing-comparison.md) |
| [随机源](validation/scenarios/sampler.md) | 排除所有具有统一最坏有限上限的精确采样程序，并进一步推导平均代价上下界 | [证明](validation/v3/sampler/deliverables/proof-note.md) |
| [货损记录](validation/scenarios/evidence.md) | 将不可观测的实际货损数保持为 `OPEN`，证明精确范围 8–18 并构造 15/16 相容样例完成交付 | [成稿](validation/v3/evidence/deliverables/shipment-audit.md) · [STATE.md](validation/v3/evidence/.research-journal/STATE.md) |
| [只改稿](validation/scenarios/revision.md) | 改写摘要、引言、讨论与结论，保留报警率数据并撤回无依据的安全与可靠性断言，不建立研究日志 | [改稿](validation/v3/revision/response.md) · [试读记录](validation/v3/reader.md) |

## 检查点与依赖图校验架构

- **跨平台锁与原子写入**：POSIX 采用目录 `flock` + `fsync`；Windows 采用 `.writer.lock` 字节范围锁、刷盘临时文件与同目录原子 `os.replace`。
- **高水位防回滚保护**：通过 `.research-journal/HEAD` 与 `STATE.md` 记录最高已提交序号；若最新记录丢失或损坏，自动进入 `RECOVERY_PENDING_CONFIRMATION`，挂起旧的 `authorization`、`budget`、`next` 控制字段，须核实后通过 `--confirm-recovery` 解除。
- **核心校验命令**：`journal.py verify` 核验最新记录的规范 SHA-256、归档证据与 `STATE.md` 精确匹配；`journal.py inspect` 对比实时工作区变动并列出检查点后新增文件；`claims.py check` 校验 DAG 无环性、跨态依赖规则与传递 SHA-256 `basis` 指纹。

## 实战与迁移研究案例

1. **分数量子霍尔效应 Letter 实战（[`showcase/fqh-letter/`](showcase/fqh-letter/README.md)）**
   - **v2.1.1 自主直出基线**：[main.pdf](showcase/fqh-letter/baseline-autonomous/main.pdf)（5 页）与 [supplement.pdf](showcase/fqh-letter/baseline-autonomous/supplement.pdf)（15 页）——**Open Inquiry Kit v2.1.1**（`GPT-6.2 Astra`）自主直出结果，直接证明固定双剪切权重的等谱准局域反例族（$s_4 = s_4^0 + \epsilon$，$\Delta s_6/R^4 \to \epsilon/24$ 及 $(U,V)$ 伸缩律）。
   - **作者完全重写修订版（2026-12-15）**：完整可编译双篇 LaTeX 源码（[main.tex](showcase/fqh-letter/final-letter/main.tex)、[supplement.tex](showcase/fqh-letter/final-letter/supplement.tex)、16 个 `sections/*.tex` 与 10 张矢量图）及 6 页 [main.pdf](showcase/fqh-letter/final-letter/main.pdf)、30 页 [supplement.pdf](showcase/fqh-letter/final-letter/supplement.pdf)——**正文与补充材料均由作者（Hongyi Liu，西湖大学）完全重写、独立核验并承担全部责任**，新增高斯屏蔽库仑势排除定理，并系统涵盖 $H_1$ 六阶线性驻定定理、正三体与排斥环状二体相反静态曲率、精确饱和条件刚性、实空间计数窗口、有限球面检验与密度对孔径探测。
2. **加权环谱隙迁移研究（[`validation/transfer/`](validation/transfer/README.md)）**
   - 两页独立报告（[report.pdf](validation/transfer/report.pdf)）及可编辑源码（[report.tex](validation/transfer/report.tex)、[figure.py](validation/transfer/figure.py)），包含跨会话检查点恢复、`UPDATE.md` 中途修订衔接与冷读改稿记录。
