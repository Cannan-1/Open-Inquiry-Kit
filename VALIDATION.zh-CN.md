# 实测验收记录与能力边界（v2.1.1）

[English Validation Ledger (Default)](VALIDATION.md) · **中文验收说明**

本页汇总 `Open Inquiry Kit` 经过实测的能力、真实交付样例、客户端实测区分，以及明确不作担保的边界。

## 一、直接阅读真实交付样例

1. **前沿理论物理实战案例（`showcase/fqh-letter/`）**：
   - **阶段 1（Harness + Skills 自主直出基线）**：[baseline main.pdf](showcase/fqh-letter/baseline-autonomous/main.pdf)（5 页）与 [baseline supplement.pdf](showcase/fqh-letter/baseline-autonomous/supplement.pdf)（15 页）——直接证明同时固定两个手性剪切权重的等谱准局域反例族（$s_4 = s_4^0 + \epsilon$，$\Delta s_6/R^4 \to \epsilon/24$ 及 $(U,V)$ 应变空间伸缩律）。
   - **阶段 2（人工引导 + 作者人工改写终稿）**：已署名 Letter 独立源码（[final-letter/main.tex](showcase/fqh-letter/final-letter/main.tex)、7 页 [final-letter/main.pdf](showcase/fqh-letter/final-letter/main.pdf)、55 页 [final-letter/supplement.pdf](showcase/fqh-letter/final-letter/supplement.pdf)），新增 $H_1$ 普适六阶驻定定理（Thm. S9.2）、排斥二体径向壳层下弯 $-I_h R^3/12$（Thm. S12.1）、静态三体越界（Thm. S11.1）、精确饱和径向二体条件刚性（Thm. S14.1）、不交计数窗口（Sec. S13）与孔径读数（Sec. S16）。使用模型 `GPT-6.2 Astra`（消耗约 100 美元 Pro 周额度的 50%）；正文已充分经过作者（Hongyi Liu，西湖大学理学院）审阅并人工改写，55 页 SM 仍为 AI 撰写尚未经人工润色；作者对科学内容承担全部责任。
2. **独立迁移盲测样例（`validation/transfer/`）**：
   - **两页独立报告**：[validation/transfer/report.pdf](validation/transfer/report.pdf)
   - **可编辑源码与复现说明**：[report.tex](validation/transfer/report.tex) · [figure.py](validation/transfer/figure.py) · [README.md](validation/transfer/README.md) · [SHA256SUMS](validation/transfer/SHA256SUMS)
   - **原始有限实验与逐步证明**：[first-check-output.json](validation/transfer/inquiry/first-check-output.json) · [proof.md](validation/transfer/inquiry/proof.md)
   - **事先冻结的盲测协议**：[validation/PROTOCOL.md](validation/PROTOCOL.md)

---

## 二、客户端实测范围区分

| 客户端 / 环境 | 实测级别 | 实际覆盖的能力 | 尚未验证的部分 |
|---|---|---|---|
| **WSL/Linux Codex CLI**（实测版本 `0.172.0`） | **已端到端实测核心链路** | 原生 `app-server` `skills/list` 项目级发现（v2.1.0 复测通过）；`codex exec` 与 `codex exec resume` 独立冷重建及对抗审计；跨上下文磁盘检查点恢复；一次 **9 秒只读** TUI `/goal` 启动加载检查（确认目标创建、技能与题卡读取、预算复述）。 | **短时只读 `/goal` 启动检查不等于完整长程无人值守运行保证**；未在迁移题上实测跨数小时连续自主计算与客户端断线重连。 |
| **Claude Code / 其他读取 `SKILL.md` 的客户端** | **仅安装路径兼容** | `install.py --target .claude/skills` 等参数可将标准 `SKILL.md` 及配套文件原子安装到对应项目技能目录。 | 原生技能发现、交互目标模式、子代理调用与跨会话恢复**未经本工具包实测**。 |

---

## 三、已验证能力与边界要点

- **授权回退防护与双故障注入**：[validation/test_recovery.py](validation/test_recovery.py) 验证了“损坏最新检查点归档证据块”与“截断最新记录 JSON”两类故障注入：`restore` 仅恢复较早科学证据并进入 `RECOVERY_PENDING_CONFIRMATION`，挂起旧 `authorization`/`budget`/`next`，`verify` 保持失败且普通 `save` 被拒，直至重新确认并带 `--confirm-recovery` 保存后恢复 `CLEAN`。
- **`journal.py verify` 实际校验范围**：校验最新序号记录无更新损坏阻挡、规范 JSON SHA-256、全部 `inline` 归档字节与 `hash-only` 元信息，以及 `STATE.md` 精确一致；**不**比对实时工作区文件（用 `inspect`）、不回溯更早历史记录、不验证科学真伪、外部账户额度或防御本地恶意写入。
- **隔离编译与双语指南校验**：`showcase/fqh-letter/final-letter/main.tex` 通过隔离目录 `latexmk -pdf` 编译验证（7 页，零未定义引用）；`guide/build.py --check` 校验中英文 PDF 确定性重建、字体嵌入与逐页文本提取；`validation/transfer/SHA256SUMS` 在公开发行包内完整保留并通过 `sha256sum -c SHA256SUMS`。
- **不作担保的边界**：盲测上下文共享本机文件系统（非操作系统级防串读隔离）；短时 `/goal` 启动验证不担保长程运行；重计算护栏需由宿主机/集群调度器承担；POSIX `journal.py` 需在 WSL/Linux/macOS 下运行。
