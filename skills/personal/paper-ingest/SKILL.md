---
name: paper-ingest
description: 论文自动入库与首轮精读。当用户说「整理这篇论文」「入库」「吸收论文」「精读新论文」或提到 90_课程与临时收集 目录下有新下载的 PDF 时触发。扫描下载目录 → 提取元数据 → 归类 → 移动 PDF → 创建 Obsidian 笔记 → 首轮精读 → 分配优先级 → 联动实验模块。
---

# 论文自动入库与首轮精读（paper-ingest）

## 触发条件

- 用户提到「整理论文」「入库」「吸收」「精读新论文」「下载了论文」
- 用户给出 `2_Papers/90_课程与临时收集/` 路径，或该目录下有新 PDF
- 用户说「把我下载的论文自动整理」

## 核心路径（硬编码）

```
PDF 下载目录:   ${LAB_ROOT}\2_Papers\90_课程与临时收集\
PDF 分类库:     ${LAB_ROOT}\2_Papers\<分类目录>\
Obsidian 笔记:  ${LAB_ROOT}\2_Obsidian_ccRepo\ccRepo\20.文献\论文笔记\<分类目录>\
文献索引:       ${LAB_ROOT}\2_Obsidian_ccRepo\ccRepo\20.文献\文献索引.md
优先级说明:     ${LAB_ROOT}\2_Obsidian_ccRepo\ccRepo\20.文献\整理版说明.md
实验模块:       ${LAB_ROOT}\1_code\03_experiments\
```

## 分类目录（8 个研究目录 + 1 临时）

| 目录 | 判断标准 |
|------|---------|
| `00_综述与总览` | Survey / Tutorial / Review / Meta分析 |
| `01_生命体征检测` | 呼吸率/心率/体征**检测与估计**（非波形重构、非血压） |
| `02_系统硬件与基础` | FMCW 原理、DOA/虚拟阵列、TI 资料、实验设计 |
| `03_心率算法` | 心跳**波形重构**、HRV、深度学习心搏监测 |
| `04_血压估计` | BP / PTT / PWV / 血压波形 / 校准 |
| `05_学位论文` | 硕博论文 |
| `06_UWB方向` | UWB / IR-UWB / 生物雷达 / 生命探测 |
| `07_医疗应用` | 成像、生化传感、皮肤癌等医学交叉 |
| `90_课程与临时收集` | 暂时无法归类（保持不动，待确认） |

## 执行步骤

### Step 1: 扫描下载目录

```bash
ls -la "${LAB_ROOT}/2_Papers/90_课程与临时收集/"*.pdf
```

对每个新 PDF 执行 Step 2-7。已有笔记的跳过（用文件名去重）。

### Step 2: 提取元数据

```bash
pdftotext "<pdf路径>" - | head -80
```

提取：标题、作者、机构、年份、期刊/会议、DOI、关键词、摘要核心。

### Step 3: 归类 + 移动 PDF

按上面分类表判断目录，然后：

```bash
mv "E:/.../90_课程与临时收集/<文件>.pdf" "E:/.../2_Papers/<分类目录>/"
```

### Step 4: 创建 Obsidian 笔记

在 `20.文献/论文笔记/<分类目录>/` 下创建 `md` 文件。文件名规则：
- 英文论文：`<类型>-<英文短标题>-<第一作者>.md`（类型：综述/方法/心率/血压/学位/UWB/硬件/应用）
- 中文论文：`<类型>-<中文标题>-<第一作者>.md`

**Frontmatter 模板**（必填，含优先级字段）：

```yaml
---
title: "<论文标题>"
date: <今日日期 YYYY-MM-DD>
status: reading
type: literature
priority: <high|medium|low>   # 由 priority_level 决定
authors:
  - <作者1>
  - <作者2>
year: <年份>
journal: "<期刊/会议>"
doi: "<DOI 或留空>"
tags:
  - 文献/<分类主题>
  - 方法/体制-<FMCW|UWB|...>
  - 方法/算法-<深度学习|信号处理|...>
  - 任务/<心率|呼吸|血压|...>
source: "${LAB_ROOT}//2_Papers//<分类目录>//<文件名>.pdf"
aliases:
  - <短别名>
paper_quality: <S|A|B|C|D>       # 学术质量
work_relevance: <W0..W5>          # 工作相关性
priority_level: <P0|P1|P2|P3>     # 阅读优先级
evidence_risk: <R0|R1|R2|R3>      # 证据风险
reading_order: <1|2|3|4>          # P0→1, P1→2, P2→3, P3→4
---
```

