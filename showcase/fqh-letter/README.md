# Showcase Case Study: Fractional Quantum Hall Sixth-Order Structure-Factor Letter

This directory archives a real-world theoretical physics study on the $\nu = 1/3$ Laughlin fractional quantum Hall (FQH) phase: whether the sixth-order guiding-center structure-factor coefficient obeys the Kumar–Haldane upper bound $s_6 \le 5/144$ when the quartic shear response $s_4 \ge 1/12$ is constrained.

We present **two stages** side by side to make the progression from autonomous exploration to a fully author-rewritten manuscript completely transparent:

1. **Stage 1 (`baseline-autonomous/`)** — Direct autonomous baseline produced with **Open Inquiry Kit v2.1.1** (`GPT-6.2 Astra`, documented on Zenodo: [10.5281/zenodo.24684472](https://doi.org/10.5281/zenodo.24684472)).
2. **Stage 2 (`final-letter/`)** — **Author-rewritten revised Letter and Supplemental Material (2026-12-21)** by **Hongyi Liu** (School of Science, Westlake University), who completely rewrote **both** the 6-page main Letter (`main.pdf`) and the 31-page Supplemental Material (`supplement.pdf`), added the Gaussian-screened Coulomb application, revised all proofs and figures, and independently verified every algebraic and finite-sphere calculation. Only the compiled PDFs are redistributed here; the author's revised LaTeX sources are not included in this package.

---

## AI Use Disclosure

> **AI Use Disclosure.** GPT-6.2 Astra assisted with an early draft in the *Open Inquiry Kit* **v2.1.1** workflow, documented on [Zenodo (10.5281/zenodo.24684472)](https://doi.org/10.5281/zenodo.24684472). The author (**Hongyi Liu**, School of Science, Westlake University) **completely rewrote both the main Letter and the Supplemental Material**, added the Gaussian-screened Coulomb potential exclusion, revised the proofs and figures, and independently verified all algebraic and finite-sphere calculations. GPT-6.2 Sol and Gemini 4 Neon assisted with review, editing, and revisions to the verification and plotting scripts. **The author takes full responsibility for all scientific claims, derivations, figures, and conclusions in the revised Letter and Supplemental Material.** The manuscript is not peer-reviewed; REVTeX `prb` is used purely as a formatting convention.

---

## Stage 1 (v2.1.1 Baseline) vs. Stage 2 (Author-Rewritten Revised Edition)

| Stage | Directory & Artifacts | What Was Established |
|---|---|---|
| **Stage 1: Open Inquiry Kit v2.1.1 Autonomous Baseline** | [`baseline-autonomous/`](baseline-autonomous/)<br>• [main.pdf](baseline-autonomous/main.pdf) (5 pp.)<br>• [supplement.pdf](baseline-autonomous/supplement.pdf) (15 pp.) | Direct autonomous execution with **Open Inquiry Kit v2.1.1** (`GPT-6.2 Astra`) proved the **isospectral quasi-local counterexample family**: fixing both circular shear weights at $s_4 = s_4^0 + \epsilon$ ($\epsilon > 0$) with $\Delta s_6 / R^4 \to \epsilon / 24$ as transfer radius $R$ grows, along with smooth-profile $(U, V)$ strain-space scaling, while preserving identical finite-sphere spectra in every symmetry sector and local convergence to the Laughlin seed. |
| **Stage 2: Author-Rewritten Revised Letter & Supplemental Material (2026-12-21)** | [`final-letter/`](final-letter/)<br>• Compiled 6-page Letter [main.pdf](final-letter/main.pdf)<br>• Compiled 31-page Supplemental Material [supplement.pdf](final-letter/supplement.pdf)<br>• Author's self-written revised edition; compiled PDFs only (LaTeX sources not redistributed) | **Both the main Letter and the 31-page Supplemental Material were completely rewritten, revised, and independently verified by the author**, covering: **(1) Fixed-shear isospectral family** (Secs. S1–S7); **(2) Universal sixth-order linear stationarity at $H_1$** ($\dot s_4 = \dot s_6 = 0$, Secs. S8–S9); **(3) Opposite static curvatures**—positive three-body crossing $V_R$ vs. negative repulsive annular pair source $A_0(R)$ explaining prior numerics (Secs. S10–S12); **(4) Exact-saturation rigidity under (A1)–(A4)** plus the new **Gaussian-screened Coulomb potential exclusion** proving $s_4 > 1/12$ even after finitely many pseudopotential changes (Sec. S14); and **(5) Real-space counting windows (Sec. S13), finite-sphere chord/geodesic checks (Sec. S15), and density-pair aperture probes (Sec. S16)**. General many-body exact-saturation rigidity and whether radial two-body interactions can exceed $5/144$ remain explicitly marked open. |

---

## Packaging & Data Availability

This public release bundles the **compiled PDFs of the author's self-written revised Letter (6 pages) and Supplemental Material (30 pages)**, together with the Stage 1 autonomous-baseline PDFs. The author's revised LaTeX sources and figures are not redistributed in this package. Auxiliary numerical tables and scripts for plotting and algebraic checks are available from the author upon reasonable request.

---

## Sources Availability

The author's self-written revised Letter and Supplemental Material are redistributed as compiled PDFs only (`final-letter/main.pdf`, `final-letter/supplement.pdf`); their LaTeX sources are not included in this public package. The Stage 1 autonomous baseline (`baseline-autonomous/`) is likewise provided as compiled PDFs. Auxiliary numerical tables and scripts are available from the author upon reasonable request.

---

## 中文简要说明

本目录并列收录分数量子霍尔效应（$\nu = 1/3$ Laughlin 相六阶引导中心结构因子猜想）研究的两个阶段：

- **`baseline-autonomous/`（Open Inquiry Kit v2.1.1 自主直出基线，5 页正文 + 15 页 SM）**：使用 **v2.1.1** 自主直出的早期结果（`GPT-6.2 Astra`，归档于 Zenodo `10.5281/zenodo.24684472`），直接证明了固定双圆剪切权重的等谱准局域反例族（$s_4 = s_4^0 + \epsilon$，$\Delta s_6/R^4 \to \epsilon/24$）与应变空间 $(U,V)$ 伸缩律，同时保持各对称扇区有限球面能谱完全一致。
- **`final-letter/`（作者完全重写并独立负责的 2026-12-21 自写修订版：6 页正文 `main.pdf` + 31 页补充材料 `supplement.pdf`，仅收录编译后 PDF）**：**新版正文与 31 页补充材料均由作者（Hongyi Liu，西湖大学理学院）重新完全撰写、修订证明与配图，并独立核验全部代数与有限球面计算**，新增高斯屏蔽库仑势排除定理（Eq. (11) / Sec. S14），覆盖等谱固定剪切族、$H_1$ 处六阶线性驻定定理、正半定三体上穿与排斥环状二体下弯的相反静态曲率、精确饱和条件刚性，以及实空间计数窗口、有限球面检验与密度对孔径探测。自写版本的 LaTeX 源码不随本公开包发布。
- **AI 使用声明**：早期草稿由 `GPT-6.2 Astra` 在 *Open Inquiry Kit* **v2.1.1** 工作流中辅助生成（见 Zenodo `10.5281/zenodo.24684472`）；**新版正文与补充材料均由作者完全重写并独立核验，新增高斯屏蔽库仑势应用，作者对全部科学论断、推导、图表与结论承担完全责任**。`GPT-6.2 Sol` 与 `Gemini 4 Neon` 参与了审校、文字编辑以及核验/绘图脚本修订。本稿未经同行评审，REVTeX `prb` 仅作排版规范使用。
