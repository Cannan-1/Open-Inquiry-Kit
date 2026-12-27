# Open Inquiry Kit 技术报告

**中文技术报告** · [English Edition](ARCHITECTURE.md) · [项目主页](README.zh-CN.md) · [长任务操作手册](guide/长任务与复核.md) · [FQH 实战案例](showcase/fqh-letter/README.md) · [验证套件](VALIDATION.zh-CN.md)

Open Inquiry Kit（`$open-inquiry`，v3.3.0）是一套运行在本地项目目录中的开放科研工作流与状态核验工具，核心脚本仅使用 Python 3.10+ 标准库，不依赖外部数据库或网络服务。本文归纳大语言模型参与开放科学问题研究时的典型痛点，并逐一说明系统各模块的解决思路与底层实现机制。

---

## 开放问题研究中的主要痛点

将大语言模型用于长周期的理论推导、算法构造或经验分析时，常见问题集中在七个方面：

1. **目标漂移与中断回滚风险**：主命题难以证明时，模型容易暗中附加额外条件或转而解决更弱的特例，并在结论中按原命题汇报；跨会话出现文件损坏或最新记录缺失时，若直接退回旧检查点，还会重新激活已被撤销的旧授权与旧预算。
2. **上下文开销与流程过载**：将全部工作流说明一次性挂载进上下文，会挤占推导所需的工作记忆；将面向大型论文的多角色审稿与原文回执机制用于中小型单会话问题，则会消耗大量步骤维护元信息。
3. **局部修改引发不必要的全局失效**：证明完成后润色论文措辞，若正文与证明共享同一校验链，每次修改文字都会使所有定理的复核状态失效；在深层引理链中微调某一步局部推导而未改变对外结论时，按字节传递也会触发下游全部定理重审。
4. **受阻时原地重试与盲目延伸**：关键引理卡住时，模型倾向于在同一表征下反复微调，而较少退回下游核查实际需要的估计强度；拿到初步结果后，也缺乏衡量是否值得继续投入预算的判断依据。
5. **大型项目收尾漏审与确认偏差**：包含数十个推导文件、数值脚本与附录的项目容易出现目录文件与命题图脱节；让审稿会话直接阅读原证明，则容易顺着既有推导忽略隐含假设或漏洞。
6. **成文冗余、防御性措辞与新意误判**：自动生成的初稿常混入与主线无关的支线、免责套话与过度对冲表达；评估创新性时往往停留在术语表面对比，未检验结论是否只是邻近文献的等价表述或直接推论。
7. **研究历史难以取舍**　保存了上千份推导，接续时仍要回答哪些结论值得沿用。两种方法可能在同一处丢失信息，而今天刚证明的估计恰好能补上早先某条路线的缺口。

系统将作者决策、本地核验和科研推导分成三层。`skills/open-inquiry/scripts/` 下的八个标准库脚本负责状态核验、检索和复核组织。

```mermaid
%%{init: {'theme': 'base', 'flowchart': {'curve': 'basis', 'padding': 12, 'nodeSpacing': 18, 'rankSpacing': 26, 'wrappingWidth': 220}, 'themeVariables': {'primaryColor': '#f8fafc', 'primaryTextColor': '#0f172a', 'primaryBorderColor': '#64748b', 'lineColor': '#475569', 'secondaryColor': '#f1f5f9', 'tertiaryColor': '#ffffff', 'edgeLabelBackground': '#ffffff'}}}%%
flowchart TB
    subgraph Sovereign["作者控制层（原题 · 硬条件 · 预算）"]
        direction LR
        P1["原题与硬条件"]:::auth --- P2["预算与预留线"]:::auth --- P3["路由确认与改题授权"]:::auth
    end
    subgraph Kernel["本地校验脚本（Python 标准库 · 离线）"]
        direction LR
        K1["日志与研究记忆"]:::kern --- K2["规模路由校验"]:::kern --- K3["双轨哈希与盲审包"]:::kern
    end
    subgraph Agent["研究代理执行层（探索 · 证明 · 写作）"]
        direction LR
        A1["表征切换与跨界迁移"]:::agent --- A2["工作引理与下游倒推"]:::agent --- A3["主线取舍与成文"]:::agent
    end
    Sovereign -->|"边界与授权"| Kernel -->|"校验约束与摘要"| Agent
    style Sovereign fill:#f8fafc,stroke:#818cf8,stroke-width:1.5px,color:#1e1b4b
    style Kernel fill:#f8fafc,stroke:#94a3b8,stroke-width:1.5px,color:#0f172a
    style Agent fill:#f8fafc,stroke:#38bdf8,stroke-width:1.5px,color:#0c4a6e
    classDef auth fill:#eef2ff,stroke:#4f46e5,stroke-width:1.5px,color:#1e1b4b;
    classDef kern fill:#f1f5f9,stroke:#334155,stroke-width:1.5px,color:#0f172a;
    classDef agent fill:#f0f9ff,stroke:#0284c7,stroke-width:1.5px,color:#0c4a6e;
```

