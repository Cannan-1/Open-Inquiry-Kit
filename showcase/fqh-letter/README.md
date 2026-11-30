# Showcase Case Study: Fractional Quantum Hall Sixth-Order Structure-Factor Letter (Not Peer-Reviewed)

This directory archives a real-world theoretical physics research outcome developed with **Open Inquiry Kit** on an open conjecture in the $\nu = 1/3$ Laughlin fractional quantum Hall (FQH) phase: whether the sixth-order guiding-center structure-factor coefficient obeys the Kumar–Haldane upper bound $s_6 \le 5/144$ when the quartic shear response $s_4 \ge 1/12$ is constrained.

To avoid giving a misleading impression that an autonomous agent produces final journal-ready quality in one shot, we include **both** the direct autonomous Harness + Skills baseline **and** the subsequent human-guided, author-rewritten final Letter edition side by side.

---

## AI-Assisted Research Disclosure

> **AI-Assisted Research Disclosure.** This manuscript was developed using the *Open Inquiry Kit* workflow with **GPT-6.2 Astra** (at an approximate compute cost of **50% of one \$100 Pro weekly usage quota**). The **main Letter** has been **thoroughly reviewed, verified, and manually rewritten by the author** (**Hongyi Liu**, School of Science, Westlake University); the accompanying **55-page Supplemental Material remains AI-generated and has not yet undergone manual stylistic polishing**. **The author takes full responsibility for all scientific claims, derivations, and conclusions.** **The Letter has not been submitted to any journal and has not undergone peer review; the REVTeX `prl` class option is used purely as a formatting convention.**

---

## Stage 1 vs. Stage 2: Direct Harness + Skills Baseline vs. Human-Guided Final Edition

| Stage | Directory & Artifacts | What Was Established | What Remained Open / Added via Human Guidance |
|---|---|---|---|
| **Stage 1: Direct Harness + Skills Baseline** | [`baseline-autonomous/`](baseline-autonomous/)<br>• [main.pdf](baseline-autonomous/main.pdf) (5 pp.)<br>• [supplement.pdf](baseline-autonomous/supplement.pdf) (15 pp.) | Autonomous multi-run execution directly proved the **isospectral quasi-local counterexample family** (Eq. (2) of the baseline Letter): fixing **both circular shear weights** at $s_4 = s_4^0 + \epsilon$ ($\epsilon > 0$) with $\Delta s_6 / R^4 \to \epsilon / 24$ as transfer radius $R$ grows, together with the strain-space $(U, V)$ scaling law for smooth exchange profiles, while preserving identical finite-sphere spectra in every symmetry sector and local convergence to the seed. | Had not yet proved universal sixth-order stationarity at $H_1$; had not analytically explained why ordinary repulsive pair shells lower $s_6$; had no static positive-semidefinite projected three-body counterexample crossing $5/144$; exact Haldane saturation ($s_4 = 1/12$) remained open; lacked real-space counting-window and soft-aperture readouts, Letter End Matter, and manual rewriting. |
| **Stage 2: Human-Guided & Author-Rewritten Final Edition** | [`final-letter/`](final-letter/)<br>• Author-attributed Letter LaTeX source ([main.tex](final-letter/main.tex), [references.bib](final-letter/references.bib), [reference-links.tex](final-letter/reference-links.tex), `figures/fig1–4.pdf`)<br>• Compiled [main.pdf](final-letter/main.pdf) (7 pp., incl. End Matter)<br>• 55-p. [supplement.pdf](final-letter/supplement.pdf) (AI-written, unpolished) | Subsequent human-guided rounds, adversarial audits, and manual author rewriting of the Letter added five major results on top of Stage 1: **(1) Universal sixth-order stationarity at** $H_1$ ($\partial_t s_4\vert_0 = \partial_t s_6\vert_0 = 0$, Thm. S9.2); **(2) Analytic explanation of Kumar–Haldane's numerical trend** showing ordinary repulsive two-body radial shells $A_0(R)$ bend $s_6$ strictly downward ($\sim -I_h R^3/12$, Thm. S12.1); **(3) Static positive-semidefinite projected three-body counterexample** ($H_1 + t V_R$, $V_R \ge 0$) crossing $5/144$ at large finite $R$ (Thm. S11.1); **(4) Conditional rigidity at exact saturation** ($s_4 = 1/12$, $w_- = 0$) for rapidly decaying gapped, clustering radial pair parents with ordered Ward identity (Thm. S14.1); **(5) Disjoint real-space counting windows (Sec. S13), soft density-pair aperture readout (Sec. S16)**, finite-sphere ED chord-vs-geodesic diagnostics, verified 38-citation bibliography, and 2-page Letter End Matter. | General many-body exact-saturation rigidity beyond radial pair parents remains explicitly labeled `OPEN`. The 55-page Supplemental Material remains AI-generated without manual stylistic polishing. |

