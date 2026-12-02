# ComfyUI 与 RunningHub

本技能包输出的是提示词和结构化制作方案，不是一份已经在某一台机器上跑通的 ComfyUI 工作流。把 [`schemas/image-prompt.schema.json`](../schemas/image-prompt.schema.json)、[`schemas/video-prompt.schema.json`](../schemas/video-prompt.schema.json)（或 legacy [`schemas/shot-sequence.schema.json`](../schemas/shot-sequence.schema.json)）里的字段填进你本地已有的节点即可。

不要从本仓库复制或编造带有具体节点 ID、模型文件名或 RunningHub 工作流 ID 的 JSON。那些值只属于你的本机或账号。

## 推荐的两段式流程

与技能包一致：先做静态关键帧，再逐镜图生视频。不要试图用一个工作流同时完成所有景别。

### A. 关键帧（文生图或参考生图）

按你本地已安装的节点，把 JSON 中的字段作如下对应：

| 分镜字段 | 填到哪里 |
|----------|----------|
| `character.reference_images` | 参考图输入（Load Image）。身份锁定优先使用你已有的 IPAdapter、PuLID、InstantID 或同类节点，没有就只用参考图 + 身份描述 |
| `character.identity_lock` 与 `wardrobe` | 与参考图一起进入正向条件，保持各镜一致 |
| `shots[].keyframe_prompt` | 正向文本编码（CLIP Text Encode 或你的提示词节点） |
| `shots[].negative_prompt` | 负向文本编码 |
| `aspect_ratio` 与该镜景别 | 空 Latent / 画布尺寸。按该镜自己的画幅生成，不要先出宽画面再裁切 |
| `shots[].camera.focal_length_mm` | 写进提示词；若你的工作流有镜头参数节点，同时写入，但不要用它替代按景别重新出图 |

采样器、步数、模型和 LoRA 使用你已经验证过的组合。本仓库不指定。

### B. 图生视频

| 分镜字段 | 填到哪里 |
|----------|----------|
| 已通过的关键帧 | 图生视频的起始帧 |
| `shots[].i2v_prompt` | 视频正向提示词。应只包含一个主要运镜，以及按秒排列的表演节拍和落幅 |
| `shots[].duration_seconds` | 时长。技能包默认单镜 5–8 秒，按模型允许的最接近档位填写 |
| `shots[].negative_prompt` | 视频负向提示词（若节点支持） |

本地 ComfyUI 里常见的是 WAN、SVD 或其他已安装的视频节点；能用哪个用哪个，不要为了「对齐文档」去安装未验证的自定义节点。

## RunningHub

[haukuen-CANVAS](https://github.com/hau-kuen/haukuen-CANVAS) 的视频渠道可以走 RunningHub，需要的是你自己的工作流 ID 和 Key。用法与上面相同：

1. 在 RunningHub 里准备（或选用）一个已验证的图生视频工作流。
2. 把关键帧作为起始图，把 `i2v_prompt` 和时长填进该工作流已暴露的输入。
3. 把工作流 ID 只保存在 CANVAS 或本地配置里，不要写进本仓库。

文生图同理：RunningHub 上的 ComfyUI 工作流只要暴露提示词和参考图输入，就可以消费本技能包的 JSON。

## 不要做的事

- 不要把七个或九个不同景别塞进同一个采样器一次出完。
- 不要用 Crop、Inpaint 从宽画面「裁」出特写来冒充换焦距。
- 不要在工作流里自动加配乐或设计过的人声。
- 不要把未验证的 API Key、账号或大型媒体文件提交到本仓库。