| 脚本模块 | 核心职责 |
|---|---|
| [`inquiry.py`](skills/open-inquiry/scripts/inquiry.py) | 统一命令行入口，聚合规模路由、进度摘要、影响预估、冻结总审与发版打包 |
| [`journal.py`](skills/open-inquiry/scripts/journal.py) | Schema 4 跨平台原子检查点、内容寻址证据池、`HEAD` 高水位防回滚与原题锚定 |
| [`claims.py`](skills/open-inquiry/scripts/claims.py) | Schema 2 命题有向无环图、`uses.via` 前提消解、反证引用与科学/展示双轨哈希 |
| [`routes.py`](skills/open-inquiry/scripts/routes.py) | 规模路由签名校验、Schema 3 多路径证明、`oik:unit` 单文件分块与契约边界截断 |
| [`continuity.py`](skills/open-inquiry/scripts/continuity.py) | 只读接续摘要、焦点滞留检测与基于净预算的期望信息排程 |
| [`review.py`](skills/open-inquiry/scripts/review.py) | `scope.json` 双向覆盖差集、快照冻结、四角色隔离盲推分包与异议互斥裁决 |
| [`memory.py`](skills/open-inquiry/scripts/memory.py) | 合并精选成果与路线缺口，绑定来源版本，保留替代关系并标出失效条目 |
| [`synthesis.py`](skills/open-inquiry/scripts/synthesis.py) | 归并共同障碍，列出可能的衔接和范围差异，提示何时重新判断主线 |

---

## 目标锚定、跨平台原子日志与防回滚恢复

为解决目标漂移与中断回滚问题，系统在日志和命题图中区分三个独立目标字段：`target` 固定为作者最初提出的问题，`active_target` 指向当前攻关的子引理，`focus.json` 中的 `paper` 记录论文主线。Schema 4 在首次关联命题图时，会将原题的 `{id, statement, assumptions}` 写入不可变的 `target_anchor`。后续任何常规存档或异常恢复均不得改动这三个字段；若作者确需修订原题，必须将旧范围、新范围、理由与授权写入本地文件，并在存档时显式传入 `--amend-target inquiry/amendment.md`（即使开启 `--hash-only`，该修订授权文件仍会全文内联归档）。

状态持久化由 [`journal.py`](skills/open-inquiry/scripts/journal.py) 在 `.research-journal/` 中以附加式不可变日志实现：包含带规范 JSON SHA-256 信封的 `records/000000001.json...`、内容寻址对象池 `objects/<sha256>`（默认 $\le 10\,\text{MiB}$ 内联存储，大文件支持 `--hash-only`）、单调递增高水位文件 `HEAD` 以及索引视图 `STATE.md`。并发写入在 POSIX 下采用目录 `flock` 与父目录 `fsync`，在 Windows 下采用 `.writer.lock` 字节范围锁（`msvcrt.locking`）与同目录刷盘临时文件原子 `os.replace`。

```mermaid
%%{init: {'theme': 'base', 'flowchart': {'curve': 'basis', 'padding': 12, 'nodeSpacing': 18, 'rankSpacing': 26, 'wrappingWidth': 220}, 'themeVariables': {'primaryColor': '#f8fafc', 'primaryTextColor': '#0f172a', 'primaryBorderColor': '#64748b', 'lineColor': '#475569', 'secondaryColor': '#f1f5f9', 'tertiaryColor': '#ffffff', 'edgeLabelBackground': '#ffffff'}}}%%
flowchart TD
    U(["未初始化"]):::kern -->|"save --base 0"| Clean(["CLEAN 正常态"]):::ok
    Clean -->|"常规存档（原题锚定）"| Clean
    Clean -->|"写索引前崩溃"| Stale["STALE_INDEX 索引过期"]:::gate
    Stale -->|"restore 重建索引"| Clean
    Clean -->|"高序号记录缺失或损坏"| Hold["RECOVERY_PENDING_CONFIRMATION"]:::hold
    Hold -->|"核实后 --confirm-recovery"| Clean
    classDef kern fill:#f1f5f9,stroke:#334155,stroke-width:1.5px,color:#0f172a;
    classDef gate fill:#fffbeb,stroke:#d97706,stroke-width:1.5px,color:#78350f;
    classDef ok fill:#ecfdf5,stroke:#059669,stroke-width:1.5px,color:#064e3b;
    classDef hold fill:#fff1f2,stroke:#e11d48,stroke-width:1.5px,color:#881337;
```

若最新检查点写入后仅在更新 `STATE.md` 前中断，运行 `restore` 即可安全重建索引。但若检测到当前最高有效记录序号低于 `HEAD`，或较新的记录文件、归档对象校验失败，系统会进入 `RECOVERY_PENDING_CONFIRMATION` 状态：旧检查点中的 `authorization`、`budget`、`next` 三个控制字段会被强制挂起，普通 `save` 和 `verify` 均被拒绝，直至核实最新授权和余额后通过 `--confirm-recovery` 解除。跨会话恢复时，[`continuity.py`](skills/open-inquiry/scripts/continuity.py) 提供的只读命令 `inquiry.py brief` 还会对比实时工作文件改动（存在未归档改动时标记 `RECONCILE`），并沿 `parent_sha256` 链回溯检查——若同一 `active_target` 连续 $\ge 3$ 次存档未完成而 `obstacle` 或 `next` 持续变化，则输出焦点滞留告警。

---

## 按需加载与任务规模路由

为降低静态上下文占用并避免中小型课题承受不必要的治理开销，系统从指令挂载和工作流路由两方面进行隔离。

安装器只复制 `skills/open-inquiry/` 目录。根目录的技术报告、指南、案例和验证套件不随技能加载。入口 [`SKILL.md`](skills/open-inquiry/SKILL.md) 全文按 `o200k_base` 计为 **746 tokens**。20 份专题说明和 2 份出版规范分阶段读取。

