# Release Notes

## Open Inquiry Kit v2.1.1 (Author-attributed Letter, Aligned Disclosures & Zenodo/GitHub Release)

Final polish on top of v2.1.0 for GitHub and Zenodo readiness:
- **Author-attributed final Letter**:
  - Added author signature (**Hongyi Liu**, School of Science, Westlake University) and a bold **AI-Assisted Research Disclosure** to [`showcase/fqh-letter/final-letter/main.tex`](showcase/fqh-letter/final-letter/main.tex) and recompiled a balanced 7-page `main.pdf` alongside the 55-page `supplement.pdf`.
- **Aligned Data Availability & Stage 1 vs. Stage 2 factual comparison**:
  - Updated `Data availability` in `main.tex` and [`showcase/fqh-letter/README.md`](showcase/fqh-letter/README.md) (Option B) to match the exact packaged files cleanly without bundling private audit/solver scripts.
  - Corrected the Stage 1 vs. Stage 2 table across `README.md`, `README.zh-CN.md`, `VALIDATION.md`, `VALIDATION.zh-CN.md`, and `showcase/fqh-letter/README.md` to credit Stage 1 accurately for $s_4 = s_4^0 + \epsilon$, $\Delta s_6/R^4 \to \epsilon/24$, both circular shear weights, and $(U,V)$ scaling, while highlighting Stage 2's five new breakthroughs (Thm. S9.2, Thm. S12.1, Thm. S11.1, Thm. S14.1, and Secs. S13/S16).
- **Fixed Chinese guide template pointer**:
  - Updated Chapter 2 of [guide/开放问题研究使用指南.md](guide/开放问题研究使用指南.md) to explicitly point Chinese readers to `examples/problem-card.template.zh-CN.md` and rebuilt the 9-page PDF.

---

## Open Inquiry Kit v2.1.0 (GitHub & Zenodo Public Release)

International English-first release prepared for GitHub and Zenodo distribution, bundling a real-world fractional quantum Hall Letter showcase alongside the independent weighted-ring transfer validation.

### Highlights in v2.1.0
- **English-first documentation & guides**:
  - Rewrote [README.md](README.md), [VALIDATION.md](VALIDATION.md), [RELEASE.md](RELEASE.md), [guide/README.md](guide/README.md), [examples/](examples/), and bundled `assets/` in crisp default English, with prominent links to Chinese counterparts ([README.zh-CN.md](README.zh-CN.md), [VALIDATION.zh-CN.md](VALIDATION.zh-CN.md), [examples/problem-card.template.zh-CN.md](examples/problem-card.template.zh-CN.md)).
  - Added full English User Guide ([guide/USER_GUIDE.md](guide/USER_GUIDE.md) and [guide/USER_GUIDE.pdf](guide/USER_GUIDE.pdf)) alongside the synced Chinese User Guide ([guide/开放问题研究使用指南.md](guide/开放问题研究使用指南.md) and [guide/开放问题研究使用指南.pdf](guide/开放问题研究使用指南.pdf)).
- **Real-world FQH Letter showcase ([`showcase/fqh-letter/`](showcase/fqh-letter/))**:
  - Included **both** Stage 1 (`baseline-autonomous/`: 5-page Letter + 15-page SM from direct Harness + Skills execution) and Stage 2 (`final-letter/`: compilable Letter LaTeX source + 7-page compiled Letter + 55-page SM PDF after human-guided follow-up rounds and manual author rewriting of the main Letter).
  - Documented full transparency: developed with `GPT-6.2 Astra` (~50% of one \$100 Pro weekly quota); main Letter thoroughly reviewed and manually rewritten by the author; 55-page SM remains AI-written and unpolished; author takes full responsibility for scientific content.
- **Removed DOCX artifacts & added open-source metadata**:
  - Removed buggy `.docx` guide outputs and simplified [guide/build.py](guide/build.py) to deterministic Markdown-to-PDF builds for both English and Chinese guides.
  - Added standard MIT [LICENSE](LICENSE) and [CITATION.cff](CITATION.cff) for GitHub and Zenodo indexing.
- **Fixed `validation/transfer/SHA256SUMS` packaging bug**:
  - Preserved subdirectory `SHA256SUMS` manifests inside the release archive so the documented rebuild commands in [validation/transfer/README.md](validation/transfer/README.md) succeed cleanly without missing-file errors.

---

## Open Inquiry Kit v2.0.1

Targeted hardening release on top of v2.0.0:
1. Added `RECOVERY_PENDING_CONFIRMATION` authorization-rollback protection in [journal.py](skills/open-inquiry/scripts/journal.py) and dual fault-injection tests in [validation/test_recovery.py](validation/test_recovery.py), plus explicit documentation of `verify`'s checking scope.
2. Scoped the discriminating-action rule to major research decisions and resource commitments while allowing bounded free derivation/structure exploration; strictly separated `OPEN` (any unclosed proof) from `CONDITIONAL` (closed proof under explicit extra hypotheses).
3. Added complete optional [profiles/Letter.md](skills/open-inquiry/profiles/Letter.md) author-reading profile.
4. Verified complete private provenance index in the author's local `retrospective/` while keeping private logs out of public releases.
5. Distinguished end-to-end verified WSL Codex CLI capabilities from installation-path-compatible clients and clarified the scope of the 9-second read-only `/goal` startup check.

---

Verify file integrity from the kit root with:

```bash
sha256sum -c SHA256SUMS
```
