# AGENTS.md

本文档约束其他 AI / Agent 加载和使用本仓库时的行为。调用或修改时优先遵循本文件，其次遵循用户当前消息。

## 这是什么

本仓库的可执行核心是 [`skills/电影导演/`](skills/电影导演/)。它不是 HTTP 服务，也不是现成的 ComfyUI 工作流仓库。其他 AI 应把它当作可加载的导演技能包：读入 [`SKILL.md`](skills/电影导演/SKILL.md) 后，按其中流程产出分镜、英文提示词和制作方案。

机器可读的输出约定见 [`schemas/shot-sequence.schema.json`](schemas/shot-sequence.schema.json)。与 ComfyUI、RunningHub、[haukuen-CANVAS](https://github.com/hau-kuen/haukuen-CANVAS) 的对接说明见 [`integrations/`](integrations/)。

## 加载顺序

1. 先读本文件和根目录 [`README.md`](README.md)。
2. 再读 `skills/电影导演/SKILL.md`，按其中步骤按需打开附属文件，不要一次吞下整个目录后忽略流程。
3. 产出分镜或提示词时，同时给出符合 `schemas/shot-sequence.schema.json` 的 JSON，方便下游节点或工作流消费。字段说明见 [`skills/电影导演/agent-contract.md`](skills/电影导演/agent-contract.md)。
4. 不要修改与当前任务无关的文件。不要把生成的视频、参考静帧或其他媒体提交进仓库。

## 创作红线

必须遵守技能包中的核心原则，尤其是：

- 人必须待在完整环境里，不要偷窥式构图。
- 只用真实环境光，不要影棚灯感。
- 一镜只做一件事，情绪优先于情节动作。
- 近景关键帧必须按该景别和焦距生成，禁止从更宽的静帧裁切。
- 提示词写镜头，不堆 `cinematic`、`8K`、`电影感` 这类空词。
- 默认同期声，不加配乐，不加设计过的性感声。

更完整的判断标准见 [`persona/`](persona/)，导演方法见 [`directing/`](directing/)。

## 对接边界

- 本技能包产出提示词和结构化分镜，不代替用户本地的模型、ComfyUI 节点或 CANVAS 账号。
- 不要编造未经验证的 ComfyUI 节点名、模型文件名、工作流 ID 或 API Key。
- 不要把本技能包合并进 haukuen-CANVAS 仓库，除非用户明确要求。调用方式见 [`integrations/canvas.md`](integrations/canvas.md)。
- 若环境缺少剪辑、调色或混音能力，说明限制并给出外部处理方案，不要声称已经生成无法实际执行的成片。
