# AGENTS.md

本文档约束其他 AI / Agent 加载和使用本仓库时的行为。调用或修改时优先遵循本文件，其次遵循用户当前消息。

## 这是什么

**Cyber Mad Director** 是一套轻量、模块化、API-first 的 **AI Creative Director System**，覆盖商业广告创意、艺术指导、商业摄影（鞋服/时尚/运动/静物）、电影导演以及制作与视觉质量控制。

它不是 HTTP 服务，也不绑定单一图像/视频模型或重型框架。其他 AI 应将其作为按需加载的 Agent Skill 套件使用：

- **总控入口**：[`skills/master-director/SKILL.md`](skills/master-director/SKILL.md)
- **通用底层规则**：[`core/universal-rules.md`](core/universal-rules.md)
- **任务路由矩阵**：[`core/task-routing-matrix.md`](core/task-routing-matrix.md)
- **01 创意总监部门**：[`skills/creative-director/SKILL.md`](skills/creative-director/SKILL.md)
- **02 美术指导部门**：[`skills/art-director/SKILL.md`](skills/art-director/SKILL.md)
- **03 商业摄影部门**：[`skills/photography-director/SKILL.md`](skills/photography-director/SKILL.md)
- **04 电影导演部门**：[`skills/film-director/SKILL.md`](skills/film-director/SKILL.md)（原 `skills/电影导演/` 保留兼容指针）
- **05 制作与质检部门**：[`skills/production-qa/SKILL.md`](skills/production-qa/SKILL.md)（多模型 Prompt 编译与七维 Visual QA）
- **结构化 Schema（v1.0.0）**：[`schemas/`](schemas/)（同时保留 v0 兼容 [`schemas/shot-sequence.schema.json`](schemas/shot-sequence.schema.json)）
- **样例与校验**：[`evaluation/validate_schemas.py`](evaluation/validate_schemas.py) 与 [`evaluation/samples/`](evaluation/samples/)
- **外部平台对接**：[`integrations/`](integrations/)（Codex / Claude Code / Hermes / ComfyUI / RunningHub / `haukuen-CANVAS`）

## 加载顺序（渐进式加载，禁止一次吞全仓）

1. 先读本文件与 [`core/universal-rules.md`](core/universal-rules.md)。
2. 接到用户需求后，先读 [`skills/master-director/SKILL.md`](skills/master-director/SKILL.md) 与 [`core/task-routing-matrix.md`](core/task-routing-matrix.md)，按任务类型与复杂度确定档位（L1 轻量 / L2 标准 / L3 完整）。
3. **仅加载当前任务真正需要的部门 Skill 及其对应 `references/`**；纯平面摄影或单图 Prompt 不得强行调用电影导演或输出视频脚本。
4. 交付结构化输出时，严格匹配 `schemas/*.schema.json` 并标注 `schema_version`；修改 Schema 后运行 `python evaluation/validate_schemas.py` 验证。

## 通用红线与领域切换

- **通用红线**（详见 `core/universal-rules.md`）：写具体商业/视觉/镜头/布光因果，禁用 `cinematic` / `8K` / `masterpiece` / `电影感` 等空词；禁止从宽图裁切冒充近景；不编造未核实案例与获奖记录；不提交大媒体文件进仓库。
- **领域规则严禁跨界打架**：
  - 商业摄影 / 鞋服棚拍 / 产品静物允许可控棚拍布光与纯色置景，以产品准确性与品牌视觉优先。
  - 叙事电影默认遵循 `skills/film-director/` 的环境光、完整空间、微表情与同期声模式；品牌宣传片（`commercial_tvc`）允许显式切换配乐与可控电影光。

## 对接与诚实边界

- 本仓库输出专业方案、英文 Prompt 与结构化 JSON，不代替用户本机模型、ComfyUI 节点或 CANVAS 账号。
- 禁止编造未经验证的 ComfyUI 节点名、本地模型文件名、RunningHub 工作流 ID 或 API Key。
- 若当前运行环境缺乏看图审稿、剪辑、调色或混音能力，必须如实说明并在 `visual_qa.json` 中标明 `review_mode: "prompt_precheck_only"`，不得冒充视觉验收通过。
- 不要把本技能包代码合并进 `haukuen-CANVAS` 仓库，除非用户明确要求。
