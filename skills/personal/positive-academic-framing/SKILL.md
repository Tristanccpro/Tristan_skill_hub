---
name: positive-academic-framing
description: Rewrite papers, abstracts, proposals and reports so every sentence states what the method does, why it is designed that way and which evidence supports it, instead of negative, limiting or self-weakening phrasing. Use when drafting or revising academic writing (Chinese or English) that must read positive, constructive and confident, including removing "not only / fails to / cannot / only serves as / rather than" framing, failure-analysis framing, and apologetic hedges, while keeping true technical boundaries and empirical status accurate.
---

# 正向学术表述框架 / Positive Academic Framing

This skill is the academic-writing counterpart of the user's `positive-professional-zh`. 目标：让论文里的每一句都说明“方法做了什么、为什么这样做、有哪些证据”，而不是反复说明“没做什么、做不到什么、不是替代谁”。全部写作（中文稿、英文稿、审稿回复）一律适用。

## 1. 何时使用

- 起草或修订论文题目、摘要、引言、贡献列表、方法小节、结论、审稿回复、项目书、汇报稿。
- 用户要求“避免否定性、限制性表达”“写得正向、专业、有建设性”“不要写成失败分析”时。
- 与其他 skill（conference-paper-writing / scientific-writing / paper-reviewer）联用时，本 skill 优先约束**语气与命题框架**，其余 skill 约束**结构与证据**。

## 2. 核心原则（正向重构，而非同义替换）

每句话至少承载下面一项信息，否则删掉或改写成能承载信息的形式：

1. **机制**：方法构造了什么结构、执行了什么运算、以什么量作为判据。
2. **动机**：该设计响应用户场景中的哪一个实际条件（低功耗、遮挡、移动、多目标、单站、实时）。
3. **证据**：由哪个实验、哪张表、哪个诊断量支撑，误差/一致性指标是什么。
4. **边界即设计选择**：把“限制”改写成“在什么条件下按什么规则处理/选择”，并给出该规则背后的可测依据。

## 3. 禁止与替代对照表（中英）

| 禁用模式 /禁止模式 | 典型句子 | 正向替代 /正向替代 |
| --- | --- | --- |
| 否定对比开头 | “Unlike prior work, our method does not …” | “Our method builds a task-specific candidate pool that …” |
| 失败分析框架 | “当 SN R 低时算法失败，原因是……” | “在低 SNR 条件下，候选评分由时序一致性与空间簇支持共同决定，从而保持速率估计的可分辨性。” |
| 自我弱化限定 | “该方法只能处理单人场景。” | “该方法面向单人静息场景设计，并给出扩展到多人的候选池接口。” |
| 反复“不能/无法/不足以” | “不能直接称为胸壁位移。” | “本文输出的是处理后的相位差分序列，其量纲由载波波长与采样率共同确定。” |
| 空泛保留 | “可能在一定程度上提升鲁棒性。” | “候选级时序一致性用于提升长时段速率估计的稳定性，并以尾段窗口一致性指标评估。” |
| 道歉式局限段 | “本文工作仍有诸多不足……” | “本文聚焦 A、B 两个环节；C 环节的验证条件与所需数据在 §V 中给出。” |
| 过度贬低基线 | “baseline 方法过于简单，效果很差。” | “本文以固定 bin 的单通道链路作为参照，用以分离候选选择环节的贡献。” |

## 4. 允许且必须保留的否定

- 事实性、可核查的技术陈述：采样率上限、Nyquist 约束、3Tx4Rx 数据格式要求、参考传感器同步方式。
- 安全、隐私、伦理、合规条款（IRB 批准、被试知情同意、数据不出域）。
- 统计显著性与效应量不足的如实报告：写成“该差异在当前样本量下未达到显著水平（p=…），后续以 N=… 的采集验证”，而不是删去。
- 与真实值对照的误差数字：保留，但以“估计精度/一致性”口径呈现，并给出改善方向。

## 5. 三句式模板（推荐用于摘要、贡献列表、结论）

1. **构造**：We build/derive 〔结构或候选集〕 from 〔可测的雷达量〕.
2. **判据**：Each candidate is ranked by 〔评分构成〕, which couples 〔物理/信号证据〕 with 〔时序或空间支持〕.
3. **收益**：This yields 〔可量化结果〕 under 〔明确场景〕.

## 6. 自检清单

- [ ] 题目、摘要、贡献列表中不出现 “not / 不 / 无法 / 仅 / rather than” 式命题框架。
- [ ] 每个否定句都能回答：它是否是可核查事实或合规条款？若否，改写成机制或设计选择。
- [ ] “limitation” 段落已改写为 “适用条件 + 处理规则 + 验证计划”。
- [ ] 每一处“提升/鲁棒/有效”都紧跟量化证据或明确的评估设置。
- [ ] 中英对照：首次出现的术语给出“中文（English）”形式，后续保持单一写法。

## 7. 交付要求

改写后直接给正文；若用户要求审校，附一张 3 列小表：原句要点 / 改写要点 / 依据（机制、数据或章节）。不得新增未经实验支持的指标或结论。