```mermaid
%%{init: {'theme': 'base', 'flowchart': {'curve': 'basis', 'padding': 12, 'nodeSpacing': 18, 'rankSpacing': 26, 'wrappingWidth': 220}, 'themeVariables': {'primaryColor': '#f8fafc', 'primaryTextColor': '#0f172a', 'primaryBorderColor': '#64748b', 'lineColor': '#475569', 'secondaryColor': '#f1f5f9', 'tertiaryColor': '#ffffff', 'edgeLabelBackground': '#ffffff'}}}%%
flowchart LR
    Core(["入口 SKILL.md · 746 tokens"]):::auth
    Core -->|"立题与探索"| G1["scoping · discovery · persistence"]:::agent
    Core -->|"状态与依赖"| G2["dispatch · state · claims"]:::kern
    Core -->|"撰写正文"| G3["mainline · writing"]:::ok
    Core -->|"格式交付"| G4["Option A / B / C 规范"]:::ok
    Core -->|"接续与取舍"| G5["memory · strategy"]:::agent
    classDef auth fill:#eef2ff,stroke:#4f46e5,stroke-width:1.5px,color:#1e1b4b;
    classDef kern fill:#f1f5f9,stroke:#334155,stroke-width:1.5px,color:#0f172a;
    classDef agent fill:#f0f9ff,stroke:#0284c7,stroke-width:1.5px,color:#0c4a6e;
    classDef ok fill:#ecfdf5,stroke:#059669,stroke-width:1.5px,color:#064e3b;
```

在代码层，常规 Schema 2 检查通过单元测试保证不导入 `routes`、`review` 与 `continuity` 模块。在写作规范层面，叶子文件只界定各节职责、验收条件与禁忌模式，不强制固定段落句数，保留模型按具体证据组织篇幅的自主权。

**开工前规模路由与用户签名**：对于仅改稿、独立审稿或独立文献定位任务，直接加载对应模块，不初始化日志与路由。对于新开研究项目，模型在开始实质推导前须先停下来向用户确认规模档位，通过 `inquiry.py route`（[`dispatch.md`](skills/open-inquiry/references/dispatch.md)）写入 `inquiry/route.json`：

```mermaid
%%{init: {'theme': 'base', 'flowchart': {'curve': 'basis', 'padding': 12, 'nodeSpacing': 18, 'rankSpacing': 26, 'wrappingWidth': 220}, 'themeVariables': {'primaryColor': '#f8fafc', 'primaryTextColor': '#0f172a', 'primaryBorderColor': '#64748b', 'lineColor': '#475569', 'secondaryColor': '#f1f5f9', 'tertiaryColor': '#ffffff', 'edgeLabelBackground': '#ffffff'}}}%%
flowchart TD
    Entry(["调用 $open-inquiry"]):::auth
    Entry -->|"只改稿 / 定位"| Fast(["无日志直通"]):::ok
    Entry -->|"新开课题研究"| Ask{{"暂停并确认课题规模"}}:::gate
    Entry -->|"只查进度"| Brief(["只读诊断"]):::kern
    Ask --> Sign["用户确认并签名 route.json"]:::auth
    Sign -->|"中小课题默认"| Compact(["compact · 禁用重型模块"]):::ok
    Sign -->|"长程大工程"| Campaign(["campaign · 按需启用分包"]):::agent
    classDef auth fill:#eef2ff,stroke:#4f46e5,stroke-width:1.5px,color:#1e1b4b;
    classDef kern fill:#f1f5f9,stroke:#334155,stroke-width:1.5px,color:#0f172a;
    classDef agent fill:#f0f9ff,stroke:#0284c7,stroke-width:1.5px,color:#0c4a6e;
    classDef gate fill:#fffbeb,stroke:#d97706,stroke-width:1.5px,color:#78350f;
    classDef ok fill:#ecfdf5,stroke:#059669,stroke-width:1.5px,color:#064e3b;
```

- `inquiry.py route propose` 绑定当前 `problem-card.md` 的 SHA-256 生成待签提案（`decision: "PENDING"`），并在参数校验阶段限制 `compact` 档仅包含 `journal` 与 `schema2`。
- `inquiry.py route sign` 要求审批记录保存在独立于 `inquiry/route.json` 的文件中，检查 `decision == "APPROVED"`，拒绝 `agent`、`assistant`、`auto`、`self`、`pending` 及常见模型名等占位署名，并将审批文件哈希写入 `inquiry/route.json`。
- `routes.py` 与 `review.py` 在入口处调用 `check_route()`：在 `compact` 路由下，任何升级 Schema 3 或运行 `freeze` / `audit` / `release` 的调用都会直接失败退出；若 `problem-card.md` 后续发生修改，既有路由自动失效，需重新确认。

---

## 双轨哈希与受控依赖传播

为解决“修改论文措辞误伤已证定理”与“上游局部改证引发下游全树重审”两个问题，命题治理采用两层双轨哈希设计。

### 科学证据轨与文稿展示轨分离（[`claims.py`](skills/open-inquiry/scripts/claims.py) Schema 2）

Schema 2 将推导手稿、数据脚本归入**科学证据轨（`claim.basis`）**，将面向读者的论文正文与排版源码归入独立的**文稿展示轨（`presentation`）**：

