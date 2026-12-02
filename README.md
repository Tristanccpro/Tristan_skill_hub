# Tristan Skill Hub

这是 Tristan 的私有技能库。它把 Codex 中使用的写作规则、研究工作流和其他技能整理为可按需读取的 GitHub 文件。

## 网页版写作

1. 在 ChatGPT 的「设置 → 插件 → GitHub」里授权 `Tristanccpro/Tristan_skill_hub`。
2. 建一个专用的 ChatGPT 写作项目，将 [项目指令](WEB_PROJECT_INSTRUCTIONS.md) 一次性粘贴到项目设置。以后在这个项目中直接描述写作任务。项目指令本身含核心写作规则，支持 GitHub 的会话可以继续读取技能原文。
3. 有原生 Skills 入口的工作区也可使用 [网页写作 SKILL.md](web/academic-writing/SKILL.md)。它是独立的写作技能，可按工作区支持的上传或编辑器流程安装。

验证权限时，请网页端 ChatGPT 通过 GitHub 读取仓库根目录的 `READ_TOKEN.txt`，只返回该文件的内容和文件链接。该文件只用于确认当前会话读到了仓库。

GitHub 连接按需取文件。可用范围由账户、工作区、授权的仓库及 ChatGPT 使用入口决定。原生 Skills 的安装和 GitHub 文件读取走各自的产品入口。参见 [GitHub 连接](https://help.openai.com/en/articles/11145903-connecting-github-to-chatgpt)、[ChatGPT 项目](https://help.openai.com/en/articles/10169521-projects-in-chatgpt)和 [ChatGPT Skills](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)。

## 写作任务入口

| 任务 | 先读 |
|---|---|
| 硕士开题、创新点、研究路线 | [文档共创](skills/personal/doc-coauthoring/SKILL.md) · [科学写作](skills/personal/scientific-writing/SKILL.md) · [学术表述](skills/personal/positive-academic-framing/SKILL.md) |
| 学位论文、期刊论文正文 | [科学写作](skills/personal/scientific-writing/SKILL.md) · [LaTeX 逐节起草](skills/personal/paper-write/SKILL.md) |
| ML/AI 会议稿 | [会议写作](skills/personal/conference-paper-writing/SKILL.md) · [ML 论文写作](skills/personal/ml-paper-writing/SKILL.md) |
| 系统会议稿 | [系统论文写作](skills/personal/systems-paper-writing/SKILL.md) |
| 中文学术段落润色 | [学术表述](skills/personal/positive-academic-framing/SKILL.md) · [中文学术润色](skills/personal/humanizer-zh-academic/SKILL.md) |
| 项目方案、汇报、正式邮件 | [文档共创](skills/personal/doc-coauthoring/SKILL.md) · [中文正式文书](skills/personal/positive-professional-zh/SKILL.md) |
| 引文、数值与论文主张核验 | [引用核验](skills/personal/citation-verifier/SKILL.md) · [实验主张审计](skills/personal/paper-claim-audit/SKILL.md) |
| 正式审稿、模拟投稿评审 | [正式评审](skills/personal/paper-reviewer/SKILL.md) · [模拟评审](skills/personal/ppw-reviewer-simulation/SKILL.md) |

## 完整目录

[技能目录](CATALOG.md)包含原文、插件入口、许可及版本范围。[机器可读清单](catalog.json)列出快照中的每项技能。在 GitHub 上引用具体技能时优先使用清单中的路径。