---

## Packaging & Data Availability Note

This public GitHub / Zenodo release intentionally bundles the **compilable author-attributed Letter LaTeX source, vector figures, compiled 7-page Letter PDF, and 55-page Supplemental Material PDF**. Auxiliary finite-sphere numerical tables and private symbolic audit / solver scripts referenced inside the Supplemental Material (such as `check_s14_audit.py` and the $N = 6\text{–}10$ finite-sphere datasets) are **not** bundled in this public kit release and are available from the author upon reasonable request.

---

## Local Compilation

With TeX Live (`revtex4-2`, `latexmk`, `pdflatex`, `bibtex`):

```bash
cd showcase/fqh-letter/final-letter
latexmk -pdf -interaction=nonstopmode main.tex
```

---

## 中文简要说明

本目录同时收录了使用本框架完成的分数量子霍尔效应（$\nu = 1/3$ Laughlin 相六阶结构因子猜想）Letter 的两个阶段：

- **`baseline-autonomous/`（Harness + Skills 自主直出基线，5 页正文 + 15 页 SM）**：直接自主证明了等谱准局域反例族——同时固定两个手性剪切权重（$s_4 = s_4^0 + \epsilon$，$\epsilon > 0$）且 $\Delta s_6/R^4 \to \epsilon/24$（基线正文 Eq. (2)），并给出平滑交换分布的应变空间 $(U,V)$ 伸缩律，同时保持每个对称扇区有限球面能谱一致与局域收敛。
- **`final-letter/`（已署名终稿 Letter 源码 + 7 页正文 PDF + 55 页 SM PDF）**：在后续人工引导下新增五项核心突破——① **普适六阶驻定定理**（$H_1$ 处 $\partial_t s_4\vert_0 = \partial_t s_6\vert_0 = 0$，Thm. S9.2）；② **普通排斥二体径向壳层下弯**（$A_0(R)$ 使 $s_6$ 严格下弯，$-I_h R^3/12$，Thm. S12.1），解析解释 Kumar–Haldane 数值；③ **静态正半定投影三体相互作用**在有限大 $R$ 越过 $5/144$（Thm. S11.1）；④ **精确饱和点径向二体母哈密顿量条件刚性定理**（$s_4 = 1/12$，Thm. S14.1）；⑤ **实空间不交计数窗口（Sec. S13）与软密度对孔径读数（Sec. S16）**、球面 ED 弦长/测地诊断及 2 页 Letter End Matter。
- **AI 使用声明**：**本稿件使用 Open Inquiry Kit 框架配合 GPT-6.2 Astra 完成（消耗约 100 美元 Pro 周额度的 50%）；Letter 正文已充分经过作者（Hongyi Liu，西湖大学理学院）审阅并人工改写，55 页补充材料（SM）仍为 AI 撰写且尚未经过人工润色；作者对全部科学内容与结论承担完全责任。** **本 Letter 未投稿至任何期刊、未经同行评审；REVTeX 的 `prl` 文档类选项仅作为排版规范使用。**
- **数据与脚本说明**：本公开发行包仅随附可编译论文源码、矢量图、7 页正文 PDF 与 55 页 SM PDF；SM 中提及的辅助有限球面数值表与符号审计脚本未随本工具包公开打包，可向作者合理索取。