```mermaid
%%{init: {'theme': 'base', 'flowchart': {'curve': 'basis', 'padding': 12, 'nodeSpacing': 18, 'rankSpacing': 26, 'wrappingWidth': 220}, 'themeVariables': {'primaryColor': '#f8fafc', 'primaryTextColor': '#0f172a', 'primaryBorderColor': '#64748b', 'lineColor': '#475569', 'secondaryColor': '#f1f5f9', 'tertiaryColor': '#ffffff', 'edgeLabelBackground': '#ffffff'}}}%%
flowchart TB
    subgraph Pres["文稿展示轨（论文正文 · 图表排版）"]
        direction TB
        T1["仅润色措辞或调整版式"]:::agent --> T2["展示指纹 presentation 更新"]:::agent --> T3(["ack-presentation · 定理免重审"]):::ok
    end
    subgraph Sci["科学证据轨（推导底稿 · 原始数据）"]
        direction TB
        D1["修改底层推导或实验数据"]:::hold --> D2["定理指纹 claim.basis 变更"]:::kern --> D3(["下游定理与交付检查同步拦截"]):::hold
    end
    style Pres fill:#f8fafc,stroke:#38bdf8,stroke-width:1.5px,color:#0c4a6e
    style Sci fill:#f8fafc,stroke:#fda4af,stroke-width:1.5px,color:#881337
    classDef kern fill:#f1f5f9,stroke:#334155,stroke-width:1.5px,color:#0f172a;
    classDef agent fill:#f0f9ff,stroke:#0284c7,stroke-width:1.5px,color:#0c4a6e;
    classDef ok fill:#ecfdf5,stroke:#059669,stroke-width:1.5px,color:#064e3b;
    classDef hold fill:#fff1f2,stroke:#e11d48,stroke-width:1.5px,color:#881337;
```

仅修改 `presentation` 中的文字或排版时，核对无误后执行 `ack-presentation` 即可，底层所有 `PROVED` 命题与 `INDEPENDENT` 审稿回执保持有效；反之，一旦科学证据轨中的任一文件发生字节变化，不仅依赖它的下游命题立即失效，交付检查（`check --delivery`）也会同步拦截。若某篇文稿本身包含某条命题的唯一证明，系统要求将其保留在科学证据轨中，直至证明单独归档。

在依赖逻辑上，Schema 2 同时执行四项校验：拓扑排序禁止环依赖；已定论的演绎节点（`PROVED`、`REFUTED`、`CONDITIONAL`）不得依赖 `OPEN`、`SUPERSEDED` 或纯经验节点 `EMPIRICAL_SUPPORT`；依赖条件引理 `L` 时须原样继承其前提，或通过 `uses` 显式指明由已证直接兄弟节点 `A` 精确消解（`"uses": {"L": {"via": {"x > 1": "A"}}}`）；依赖被推翻节点时必须显式声明 `"negated": true`。

### 对外契约轨、内部证据轨与单文件分块（[`routes.py`](skills/open-inquiry/scripts/routes.py) Schema 3）

在获批启用 `schema3` 的长程项目中，每个命题进一步区分**对外契约指纹（`contract`）**（对陈述、假设、`exports` 导出承诺与 `revision` 哈希）与**内部证据指纹（`basis`）**（对证明文件字节与父节点导入摘要哈希），并支持同一命题挂接多条替代证明路线。对于包含多个引理的单份 Markdown 文件，可通过 `<!-- oik:unit ID --> ... <!-- oik:end -->` 切分：块外公共记号与标记目录计入 `shared` 哈希，块内推导计入各自 `units[id]` 哈希，修改单个引理块不会牵连同文件的兄弟引理，修改公共记号则会同时命中引用该文件的全部引理。

```mermaid
%%{init: {'theme': 'base', 'flowchart': {'curve': 'basis', 'padding': 12, 'nodeSpacing': 18, 'rankSpacing': 26, 'wrappingWidth': 220}, 'themeVariables': {'primaryColor': '#f8fafc', 'primaryTextColor': '#0f172a', 'primaryBorderColor': '#64748b', 'lineColor': '#475569', 'secondaryColor': '#f1f5f9', 'tertiaryColor': '#ffffff', 'edgeLabelBackground': '#ffffff'}}}%%
flowchart TD
    Edit["上游引理 P 内部局部改证"]:::agent
    Edit --> B["内部证据轨 basis 改变"]:::kern
    Edit --> C["对外契约轨 contract 未变"]:::ok
    B & C --> Q{{"直接下游 Q 单路径核验原文 quote"}}:::gate
    Q -->|"满足 5 项边界条件"| Stop(["在 Q 处截断 · 下游 R 免重审"]):::ok
    Q -->|"任一条件缺失"| Prop(["继续向下游传递 · R 待复核"]):::hold
    classDef kern fill:#f1f5f9,stroke:#334155,stroke-width:1.5px,color:#0f172a;
    classDef agent fill:#f0f9ff,stroke:#0284c7,stroke-width:1.5px,color:#0c4a6e;
    classDef gate fill:#fffbeb,stroke:#d97706,stroke-width:1.5px,color:#78350f;
    classDef ok fill:#ecfdf5,stroke:#059669,stroke-width:1.5px,color:#064e3b;
    classDef hold fill:#fff1f2,stroke:#e11d48,stroke-width:1.5px,color:#881337;
```

