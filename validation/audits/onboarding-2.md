两处都已复测通过。README 现在明确给出 `draft.json` 的来源、目标目录和完整命令。我在第二个空项目中逐行执行，`save` 和 `verify` 均退出 0，并打印了同一个第 1 号检查点和 SHA-256。`cp -n` 有一条兼容性提示，复制成功。 [检查点](/tmp/open-inquiry-first-user-retest.jt5LXrdD/.research-journal/STATE.md)

PDF 第 2 页的 “Reproduce the observation” 明确说明在报告所在目录用 NumPy 运行 `python3 inquiry/first-check.py`。我执行该命令，得到八站点瓶颈谱隙 `0.009962406546341054`，与报告一致。报告也明确了精确区间的范围是 \(n\ge4\)、双向对称、边率严格为正且平均边率为 1 的环，并说明零边率可能断开环、改变平稳子空间。 [修订后的报告](/tmp/open-inquiry-kit.3OPu08Vr/validation/transfer/report.pdf)
