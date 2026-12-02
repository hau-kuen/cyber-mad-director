# 给其他 AI 加载

本仓库以技能包方式供其他 Agent 调用。总控入口为 [`skills/master-director/SKILL.md`](../skills/master-director/SKILL.md)，也可以单独加载专业部门 Skill（如 [`skills/photography-director/SKILL.md`](../skills/photography-director/SKILL.md) 或 [`skills/film-director/SKILL.md`](../skills/film-director/SKILL.md)）。调用时同时遵守根目录 [`AGENTS.md`](../AGENTS.md)。

## 通用步骤

1. 克隆或添加本仓库为子模块、子目录均可，保持 `core/`、`skills/` 与 `schemas/` 的相对结构。
2. 按需注册 `skills/master-director/` 及所需部门 Skill（旧集成可继续通过 `skills/电影导演/` 兼容）。
3. Agent 先读 `AGENTS.md` 与 `core/universal-rules.md`，再按 `core/task-routing-matrix.md` 仅打开当前任务所需的部门文档，不要把全仓无序拼进系统提示。
4. 交付时同时给出中文专业说明、英文生成提示词，以及符合 [`schemas/`](../schemas/)（v1.0.0）的结构化 JSON（旧流程兼容 [`schemas/shot-sequence.schema.json`](../schemas/shot-sequence.schema.json)）。
5. 生成媒体留在本地或画布里，不要写回本仓库。

## Hermes

把本仓库中的 `core/`、`schemas/` 与所需部门目录（推荐总控 `skills/master-director/` + 按需部门 `skills/creative-director/`、`skills/art-director/`、`skills/photography-director/`、`skills/film-director/`、`skills/production-qa/`）接入 Hermes 的 skills 目录或工作区。若历史配置仍引用 `skills/电影导演/`，可继续通过该兼容指针跳转至 `skills/film-director/`。

## Claude / Cursor / Codex

将 `skills/master-director/`（以及所需专业部门）放到项目的 skills 目录，或在对话里指向本仓库根目录并要求先读 [`AGENTS.md`](../AGENTS.md) 与 [`core/universal-rules.md`](../core/universal-rules.md)。系统会自动按 L1/L2/L3 档位按需加载对应部门，不一次吞下全仓。

## GPT 或其他助手

若平台只支持知识库或单文件上传，优先使用 [`integrations/canvas/SKILL.md`](canvas/SKILL.md) 作为单文件精简入口（严格 <20,000 字，已覆盖商业摄影、美术指导、电影分镜与质检红线）；若支持多文件，按任务类型补传对应部门的 `SKILL.md` 与 `references/`（不要只上传案例、不上传原则）。

## 调用约定

- 用户当前要求优先于技能包；技能包约束的是方法，不是题材。
- 需要图片或视频时，使用调用方自己的出图、图生视频工具。本技能包不内置模型，也不签发 API Key。
- 若调用方是 haukuen-CANVAS，改走 [`canvas.md`](canvas.md)，不要把完整多文件包强行当作用户 Skill 导入。
