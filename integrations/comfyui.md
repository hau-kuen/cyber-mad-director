# ComfyUI 与 RunningHub

本技能包输出的是结构化制作方案与英文生成指令包，不是一份绑定在某台机器上的 ComfyUI 工作流 JSON。把 [`schemas/image-prompt.schema.json`](../schemas/image-prompt.schema.json) 和 [`schemas/video-prompt.schema.json`](../schemas/video-prompt.schema.json)（或 legacy v0 [`schemas/shot-sequence.schema.json`](../schemas/shot-sequence.schema.json)）中的字段映射到你本地已验证的节点即可。

不要从本仓库复制或编造带有具体节点 ID、本地模型文件名或 RunningHub 工作流 ID 的 JSON。那些值只属于你的本机或账号。

## 推荐的两段式流程

与全系统一致：**先锁定参考图出静态关键帧/商业成图，验收后再按需逐镜图生视频**。不要试图用一个工作流同时生成多个不同景别。

### A. 静态出图 / 关键帧（消费 `image-prompt.json`）

适用场景：商业产品静物 KV、鞋服 Lookbook、人像大片，以及视频分镜的静态关键帧。

| `image-prompt.json` 字段 | 填到 ComfyUI / RunningHub 哪里 |
|---|---|
| `items[].reference_bindings[]` | 参考图输入（Load Image）。按 `binding_mode` 分流：`product_identity` 接产品参考/ControlNet/Redux；`character_identity` 接 IPAdapter/PuLID/InstantID；`style_ref` 接风格参考节点 |
| `global_locks`（`product_lock` / `character_lock` / `style_lock` / `texture_lock`） | 与单帧 `prompt` 共同维持系列一致性，避免跨图漂移 |
| `items[].prompt` | 正向文本编码（CLIP Text Encode 或自然语言提示词节点） |
| `items[].negative_prompt` | 负向文本编码（若模型如 FLUX 不使用负向词，保留作 Visual QA 核查项） |
| `items[].aspect_ratio` | 空 Latent / 输出画幅尺寸。每帧按自身画幅独立生成，禁止宽图裁切冒充近景 |
| `items[].model_parameters` | 对应采样参数或工作流暴露参数（如 seed、cfg、steps 等；未暴露的参数留给本地默认验证配置） |

> 注：纯静物/产品图无需人物身份锁定节点，重点保护产品结构参考与接触阴影。采样器、步数、底模和 LoRA 一律使用你本地已验证的组合。

### B. 图生视频（消费 `video-prompt.json`）

| `video-prompt.json` 字段 | 填到 ComfyUI / RunningHub 哪里 |
|---|---|
| `clips[].start_frame_ref`（及可选 `end_frame_ref`） | 图生视频起始帧（支持首尾帧节点时同时绑定尾帧） |
| `clips[].prompt`（含 `primary_camera_move` + 逐秒节拍） | 视频正向提示词。一镜一个主要运镜，写清动作与落幅停住 |
| `clips[].duration_seconds` | 时长（按目标视频模型允许的最接近档位填写，通常 4–8 秒） |
| `clips[].negative_prompt` / `clips[].must_not` | 视频负向提示词（若节点支持）及挑条否决清单 |
| `clips[].keep_unchanged` | 挑条与 Visual QA 的连续性核查基准 |

> Legacy v0 兼容：若旧工作流仍消费 `shot-sequence.schema.json`，则继续将 `character.reference_images`、`shots[].keyframe_prompt`、`shots[].i2v_prompt` 分别对应上述参考图、正向文本与视频正向节点。

本地 ComfyUI 常见的视频节点（如 WAN、SVD 等）以你本机已跑通的为准，不要为了对齐文档去安装未验证的自定义节点。

## RunningHub

[haukuen-CANVAS](https://github.com/hau-kuen/haukuen-CANVAS) 或本地脚本通过 RunningHub 跑图/跑视频时，使用你自己的工作流 ID 与 API Key：

1. 在 RunningHub 选用一个已实测跑通的文生图/参考生图或图生视频工作流。
2. 将 `image-prompt.json` 或 `video-prompt.json` 中的提示词、参考图与时长映射到该工作流已暴露的输入字段。
3. 工作流 ID 与 Key 只保存在本地配置或 CANVAS 中，严禁写进本仓库。

## 不要做的事

- 不要把多个不同景别塞进同一个采样器一次出完。
- 不要用 Crop / Inpaint 从宽画面裁出近景来冒充换焦距。
- 叙事电影模式下不要在工作流里自动叠加廉价配乐；商业 TVC 模式按 `storyboard.json` 的 `sound_design` 执行。
- 不要把 API Key、账号或大型媒体文件提交到本仓库。
