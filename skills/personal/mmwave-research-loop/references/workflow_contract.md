# mmWave research workflow contract

The repository-level cross-skill handshake is `1_code/00_docs/research_workflow_handshake.md`. This reference defines the lower-level task schema; if wording differs, the repository handshake and the actual validation rules in `tools/research_flow.py` take precedence.

## File ownership

| Layer | Canonical path | Ownership |
|---|---|---|
| Literature notes | `2_Obsidian_ccRepo/ccRepo/20.文献/论文笔记/**/*.md` | Obsidian / researcher |
| Machine queue | `1_code/00_docs/paper_action_queue.yaml` | Workflow runner; human edits task contract after review |
| Queue views | `1_code/00_docs/paper_action_queue.md`, `2_Obsidian_ccRepo/ccRepo/30.实验/paper_action_queue.md` | Generated; do not hand-edit |
| Idea inbox | `1_code/05_results/research_flow/literature_inbox.json`, `idea_review_pending.yaml` | Generated candidates plus human decision state |
| Obsidian idea review | `2_Obsidian_ccRepo/ccRepo/40.想法/科研idea待确认.md` | Generated review surface |
| Run evidence | `1_code/05_results/research_flow/runs/<timestamp>_<task>/` | Runner |
| Obsidian result feedback | `2_Obsidian_ccRepo/ccRepo/30.实验/科研工作流回馈.md` and linked paper note | Runner, append-only blocks |

## State transitions

```text
literature note → review_pending idea → approved/rejected idea → draft task
             → human-complete contract → confirm-task → pending → doing
             → done / failed / blocked → sync → reflect → next literature comparison
```

`approved` is not execution approval. A draft task must not run until `confirm-task` validates the contract fields.

## Minimum runnable task contract

```yaml
id: P1-XXX
priority: P0 | P1 | P2 | P3
status: pending
topic: pulse_wave | respiration_waveform | blood_pressure_ptt | foundation
technique: short method name
paper: paper title
note: 20.文献/论文笔记/<note>.md
hypothesis: testable prediction
command: [python, 03_experiments/<module>/<runner>.py]
inputs: {dataset: ..., required_files: [...]}
outputs: [03_experiments/<module>/outputs/<artifact>.json]
metric: {file: ..., path: ..., baseline: ..., direction: minimize|maximize}
gate: {kind: metric|exit_code|artifact}
acceptance: observable scientific criterion
```

## Safety and evidence rules

- Keep subject/session split, baseline, protocol hash, command, input assumptions, and output paths in the run manifest.
- A process exit-code pass is only an implementation smoke test unless a scientific metric gate also passes.
- Preserve `gate_failed` and `failed` outcomes; they are valid outer-loop evidence.
- Do not use reference labels to select candidates or tune parameters when the protocol forbids leakage.
- Do not overwrite historical Obsidian entries; append a timestamped block with the run manifest path.


## Evidence layer（v2 新增）

规划阶段必须先检索证据并落盘，任务契约引用它：

| 项目 | 规范 |
|---|---|
| 工具 | `1_code/tools/loop/query.py`（只读 litkg.sqlite） |
| 证据包 | `1_code/05_results/research_flow/evidence/<YYYYMMDD>_<slug>.json` |
| 任务字段 | `evidence_ids: [claim_id, ...]`、`evidence_bundle: <path>` |
| 校验 | `lint`/`confirm-task` 前人工确认 evidence_ids 非空；无证据的 draft 不得确认 |

证据包 schema：

```json
{
  "goal": "...",
  "generated_at": "...",
  "own_baseline": {"metric": "WAVE_PCC", "value": 0.3654},
  "evidence": [
    {"claim_id": 504, "metric": "WAVE_PCC", "value": 0.8947, "unit": null,
     "condition": {"N": 19}, "note": "...", "priority": "P1"}
  ]
}
```

## Two-agent handshake（Codex ↔ DeepSeek Harness）

- 两端使用同一份 `SKILL.md`（两个 skills 目录字节一致）。
- 唯一任务状态源：`00_docs/paper_action_queue.yaml`。
- 并发写保护：`00_docs/.research_flow.lock`（agent 名 + ISO 时间戳，TTL 30 分钟）。
- 同步时点：开工前读；改队列前加锁；收口后 `sync`+`reflect`+写日志后释放。
- 冲突：队列 hash 变化则重读；禁止整文件覆盖；同一任务不得双端同时 `doing`。
- 工作日志每条带 `Agent: Codex` / `Agent: DSH`，便于追溯。

## Contract additions

在原有最小契约基础上新增（`research_flow.py` 不拒绝额外字段）：

```yaml
evidence_ids: [504, 515]
evidence_bundle: 05_results/research_flow/evidence/20261117_goal.json
agent: codex | dsh          # 当前执行方，便于握手与审计
```
