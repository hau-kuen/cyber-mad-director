# 给其他 AI 加载

本仓库以技能包方式供其他 Agent 调用。入口永远是 [`skills/电影导演/SKILL.md`](../skills/电影导演/SKILL.md)。调用时同时遵守根目录 [`AGENTS.md`](../AGENTS.md)。

## 通用步骤

1. 克隆或添加本仓库为子模块、子目录均可，保持 `skills/电影导演/` 的相对结构。
2. 把该目录注册为一条 Skill，名称与 `SKILL.md` 的 YAML `name` 一致：`电影导演`。
3. Agent 先读 `SKILL.md`，再按步骤打开它引用的附属 Markdown，不要把整个目录无序拼进系统提示。
4. 交付时同时给出中文分镜说明，以及符合 [`schemas/shot-sequence.schema.json`](../schemas/shot-sequence.schema.json) 的 JSON。
5. 生成媒体留在本地或画布里，不要写回本仓库。

## Hermes

把 `skills/电影导演/` 复制到 Hermes 的 skills 目录（项目级或用户级均可）。确认该目录内有 `SKILL.md`，并让 Agent 在「生成电影分镜 / 提示词 / 视频方案」时加载它。若 Hermes 需要清单文件，指向该目录即可，不必改技能包正文。

## Claude / Cursor / Codex

将 `skills/电影导演/` 放到项目的 skills 目录，或在对话里指明该路径并要求先读 `SKILL.md`。Codex 若从本仓库根目录开工，应先读 [`AGENTS.md`](../AGENTS.md)。

## GPT 或其他助手

若平台只支持知识库或单个文件，优先上传 `SKILL.md`，再按需上传 `agent-contract.md`、`lens-language.md`、`performance-direction.md`、`prompt-blocks.md`。不要只上传案例、不上传原则。平台有单文件大小限制时，改用 [`integrations/canvas/SKILL.md`](canvas/SKILL.md) 作为精简入口。

## 调用约定

- 用户当前要求优先于技能包；技能包约束的是方法，不是题材。
- 需要图片或视频时，使用调用方自己的出图、图生视频工具。本技能包不内置模型，也不签发 API Key。
- 若调用方是 haukuen-CANVAS，改走 [`canvas.md`](canvas.md)，不要把完整多文件包强行当作用户 Skill 导入。
