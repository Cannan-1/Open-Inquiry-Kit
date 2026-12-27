# 验证套件与案例归档（Open Inquiry Kit 3.3.0）

[English](VALIDATION.md) · [中文主页](README.zh-CN.md) · [技术原理](ARCHITECTURE.zh-CN.md) · [v3 场景记录](validation/v3/README.md)

## 一键运行七套离线测试

在解压后的工具包根目录运行以下命令（仅使用 Python 3.10+ 标准库，完全离线；Windows 下可将 `python3` 换为 `python`）：

```bash
python3 validation/check_release.py
python3 validation/test_recovery.py
python3 validation/test_v3.py
python3 validation/test_v31.py
python3 validation/test_v32.py
python3 validation/test_v33.py
python3 validation/test_guard.py
```

| 测试脚本 | 覆盖范围与验证要点 |
|---|---|
| [`check_release.py`](validation/check_release.py) | 核对全包与迁移案例的 `SHA256SUMS` 清单；在隔离副本中核验 4 组 v3 项目的检查点与命题图；独立复算 924 种平衡序列、41 种路由差值、货损上下界与相邻标签构造。 |
| [`test_recovery.py`](validation/test_recovery.py) | 模拟写索引前崩溃、索引截断自愈、归档证据损坏、记录截断、多进程并发写锁、`--hash-only` 大文件校验、历史 v1 日志兼容与安装器原子升级。 |
| [`test_v3.py`](validation/test_v3.py)（12 项） | 最新记录整份丢失（含 `UPDATE.md` 修订遗失拦截）、`HEAD` 损坏闭锁、三态枚举硬校验、`OPEN` 交付必填 `stop_reason`、8 类畸形图拦截及技能内部链接完整性。 |
| [`test_v31.py`](validation/test_v31.py)（11 项） | `target` 原题锚定与 `active_target` 切换、`--amend-target` 强制内联归档、`uses.via` 条件消解、`negated` 反证引用、**科学证据与文稿展示双轨哈希**及禁止图版本降级。 |
| [`test_v32.py`](validation/test_v32.py)（20 项） | **用户签名规模路由（防模型代签、`compact` 硬拦重型回执与审稿包、题目卡改动失效与升级）**、多路径证明、`oik:unit` 单文件分块、焦点滞留预警、174 份文件双向查漏、无剧透盲推包、异议互斥裁决与单跳沿用。 |
| [`test_v33.py`](validation/test_v33.py)（20 项） | 轻量记忆、七项范围差异、共同障碍、搁置路线重启提示、严格阈值与局部改进、版本失效与损坏恢复、批准范围、预算和复核后加强的隔离。 |
| [`test_guard.py`](validation/test_guard.py)（14 项） | Schema 2 零冗余代码懒导入、局部改证默认传递、直接与间接边并存防绕过、未命名第二父节点自动关闭截断、兄弟分块串用 `quote` 拦截及旧导入摘要防混用。 |

若本地已配置 PDF 排版环境（见 [`guide/README.md`](guide/README.md)），还可运行 `python3 guide/build.py --check`，重编中英文指南与写作示例（各 4 页），自动核验页宽防越界、公式防撞号、字体完整内嵌与 108 dpi 逐页像素级一致性。

## 3.3 合成接续检查

[级数算例](skills/open-inquiry/assets/memory.example.json)分两次提交，先记录两条路线的缺口，随后补入估计和门槛。预期出现一组共同障碍和两项候选衔接，原题仍为 `OPEN`。另一次本地升级检查使用 124 个小型合成检查点，最后 3 个各含 1,783 份证据。第 125 次由 3.2 保存，升级后继续到第 127 次。改变证明文件后出现 `RECONCILE`。这项检查验证接续与失效处理，未复现真实研究，也未测量科研成功率。

---

## 五组工作流场景快照（`validation/v3/`）

| 场景 | 解决方式与结论 | 归档文件 |
|---|---|---|
| [相邻标签](validation/scenarios/ordering.md) | 从失败的周期排列转向，构造出 11 个互异相邻对并归纳推广至任意 $k \ge 3$ | [成稿](validation/v3/ordering/deliverables/adjacent-labels.md) · [验证脚本](validation/v3/ordering/inquiry/verify.py) |
| [汇总记录](validation/scenarios/records.md) | 刻画全部 41 种可行成功率差，找出足以确定排名的最小三值汇总指标 | [成稿](validation/v3/records/deliverables/routing-comparison.md) |
| [随机源](validation/scenarios/sampler.md) | 排除一切具有有限最坏步数上限的精确采样器，并导出平均代价上下界 | [证明](validation/v3/sampler/deliverables/proof-note.md) |
| [货损记录](validation/scenarios/evidence.md) | 将不可观测的真实货损数保持为 `OPEN`，证明精确范围 8–18 并给出 15/16 相容样例完成交付 | [成稿](validation/v3/evidence/deliverables/shipment-audit.md) · [STATE.md](validation/v3/evidence/.research-journal/STATE.md) |
| [只改稿](validation/scenarios/revision.md) | 免建档精修四节正文，保留真实报警率数据并撤回无证据支撑的安全断言 | [改稿](validation/v3/revision/response.md) · [冷读记录](validation/v3/reader.md) |

---

## 实战与迁移研究归档

1. **分数量子霍尔效应 Letter 实战（[`showcase/fqh-letter/`](showcase/fqh-letter/README.md)）**
   - **v2.1.1 自主直出基线**：5 页 [main.pdf](showcase/fqh-letter/baseline-autonomous/main.pdf) 与 15 页 [supplement.pdf](showcase/fqh-letter/baseline-autonomous/supplement.pdf)，由 **v2.1.1**（`GPT-6.2 Astra`）自主直出，证明固定双圆剪切权重的等谱准局域反例族与 $(U,V)$ 伸缩律。
   - **作者完全重写修订版（2026-12-27）**：6 页 [main.pdf](showcase/fqh-letter/final-letter/main.pdf) 与 50 页 [supplement.pdf](showcase/fqh-letter/final-letter/supplement.pdf) 编译 PDF——**均由作者（Hongyi Liu，西湖大学）全部重新撰写、独立核验并承担全部科学责任**。稿件给出，在任意充分小且固定的正超额 $\epsilon=s_4-1/12$ 下，允许作用程和强度依目标而变时，光滑径向二体排斥势可实现任意实数 $s_6$（定理 S12.1，S12–S17）。精确饱和时，快速衰减径向赝势的刚性结论以 (A1)–(A4) 为前提（定理 S18.1）。仅随包提供编译后的 PDF。
2. **加权环谱隙迁移研究（[`validation/transfer/`](validation/transfer/README.md)）**
   - 含两页独立报告（[report.pdf](validation/transfer/report.pdf)）、可编辑源码（[report.tex](validation/transfer/report.tex)、[figure.py](validation/transfer/figure.py)）以及跨会话检查点恢复与 `UPDATE.md` 中途修订衔接记录。

关于状态机防回滚、规模路由锁与双轨哈希的完整架构图示，请参阅 **[《技术原理》](ARCHITECTURE.zh-CN.md)**。