证明修改默认仍沿依赖边向全树传递（即使上游标记 `same_contract: true`，直接消费者 `Q` 仍须重新复核）。只有当以下五项条件同时满足时，失效传播才会在 `Q` 处截断，从而保留下游 `R` 的既有签收：
1. `Q` 仅有唯一一条证明路径，且自身证明字节、依赖列表、`uses`、`consumes` 与审查等级均未变化；
2. `Q` 对每一个直接父节点都在 `consumes` 中显式列出了非空 `exports` 条目（存在任一未声明契约的父节点即关闭截断）；
3. 所有直接父节点的对外 `contract` 指纹未变；
4. 下游 `R` 对 `Q` 同样声明了 `consumes`，且不存在绕过 `Q` 直连 `P` 的依赖边；
5. `Q` 的新回执在 `checks` 中为每条契约提供了 `quote` 与 `why`，且 `validate_checks()` 在字节层面确认 `quote` 确系 `Q` 所选证据块（`parts`）中的逐字子串。

---

## 研究记忆、共同障碍与路线重启

假设两条推导都涉及非负量 $S(R)$。一条需要控制级数 $\sum_{R\geq 1} S(R)R^{-5/2}$，另一条需要余项 $R^{-3/2}S(R)$ 趋于零。两处都可以用同一个充分条件

$$
S(R)\leq C R^p,\qquad p<\frac32,
$$

其中 $C$ 与正整数 $R$ 无关。即使把 $p$ 从 $5/3$ 降到 $3/2$，第一条路线的上界仍是调和级数，第二条只得到有界性。降到 $4/3$ 后，上界分别变成 $C R^{-7/6}$ 和 $C R^{-1/6}$。这时应该重读两处推导，检查它们使用的 $S$、常数和极限顺序是否真的相同。这个[合成算例](skills/open-inquiry/assets/memory.example.json)也说明了为什么值得保存一条路线停下时所缺的条件。

```mermaid
%%{init: {'theme': 'base', 'flowchart': {'curve': 'basis', 'padding': 12, 'nodeSpacing': 32, 'rankSpacing': 44, 'wrappingWidth': 220}, 'themeVariables': {'primaryColor': '#f8fafc', 'primaryTextColor': '#0f172a', 'primaryBorderColor': '#64748b', 'lineColor': '#475569', 'secondaryColor': '#f1f5f9', 'tertiaryColor': '#ffffff', 'edgeLabelBackground': '#ffffff'}}}%%
flowchart TD
    A(["已核验检查点"]):::auth --> B["合并本次记忆增量"]:::kern
    B --> C{{"证据版本一致？"}}:::gate
    C -->|"否"| D["标记待复核"]:::hold
    C -->|"是"| E["核心成果与路线缺口"]:::kern
    E -->|"两条路线的需求"| F["归并跨路线共同障碍"]:::kern
    E -->|"需求与已有成果"| G["逐项比对范围与证据"]:::kern
    G -->|"有差异"| H["定位缺失的推论"]:::agent
    G -->|"候选衔接"| I["回代原证明"]:::agent
    F --> L["核查各处调用"]:::agent
    L --> J["重新选择下一步"]:::agent
    H --> J
    I --> J
    J --> K(["记录新证据或剩余缺口"]):::ok
    classDef auth fill:#eef2ff,stroke:#4f46e5,stroke-width:1.5px,color:#1e1b4b;
    classDef kern fill:#f1f5f9,stroke:#334155,stroke-width:1.5px,color:#0f172a;
    classDef agent fill:#f0f9ff,stroke:#0284c7,stroke-width:1.5px,color:#0c4a6e;
    classDef gate fill:#fffbeb,stroke:#d97706,stroke-width:1.5px,color:#78350f;
    classDef ok fill:#ecfdf5,stroke:#059669,stroke-width:1.5px,color:#064e3b;
    classDef hold fill:#fff1f2,stroke:#e11d48,stroke-width:1.5px,color:#881337;
```

### 从本次增量恢复当前主线

在 `compact` 和 `campaign` 中，研究者按需要把 `memory_delta` 放进现有日志草稿。[`memory.py`](skills/open-inquiry/scripts/memory.py) 只接收研究者选出的条目。`offer` 记录准确陈述、必要假设、证据性质、直接贡献和证明文件，`need` 记录某条路线真正需要的输入。长期课题通常选 5 至 15 项成果。成果与缺口各最多 15 项，失效项也占一个位置。超限时由作者或主代理说明理由后取舍，脚本不会按时间自动淘汰旧结果。

保存时，日志用本次证据清单里的文件摘要绑定每个来源。研究记忆作为独立对象存入 `objects/`，Schema 4 检查点通过 `memory_sha256` 引用它。内容未变时沿用同一对象，替代、撤下和忽略某一配对的理由留在相应检查点。每个检查点仍保留完整证据清单。读取时逐项核对记录，同一归档对象在一次记录核验中只校验一次。旧项目可以直接读取，第一次整理主线时从少量原文开始。

`brief` 最多展示三项贡献、三个缺口、一组共同障碍和两项候选衔接。`memory` 展开陈述与出处。某份证明或复核记录发生变动时，工作区先进入 `RECONCILE`。保存后，来源变更或未继续列入证据的条目须重新检查。即使日后文件内容恢复，旧条目也不会自动重新生效。经授权改题或确认损坏恢复后，重新选择当前条目。复核笔记只提供线索，独立签收仍由命题图和回执核验。

### 从共同障碍回到原证明

