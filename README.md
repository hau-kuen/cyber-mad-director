# 赛博疯狂导演 · Cyber Mad Director

这是一个用于 AI 影像创作的导演工作台。当前可直接使用的核心，是可加载的「电影导演」技能包：按真实电影的镜头语言，生成分镜、提示词和视频制作方案。

它不是提示词收藏夹，也不绑定某一种科幻或潮流视觉。技能包强调环境光、多景别、呼吸感运镜和角色一致性，并可按需调用王家卫、马力克、希区柯克、大岛渚等风格。提示词默认为英文，可直接用于 ComfyUI 类节点或无限画布的图片/视频节点；分镜说明用中文。

其他 AI 把它当作技能包加载即可，不必等待一个独立的 HTTP 服务。结构化输出约定见 [`schemas/shot-sequence.schema.json`](schemas/shot-sequence.schema.json)，调用规则见 [`AGENTS.md`](AGENTS.md)。

## 怎么用

```bash
git clone https://github.com/hau-kuen/cyber-mad-director.git
```

把 [`skills/电影导演/`](skills/电影导演/) 作为 skill 加载到 Hermes、Claude、GPT、Codex 或同类助手。入口是 [`skills/电影导演/SKILL.md`](skills/电影导演/SKILL.md)。完整加载说明见 [`integrations/agents.md`](integrations/agents.md)。

若下游是 [haukuen-CANVAS](https://github.com/hau-kuen/haukuen-CANVAS)，用户 Skill 目前只支持单文件导入，请使用 [`integrations/canvas/SKILL.md`](integrations/canvas/SKILL.md)。系统 Skill 可以按目录安装完整技能包，但单个附属文件仍不能超过 20000 个 Unicode 字符；完整案例 `examples/bathroom-lover-recognition-v2.md` 超出此限制，不要作为 CANVAS 附属文件导入。详见 [`integrations/canvas.md`](integrations/canvas.md)。

若下游是本地 ComfyUI 或 RunningHub，按 [`integrations/comfyui.md`](integrations/comfyui.md) 把 JSON 分镜里的提示词、参考图和时长填进对应节点。本仓库不提供未经验证的现成工作流 JSON。

制作流程是：先锁定角色参考，再按正确的景别和焦距生成多镜静态关键帧（不要从宽画面裁切），然后逐镜做 5–8 秒图生视频，最后统一加轻微胶片颗粒。

## 技能包里有什么

- `SKILL.md`：接到需求时怎么做
- `agent-contract.md`：给其他 Agent 的结构化输出约定
- `styles.md`：导演风格库
- `shot-sizes.md`：景别系统
- `color-directions.md`：色彩方向库
- `prompt-blocks.md`：模块化提示词块
- `micro-expressions.md`：微表情与情绪流露库
- `performance-direction.md`：表演指导库
- `lens-language.md`：镜头语言与提示词写法
- `workflow.md`：出图与转视频流程
- `sound.md`：同期声与交付编码
- `examples/`：文本分镜与复盘（成片视频不进仓库）

## 目录约定

| 路径 | 放什么 |
|------|--------|
| `skills/电影导演/` | 可加载的电影导演技能包 |
| `schemas/` | 分镜 JSON Schema，供其他 Agent 和节点工作流消费 |
| `integrations/` | Hermes/Claude 等加载说明，以及 ComfyUI、CANVAS 对接 |
| `persona/` | 人设与判断标准 |
| `directing/` | 导演方法 |
| `prompts/` | 预留：按项目整理的提示词 |
| `cases/` | 指向技能包里的文本案例 |
| `assets/` | 预留：参考图索引（图片本身不进仓库） |

## 不进仓库的内容

生成的视频、参考静帧和其他媒体不要提交到本仓库。

## 许可

本仓库以 [MIT License](LICENSE) 发布。可被 [haukuen-CANVAS](https://github.com/hau-kuen/haukuen-CANVAS)（AGPL-3.0）作为外部技能调用；把本技能包复制进 CANVAS 仓库发行时，请同时遵守 CANVAS 自身的许可证。

---

*Public · v0*