### Step 5: 首轮精读（写入正文）

笔记正文包含以下小节，**必须填充**，不要留「待补充」：

```markdown
# 📄 <标题>

## 基本信息
| 项目 | 内容 |（标题/作者/机构/年份/期刊/DOI/PDF路径）

## 🎯 研究问题
<要解决的核心问题 + 难点>

## 💡 核心贡献
<1-4 条，编号>

## 🔧 方法
<技术链路，可用代码块画流程>

## 📊 实验与结果
<数据集、指标、关键数字>

## ⚠️ 局限性
<论文自身不足 + 与你场景的差异>

## 💭 启发与思考
<与你的实验的映射表：可迁移性 🔴🟡🟢>
```

### Step 6: 分配优先级（质量45% + 相关性40% + 复现效率15%）

按 [[整理版说明]] 的标签标准：

| 质量 | 判断 |
|:---:|------|
| S | 领域标杆（Proceedings of IEEE 级别综述） |
| A | 高质量（IEEE TIM/TII/TMC/JBHI/ACM IMWUT/Sci.Rep 等） |
| B | 正规且有用（中文核心、普通 SCI） |
| C | 普通或证据有限（会议、普通中文期刊） |
| D | 非正式/偏题（报告、幻灯片、TI 应用笔记） |

| 相关性 | 判断 |
|:---:|------|
| W5 | 直接解决当前瓶颈（波形重构、HR 选择、血压、PTT） |
| W4 | 直接支撑已有模块（信号处理、阵列、杂波） |
| W3 | 研究背景相关 |
| W2 | 间接相关 |
| W1 | 弱相关 |
| W0 | 无实质关系 |

**优先级推导规则**：
- `A + W5` → **P0**（立即精读）
- `B + W4/W5` 或 `A + W3/W4` → **P1**（近期精读）
- `B/C + W2/W3` → **P2**（按需）
- `D` 或 `W0/W1` → **P3**（归档）

### Step 7: 联动实验模块（关键！）

判断论文是否与以下 5 个实验模块相关，若相关则在「启发与思考」中明确写：

| 实验模块 | 路径 | 关联判断 |
|------|------|---------|
| `pulse_wave` | 手腕脉搏波 1Tx4Rx 200Hz | 波形重构、HR 候选选择、PPG 对齐 |
| `vitals_baseline` | 胸腔 beamforming 3Tx4Rx | HR/RR 稳定估计、杂波抑制、阵列 |
| `bp_ptt` | 血压/PTT/PWV 前置 | 脉搏传播、多部位 ROI |
| `resp_waveform` | 呼吸波形重构 | 呼吸周期特征、参考对齐 |
| `synchronized_capture` | DCA1000 同步采集 | 数据协议、质量门控 |

写入格式：

```markdown
### 🎯 实验联动
- **可落地模块**: `pulse_wave`
- **对应瓶颈**: <如：候选选择 HR MAE 4.38 bpm>
- **可复用技术**: <如：TDCD-SAE 距离 bin 锁定>
- **复现优先级**: P0/P1/P2
```

### Step 8: 更新索引

1. 更新 `文献索引.md` 的总览统计（论文数 +1）
2. 在对应分类的表格末尾加一行
3. 若为 P0，在「阅读优先级建议」的对应梯队补一条
4. 更新 `整理版说明.md` 的对应分类表格

### Step 9: 生成待确认 idea（与 Codex 执行端握手）

> ⚠️ **不直接创建可执行任务。** `research_flow.py` 是文献端与 Codex 执行端共享的握手层。完整状态机为：`论文笔记 → review_pending idea → approve/reject → draft task → 补全实验契约 → confirm-task → pending → run → done/failed/blocked → sync/reflect`。