[`synthesis.py`](skills/open-inquiry/scripts/synthesis.py) 在同一 `topic` 下，按对象、测度、量词、见证、假设、极限顺序与尺度逐项比较。研究者负责统一记号和判断数学含义。`obstacles` 只把来自不同路线的同范围需求归为共同障碍，单一路线中的多次调用只算一次。`connections` 优先提示搁置后才出现新输入的配对。经验观察、猜想、已反驳的陈述和范围不符的记录单列差异。

例如，两个结论分别存在合格分量，仍缺少一个同时满足两个条件的分量。给二者标注不同的 `witness`，脚本就会列出这个差异。即使七项标签完全相同，也要在原来失败的那一行实际代入，检查额外条件是否消掉，再保存推导。详见[研究记忆](skills/open-inquiry/references/memory.md)。

### 局部改进与主线推进

针对同一条 `need`，一次保存至多记一项 `progress`，区分直接解决、结构改变、排除反例、附条件推进和技术改进。`strategy` 看最近三次有记录的变化。连续三次都是技术改进且没有跨过已声明门槛时，先问把当前引理做到最优后还缺什么。若每次都丢失相同信息，换一个保留该信息的表征，再证明它如何还原到原问题。门槛按精确有理数比较，进入或退出可用区间都会提示复查。路线是否继续、投入多少，仍由研究者根据[下一步的判别力](skills/open-inquiry/references/strategy.md)和剩余预算决定。

---

## 探索策略、受阻倒推与预算排程

针对受阻后原地重试与盲目延伸问题，研究阶段的参考文档将探索、转向、检验与深化固化为可复用流程：

```mermaid
%%{init: {'theme': 'base', 'flowchart': {'curve': 'basis', 'padding': 12, 'nodeSpacing': 18, 'rankSpacing': 26, 'wrappingWidth': 220}, 'themeVariables': {'primaryColor': '#f8fafc', 'primaryTextColor': '#0f172a', 'primaryBorderColor': '#64748b', 'lineColor': '#475569', 'secondaryColor': '#f1f5f9', 'tertiaryColor': '#ffffff', 'edgeLabelBackground': '#ffffff'}}}%%
flowchart TB
    subgraph S1["探索与受阻转向"]
        direction LR
        M1["立题锁定量词"]:::auth --> M2["释放自由度与对偶切换"]:::agent --> M3["受阻：下游倒推与缝合"]:::gate
    end
    subgraph S2["深化、压力测试与交付"]
        direction LR
        M4["冷重建与价值深化"]:::kern --> M5["主线删减与先例试推"]:::kern --> M6["模块化 A / B / C 交付"]:::ok
    end
    S1 -->|"通过判别检验"| S2
    style S1 fill:#f8fafc,stroke:#94a3b8,stroke-width:1.5px,color:#0f172a
    style S2 fill:#f8fafc,stroke:#6ee7b7,stroke-width:1.5px,color:#064e3b
    classDef auth fill:#eef2ff,stroke:#4f46e5,stroke-width:1.5px,color:#1e1b4b;
    classDef kern fill:#f1f5f9,stroke:#334155,stroke-width:1.5px,color:#0f172a;
    classDef agent fill:#f0f9ff,stroke:#0284c7,stroke-width:1.5px,color:#0c4a6e;
    classDef gate fill:#fffbeb,stroke:#d97706,stroke-width:1.5px,color:#78350f;
    classDef ok fill:#ecfdf5,stroke:#059669,stroke-width:1.5px,color:#064e3b;
```

- **问题界定与结构探索（[`scoping.md`](skills/open-inquiry/references/scoping.md)、[`theory.md`](skills/open-inquiry/references/theory.md)、[`discovery.md`](skills/open-inquiry/references/discovery.md)）**：先在 `problem-card.md` 明确定义域、量词、极限顺序与正反判定标准（单个合法反例可证伪全称命题，否定存在性则需排除全部合法对象）。探索时优先检查硬条件未禁用的自由度、切换数学表征或对偶描述，并通过剥离领域术语保留抽象不变量以检索跨领域工具（引入前逐项核对假设）。
- **受阻倒推与互补合并（[`persistence.md`](skills/open-inquiry/references/persistence.md)）**：保留已成立的局部界或反例，定位推理链中第一处损失阶数或缺少控制的步骤。当一般强引理受阻时，从下游调用处倒推实际所需的弱估计，重点核查后文是否对随规模增长的态族取上确界，还是仅涉及有限个特定态的矩阵元；若两条分支分别获得上界与构造，则统一约定与极限次序后直接代入衔接。
- **证据分级与价值深化（[`tests.md`](skills/open-inquiry/references/tests.md)、[`deepening.md`](skills/open-inquiry/references/deepening.md)）**：严格区分探索性扫参（Explore）、在未观测区间事先导出相反预言的判别性检验（Discriminate）以及覆盖全定义域的确认证明（Confirm）。主结论确立并存档后，按机制解释、边界刚性、分类刻画或物理/算法实现四项维度评估是否值得继续消耗净预算，深化结果单独成节点存储。
- **净预算门控与信息排程（[`continuity.py`](skills/open-inquiry/scripts/continuity.py)）**：`focus.json` 支持按 `research = max(0, cap - spent - reserve)` 扣除交付预留线，超出净预算的分支自动标为 `HOLD`；在预算可容纳的候选路线中，必做项（`obligation`）优先，当路线同时提供成功概率 $p$、正反结果信息价值 $(V_{\text{yes}}, V_{\text{no}})$ 与成本 $c$ 时，按单位成本期望信息价值

