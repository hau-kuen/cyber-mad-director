# Cyber Mad Director · AI Creative Director System

一套模块化、专业化、轻量 API-first 的 **AI 创意导演与商业视觉 Skill 系统**。

核心目标：让 AI Agent（Codex、Claude Code、Hermes、Cursor、haukuen-CANVAS 等）不再只是输出零散的图片/视频 Prompt，而是具备成熟商业广告制作团队的**创意策略、艺术指导、商业摄影、电影导演与制作质检**协作能力。

> **应用领域**：商业广告 Campaign · 时尚/运动鞋服摄影 · 产品商业静物 · Lookbook / 订货会 KV / 终端 POP · 品牌宣传片 / 电影短片 / AI 短剧 · AIGC 图像与视频生产。

---

## 系统架构（Master Director + 五大专业部门）

```text
用户自然语言需求
   └─► Master Director（按 L1 轻量 / L2 标准 / L3 完整自动裁剪流程）
         ├─► 01. Creative Director     ── creative_concept.json      （✅ 已就绪）
         ├─► 02. Art Director          ── visual_bible / art_direction（✅ 已就绪）
         ├─► 03. Photography Director  ── photography_plan.json      （✅ 已就绪）
         ├─► 04. Film Director         ── storyboard / shot_list     （✅ 已就绪，升级自原电影导演）
         └─► 05. Production & QA       ── image/video_prompt + visual_qa（✅ 已就绪）
```

- **按需裁剪，不强制全流程**：单张跑鞋 Prompt 走 L1 轻量，男装 Lookbook / 静物 KV 走 L2 标准，全案 Campaign + TVC 走 L3 完整。
- **商业摄影与叙事电影规则解耦**：全系统通用红线在 [`core/universal-rules.md`](core/universal-rules.md)，电影叙事红线（环境光/同期声）归属 `film-director` 的 `narrative_cinema` 模式，不再阻碍商业棚拍与品牌广告。

---

## 当前演进状态（P2 已完成）

| 阶段 | 内容 | 状态 |
| :--- | :--- | :---: |
| **P0 基础架构** | 通用规则与路由矩阵（`core/`）、`master-director` 总控入口、`film-director` 规范迁移与旧路径兼容、11 个版本化 JSON Schema + 校验脚本 | ✅ 已完成 |
| **P1 商业核心部门** | `creative-director`、`art-director`、`photography-director` 专业知识库、`film-director` 剪辑/叙事补强，及 3 类商业 JSON 样例校验 | ✅ 已完成 |
| **P2 制作与 Visual QA** | `production-qa` 多模型适配层（MJ/FLUX/GPT Image/Kling/Veo/ComfyUI）、七维看图审稿闭环、CANVAS 精简版更新及端到端 Prompt/QA 样例校验 | ✅ 已完成 |
| **P3 案例与评测** | 商业鞋服/静物/Lookbook/TVC 真实案例库、标准化 Benchmark 测试集 | ⏳ 下一阶段 |

---

## 目录结构

| 路径 | 说明 |
| :--- | :--- |
| [`AGENTS.md`](AGENTS.md) | 给其他 AI / Agent 的调用总纲与加载顺序 |
| [`core/`](core/) | 全系统通用红线（`universal-rules.md`）与 L1/L2/L3 路由矩阵（`task-routing-matrix.md`） |
| [`skills/master-director/`](skills/master-director/) | 总控调度入口与 6 类高频场景工作流预设 |
| [`skills/creative-director/`](skills/creative-director/) | 01 创意总监部门（品牌定位、消费者洞察、Campaign 视觉隐喻、商业评估） |
| [`skills/art-director/`](skills/art-director/) | 02 美术指导部门（Visual Bible 色彩锁、版式安全区、鞋服与静物美术规范） |
| [`skills/photography-director/`](skills/photography-director/) | 03 商业摄影部门（画幅焦段透视、自然光与棚拍布光、静物与运动姿态防伪） |
| [`skills/film-director/`](skills/film-director/) | 04 电影导演部门（规范分层 `references/` + `examples/`，完整继承原电影导演资产） |
| [`skills/production-qa/`](skills/production-qa/) | 05 制作与视觉质检部门（多模型 Prompt 编译、一致性锁、七维看图审稿闭环） |
| [`skills/电影导演/`](skills/%E7%94%B5%E5%BD%B1%E5%AF%BC%E6%BC%94/) | 过渡兼容入口（指向 `skills/film-director/`，保证旧集成不断裂） |
| [`schemas/`](schemas/) | 11 个 v1.0.0 版本化 JSON Schema + legacy v0 `shot-sequence.schema.json` |
| [`evaluation/`](evaluation/) | Schema 校验脚本（`validate_schemas.py`）与商业端到端 JSON 样例（`samples/`） |
| [`integrations/`](integrations/) | Codex / Claude Code / Hermes / ComfyUI / RunningHub / `haukuen-CANVAS` 对接说明 |
| [`cases/`](cases/) | 跨部门商业案例与分镜复盘入口 |

---

## 快速验证与使用

```bash
git clone https://github.com/hau-kuen/cyber-mad-director.git
cd cyber-mad-director
python evaluation/validate_schemas.py
```

- **Agent 通用加载**：将 `skills/master-director/`（总控）或单独的专业部门目录（如 `skills/film-director/`）加载到 Codex、Claude Code、Hermes 或 Cursor。详见 [`integrations/agents.md`](integrations/agents.md)。
- **haukuen-CANVAS**：用户 Skill 单文件限制为 20,000 个 Unicode 字符，详见 [`integrations/canvas.md`](integrations/canvas.md) 与 [`integrations/canvas/SKILL.md`](integrations/canvas/SKILL.md)。
- **ComfyUI / RunningHub**：按 [`integrations/comfyui.md`](integrations/comfyui.md) 消费结构化 JSON；本仓库不内置未验证的工作流 ID 或模型文件名。

## 不进仓库的内容

生成的图片、视频、高分辨率参考静帧与其他二进制大媒体不要提交到本仓库。

## 许可

本仓库以 [MIT License](LICENSE) 发布。

---

*Public · v1.0-alpha (P0 Architecture Ready)*