1. 精读论文、写好笔记后，调用 Codex 侧的文献摄取命令，扫描笔记库并生成待确认 idea：

```bash
python ${LAB_ROOT}\1_code\tools\research_flow.py ingest
```

2. `ingest` 会把「待确认 idea」写入两处：
   - 机器可读：`1_code/05_results/research_flow/idea_review_pending.yaml`
   - 人工确认接口（Obsidian）：`40.想法/科研idea待确认.md`

3. 用户手动复核 `科研idea待确认.md` 里的每个 idea，逐条决定：
   - **值得转成实验草案**：`python tools/research_flow.py approve-idea IDEA-XXXXXXXXXX`
   - **拒绝**：`python tools/research_flow.py reject-idea IDEA-XXXXXXXXXX`

4. `approve-idea` 只在 `paper_action_queue.yaml` 中创建 `draft`，**不等于授权执行**。Codex 必须先向用户展示并补全以下实验契约字段：
   - `command`、`inputs`、`outputs`
   - `metric`、`gate`、`acceptance`
   - 数据划分、基线、参考标签使用边界和预期风险

5. 用户确认契约后运行 `python tools/research_flow.py confirm-task DRAFT-...`。只有通过校验并转为 `pending` 的任务，Codex 才能执行。

6. 本 skill 的边界：
   - 不自行往 `paper_action_queue.yaml` 追加可执行任务（`draft` 只由 `approve-idea` 创建）
   - 不把 `approve` 表述成“已确认执行”
   - 不生成代码骨架（骨架应在 idea 被 approve 后，由执行侧按需生成）
   - 入库+精读+写日志照常做，但「可落地技术」只作为 idea 提给 review，等待用户确认

7. 下一轮对比分析前，先读取 Codex 的回写证据：
   - `2_Obsidian_ccRepo/ccRepo/30.实验/科研工作流回馈.md`
   - 对应论文笔记中的复现回馈块
   - `1_code/05_results/research_flow/outer_loop_latest.md`
   - `1_code/00_docs/findings.md`

双方共同遵循 `${LAB_ROOT}/1_code/00_docs/research_workflow_handshake.md`，不得各自另建平行队列或私有状态机。

### Step 10: 更新工作日志（硬规则）

> ⚠️ **硬规则**：所有科研任务（文献阅读、实验进展梳理等）都必须更新到工作日志。每篇论文入库后，必须追加当天的工作日志条目。

工作日志由 `lab-worklog` skill 统一管理，唯一目录为：`${LAB_ROOT}\2_Obsidian_ccRepo\ccRepo\29.WorkLog\`

默认命名规范：`YYYY-MM/YY.MM.DD.md`（如 `2026-08/26.08.28.md`）。若当天已经明确拆分为 `YY.MM.DD work.md` 与 `YY.MM.DD note.md`，则追加到 `work` 文件。不要新建其他日志目录或自定义命名。

规则：
1. 按 `lab-worklog` 的现行规则选择当天日志；已存在时追加 `## 工作条目：HH:MM`，不覆盖已有内容
2. 当天日志不存在时，按 `lab-worklog` 的 frontmatter 与默认命名新建
3. 每篇入库论文记录：标题、作者、期刊、归类、质量/相关/优先级、笔记链接、核心洞见、实验联动
4. 若本次入库涉及系统建设（如新建 skill、新建桥接文件），也一并记录

## 输出格式

完成后向用户报告：

```
✅ 已入库 1 篇
📄 <标题>
📂 分类: <目录> | 质量: <Q> | 相关: <W> | 优先级: <P>
🎯 实验联动: <模块> — <一句话>
🔗 笔记: [[<笔记路径>]]
```

## 注意事项

1. **不移动用户未要求移动的文件**——只处理 `90_课程与临时收集` 下的 PDF
2. **去重**——若已有同名笔记，询问用户是跳过还是更新
3. **不编造元数据**——PDF 里提取不到的字段留空，不瞎填
4. **首轮精读诚实标注**——若论文方法复杂无法完全理解，在「局限性」里如实写「待第二轮深读」
5. **优先级是可迭代的**——第一轮是初筛，精读后可在 frontmatter 更新 `paper_quality` 和 `evidence_risk`