$$
\text{Score} = \frac{p V_{\text{yes}} + (1 - p) V_{\text{no}}}{c}
$$

排序（缺少量化估计时保持原始顺序，不自动补全概率）。

---

## 冻结总审、盲推隔离与正交状态模型

在 `campaign` 模式启用 `packets` 后，[`review.py`](skills/open-inquiry/scripts/review.py) 通过独立盘点与物理文件隔离解决大型稿件的漏审和确认偏差问题：

```mermaid
%%{init: {'theme': 'base', 'flowchart': {'curve': 'basis', 'padding': 12, 'nodeSpacing': 18, 'rankSpacing': 26, 'wrappingWidth': 220}, 'themeVariables': {'primaryColor': '#f8fafc', 'primaryTextColor': '#0f172a', 'primaryBorderColor': '#64748b', 'lineColor': '#475569', 'secondaryColor': '#f1f5f9', 'tertiaryColor': '#ffffff', 'edgeLabelBackground': '#ffffff'}}}%%
flowchart TD
    Step1["1. 双向覆盖查漏（scope.json 对比 claims.json）"]:::kern --> Step2["2. freeze 冻结内容寻址快照"]:::kern
    Step2 --> R1["builder / critic 审阅包"]:::agent
    Step2 --> R2["rebuild 无剧透盲推包"]:::auth
    Step2 --> R3["recompute 数值复算包"]:::agent
    R1 & R2 & R3 --> Step3{{"3. 异议互斥裁决（禁止自审自裁）"}}:::gate
    Step3 --> Step4(["4. release verify 与白名单打包"]):::ok
    classDef auth fill:#eef2ff,stroke:#4f46e5,stroke-width:1.5px,color:#1e1b4b;
    classDef kern fill:#f1f5f9,stroke:#334155,stroke-width:1.5px,color:#0f172a;
    classDef agent fill:#f0f9ff,stroke:#0284c7,stroke-width:1.5px,color:#0c4a6e;
    classDef gate fill:#fffbeb,stroke:#d97706,stroke-width:1.5px,color:#78350f;
    classDef ok fill:#ecfdf5,stroke:#059669,stroke-width:1.5px,color:#064e3b;
```

- **双向集合核对**：`audit coverage --inventory` 同时比对 `inquiry/scope.json` 通配清单与 `claims.json`，分别输出未进入命题图的 `unmapped` 文件、尚未获得独立复核依据的 `linked_without_independent_basis` 文件，以及已定论却漏出总审范围的 `outside_review` 文件（存在即阻断最终验证）。
- **快照冻结与物理盲推**：`freeze` 将声明文件写入内容寻址库并密封摘要；`audit plan --agents N` 按文件字节大小贪心均衡切分任务包。对于 `rebuild` 角色，打包过程物理剥离原始证明文件，仅复制 `blind_inputs` 指定的干净题面。
- **身份互斥与单跳沿用**：`submit` 锁定回执摘要并禁止同一 `reviewer` 身份跨角色复用；`reconcile` 禁止审稿人裁决自身提出的 `OBJECT` 异议。修订后开启新轮冻结时，`audit carry` 仅允许单跳沿用字节未变的直接审阅单元（禁止链式跨多轮沿用，所有盲推项与曾有异议项均须重审），最终由 `release pack` 按 `deliver` 白名单导出交付包。

在收尾状态记录上，系统将**目标层级**与**完成维度**正交解耦：

```mermaid
%%{init: {'theme': 'base', 'flowchart': {'curve': 'basis', 'padding': 12, 'nodeSpacing': 18, 'rankSpacing': 26, 'wrappingWidth': 220}, 'themeVariables': {'primaryColor': '#f8fafc', 'primaryTextColor': '#0f172a', 'primaryBorderColor': '#64748b', 'lineColor': '#475569', 'secondaryColor': '#f1f5f9', 'tertiaryColor': '#ffffff', 'edgeLabelBackground': '#ffffff'}}}%%
flowchart TB
    subgraph Goals["三层目标分离"]
        direction LR
        G1["target 作者原题"]:::auth --- G2["active_target 当前引理"]:::agent --- G3["paper 论文主线"]:::ok
    end
    subgraph Ortho["四维正交状态"]
        direction LR
        O1["research 科学结论"]:::kern --- O2["audit 命题审查"]:::kern --- O3["review / delivery 交付"]:::ok
    end
    Goals -->|"独立记录与核验"| Ortho
    style Goals fill:#f8fafc,stroke:#818cf8,stroke-width:1.5px,color:#1e1b4b
    style Ortho fill:#f8fafc,stroke:#6ee7b7,stroke-width:1.5px,color:#064e3b
    classDef auth fill:#eef2ff,stroke:#4f46e5,stroke-width:1.5px,color:#1e1b4b;
    classDef kern fill:#f1f5f9,stroke:#334155,stroke-width:1.5px,color:#0f172a;
    classDef agent fill:#f0f9ff,stroke:#0284c7,stroke-width:1.5px,color:#0c4a6e;
    classDef ok fill:#ecfdf5,stroke:#059669,stroke-width:1.5px,color:#064e3b;
```

科学结论（`research`）独立于总审状态（`final_review`）与交付进度（`delivery`）。当预算到达预留线而原题仍未闭合时，项目可在记录明确 `stop_reason`（说明已排除情形与第一处剩余缺口）的前提下完成 `research: OPEN` + `delivery: VERIFIED` 的规范交付。

