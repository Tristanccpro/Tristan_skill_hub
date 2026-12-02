---
name: mmwave-research-loop
description: "Run the local mmWave literature-to-experiment loop with evidence retrieval and two-agent handshake: query litkg claims, read history/worklogs, generate reviewable candidates, validate task contracts, execute confirmed experiments, write verified results back, and sync progress between Codex and DeepSeek Harness."
---

# mmWave Research Loop (v2)

Use this skill for any work in `${LAB_ROOT}` that involves literature review → experiment planning → execution → writeback. It applies to **both Codex and DeepSeek Harness**; they share the same repository files and must follow the same loop.

## 0. 双端一致原则

- Codex 与 DeepSeek Harness 读取**同一份 skill 内容**（两个 skills 目录保持字节一致）、**同一个仓库**、**同一套状态文件**。
- 流程不按“哪个 Agent”区分，只按文件状态区分阶段。
- 任何一端都不得另建 action queue、draft 文件或私有状态枚举。
- 人工审查门禁在两端都必须保留，且由用户执行。

## 1. 唯一状态机

```text
paper note
  → review_pending idea
  → approved / rejected idea          # 人工门禁 1
  → draft task（补契约，含 evidence_ids）
  → confirm-task                      # 人工门禁 2
  → pending → doing
  → done / failed / gate_failed
  → sync → reflect
  → 下一轮证据检索与对比
```

`approved` 只表示“值得做草案”，**不是执行授权**。只有 `confirm-task` 后任务才可运行。

## 2. 每轮八步

### ① 规划：检索证据
```powershell
cd ${LAB_ROOT}/1_code
python tools/loop/query.py "<一句话目标>" --top 8
```
`query.py` 只读 `05_results/litkg/litkg.sqlite`，返回 claim 级证据（指标、数值、条件、出处、优先级）。把结果存成证据包：

```powershell
python tools/loop/query.py "<目标>" --json --top 8 > 05_results/research_flow/evidence/<YYYYMMDD>_<slug>.json
```

### ② 读历史
必读（存在才读）：
- `2_Obsidian_ccRepo/ccRepo/30.实验/科研工作流回馈.md`
- `05_results/research_flow/outer_loop_latest.md`
- `00_docs/findings.md`
- `2_Obsidian_ccRepo/ccRepo/29.WorkLog/` 最近 2 篇

### ③ 生成候选
先生成候选 idea：
```powershell
python tools/research_flow.py ingest
python tools/research_flow.py review
```
然后把候选整理成 **3 个可比较选项**，每个必须写清：
- 假设与预期收益
- 证据 id（来自 `query.py`，至少 1 条）
- 建议指标与 gate（参考文献分布）
- 成本、风险、是否需要 raw 数据

### ④ 人工门禁 1：选方向
把 3 个候选展示给用户，等待用户执行：
```powershell
python tools/research_flow.py approve-idea IDEA-...
# 或 reject-idea
```
**不得替用户选择。**

### ⑤ 补契约
在 `00_docs/paper_action_queue.yaml` 对应 draft 任务中补齐：
```yaml
command: ...
inputs: ...
outputs: ...
metric: ...
gate: ...
acceptance: ...
evidence_ids: [504, 515, 241]          # 必填
evidence_bundle: 05_results/research_flow/evidence/20261117_xxx.json
```

### ⑥ 人工门禁 2：确认执行
把命令、数据、指标、gate、验收标准展示给用户，等待：
```powershell
python tools/research_flow.py confirm-task DRAFT-...
```
**未确认不得 run。**

### ⑦ 执行
```powershell
python tools/research_flow.py run TASK-ID
# 或 run-all --priority P0
```
执行前确认输入文件存在；执行后保留 run manifest、stdout/stderr 与 gate 结果。

### ⑧ 收口
```powershell
python tools/research_flow.py report
python tools/research_flow.py sync
python tools/research_flow.py reflect
python tools/research_flow.py render-queue
```
并追加工作日志（`29.WorkLog/YYYY-MM/YY.MM.DD.md`），条目必须包含：
- 任务 id、命令、退出码
- 指标与 gate 判定
- 失败原因或下一步
- `Agent: Codex` 或 `Agent: DSH` 标记

## 3. 双 Agent 握手（同步研究进度）

共享文件即协议，不另设同步服务。

| 文件 | 写入方 | 读取方 | 规则 |
|---|---|---|---|
| `00_docs/paper_action_queue.yaml` | `research_flow`；draft 阶段允许人改契约 | 两端 | 唯一任务状态源；改前必须重读 |
| `05_results/research_flow/runs/**` | 执行方 | 两端 | append-only，不覆盖历史 |
| `05_results/research_flow/outer_loop_latest.md` | `reflect` | 两端 | 每轮结束刷新 |
| `00_docs/findings.md` | `reflect` | 两端 | 只追加，不删旧结论 |
| `29.WorkLog/**` | 执行方 | 两端 | 每条带 Agent 标记 |
| `05_results/research_flow/evidence/*.json` | 规划方 | 两端 | 证据包，append-only |

**同步时点：**
1. 任意一端开始工作前：读队列 + 最近 run + `outer_loop_latest.md` + 最近日志。
2. 修改队列前：检查 `00_docs/.research_flow.lock`（内容：agent 名 + 时间戳；TTL 30 分钟）。过期可接管；未过期不得强写。
3. 每轮结束：`sync` + `reflect` + 写日志，然后释放锁。

**冲突规则：** 若队列 mtime/hash 与读取时不一致，重新读取后再改；禁止整文件覆盖。两端不得同时处于 `doing` 同一任务。

## 4. 硬规则

- **无证据不成任务**：draft 必须带 `evidence_ids` 与 `evidence_bundle`。
- **无确认不执行**：`confirm-task` 前不得 `run`。
- **失败必须保留**：`gate_failed` / `failed` 不删除、不改写；`reflect` 必须写归因。
- **引用即核验**：写进论文的数字必须来自 `verification='human'` 的 claim（`tools/litkg/cite.py <id> --confirm`）。
- **参考标签隔离**：reference/PPG/ECG 只用于评价 gate，不得用于选方法或调参。
- **日志必须写**：每轮结束必须追加 WorkLog，即使失败。
- **不改原始数据**：实验源文件与 Obsidian 事实不得为了让 gate 通过而修改。

## 5. 失败处理

- `gate_failed`：读 `outer_loop_latest.md` 与 run manifest，区分“数据问题 / 假设问题 / 实现问题”，由用户判断；不得自动重跑调参。
- `run` 异常：保留 stderr，任务标 `blocked`，不修改契约强行通过。
- 证据不足：回到步骤 ①，换目标或补文献；不得用“感觉”补证据。

## 6. 文件契约

- 任务 schema：见 [references/workflow_contract.md](references/workflow_contract.md)
- 仓库级握手：`1_code/00_docs/research_workflow_handshake.md`
- 证据工具：`1_code/tools/loop/query.py`（只读）
- 核验工具：`1_code/tools/litkg/verify.py`、`cite.py`