### 独立复核后的加强尝试

先让反方审查者尝试击穿原证明，固定逐项结论，再考虑哪一步损失了信息。只有启用 `packets` 的签名 `campaign` 才能使用 `audit strengthen`。总审须已通过，指定反方槽位的每一项都须为 `ACCEPTED`。审查输入冻结用于固定版本，停止探索的指令则禁止开展新推导。

```mermaid
%%{init: {'theme': 'base', 'flowchart': {'curve': 'basis', 'padding': 12, 'nodeSpacing': 18, 'rankSpacing': 26, 'wrappingWidth': 220}, 'themeVariables': {'primaryColor': '#f8fafc', 'primaryTextColor': '#0f172a', 'primaryBorderColor': '#64748b', 'lineColor': '#475569', 'secondaryColor': '#f1f5f9', 'tertiaryColor': '#ffffff', 'edgeLabelBackground': '#ffffff'}}}%%
flowchart TD
    A(["冻结审查输入"]):::auth --> B["独立挑错并固定回执"]:::kern
    B --> C{{"整轮通过且反方签收？"}}:::gate
    C -->|"否"| D["裁决异议或修订"]:::hold
    C -->|"是"| E{{"仍有授权与净预算？"}}:::gate
    E -->|"否"| F(["保留原复核结论"]):::ok
    E -->|"是"| G["预览一项加强任务"]:::kern
    G -->|"核实实时授权"| H["另存加强推导"]:::agent
    H -->|"未加强"| F
    H -->|"有候选结果"| I["另开一轮 · 换人复核"]:::agent
    classDef auth fill:#eef2ff,stroke:#4f46e5,stroke-width:1.5px,color:#1e1b4b;
    classDef kern fill:#f1f5f9,stroke:#334155,stroke-width:1.5px,color:#0f172a;
    classDef agent fill:#f0f9ff,stroke:#0284c7,stroke-width:1.5px,color:#0c4a6e;
    classDef gate fill:#fffbeb,stroke:#d97706,stroke-width:1.5px,color:#78350f;
    classDef ok fill:#ecfdf5,stroke:#059669,stroke-width:1.5px,color:#064e3b;
    classDef hold fill:#fff1f2,stroke:#e11d48,stroke-width:1.5px,color:#881337;
```

[预览命令](guide/长任务与复核.md)核对回执摘要、原审文件、后续复核人和可用预算，只返回 `PROPOSAL_ONLY`。研究者还须核实当前授权与实际花费。每次只选一个目标，如删去假设、改进关键界、缩短证明或扩大适用范围。原审查者此时是新推导的作者。新结果另存，由另一位审查者在新一轮中复核。即使加强失败，原来的回执仍然有效，前提是原始依据没有变化。

---

## 主线筛选、先例归约与三轨出版交付

针对成稿冗余、防御性套话与新意误判问题，写作与交付层由四项机制衔接：

- **主线删减测试（[`mainline.md`](skills/open-inquiry/references/mainline.md)）**：当研究过程中出现比原始切入点更具解释力的应用结论时，试写候选开头并对比各自所需假设；对正文各节执行删减检验（评估移除某段后同行会在何处产生误读），将可独立成篇的支线另行留档，并同步清理标题、图注与开放问题列表中的过时断言。
- **先例归约检验（[`novelty.md`](skills/open-inquiry/references/novelty.md)）**：在提出创新声明前，选取最强邻近原始文献，对齐记号、归一化与极限顺序并直接尝试推导己方结论；若可归约则收缩主张并致谢，否则以首个无法归约的实质步骤界定增量。
- **模块化反防御写作（[`writing.md`](skills/open-inquiry/references/writing.md)）**：明确标题、摘要、引言、设定、结果、图表、讨论、结论与补充材料各自的认知交接，并禁止七类常见问题（先夸大再免责撤回、无端设立稻草人反驳、冗长泛泛局限清单、内部日志标签泄露、空洞过渡句、机械反义修辞、碎句墙或超长从句），要求将适用范围直接写进主语，局限收束在 2–3 条改变推断的科学边界。
- **三轨交付与离线排版质检**：
  - **Option A（单栏讨论稿 PDF，[`render_pdf.py`](skills/open-inquiry/scripts/render_pdf.py)）**：离线驱动本地浏览器与 KaTeX 按 US Letter（`496.8 pt` 版心）排版，渲染前在 DOM 中检测公式、右侧编号、宽表与 SVG 的包围盒，出现水平溢出或公式与编号重叠即中断报错；随后叠印页脚、写入大纲书签、校验 `Calibri` / `DengXian` / `KaTeX` 字体程序内嵌，并支持 `guide/build.py --check` 的 108 dpi 逐页像素哈希回归比对。
  - **Option B（期刊 Letter / arXiv LaTeX，[`profiles/Letter.md`](skills/open-inquiry/profiles/Letter.md)）**：覆盖首页叙事门槛、真实栏宽矢量图检查、引用角色核对以及带 **Claim-to-Proof Index** 的独立可读补充材料。
  - **Option C（文献定位与创新性专报 PDF，[`profiles/Positioning.md`](skills/open-inquiry/profiles/Positioning.md)）**：在技术审计与先例归约之后生成 P1–P7 深度档案，包含问题谱系溯源、**P3 前人路线矢量导图与停止线矩阵**、障碍机制分析、**P5 四档先例对比矢量图与审计台账**及审稿问答，可独立输出或随主论文配套交付。
