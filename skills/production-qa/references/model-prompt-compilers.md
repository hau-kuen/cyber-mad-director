# 多模型 Prompt 编译规范（Model Prompt Compilers）

> 供 `Production & Visual QA` 将上游结构化方案编译为不同图像/视频模型的专属指令包。

---

## 1. 图像模型编译（`schemas/image-prompt.schema.json`）

### 1.1 Midjourney v7 (`midjourney-v7`)
- **句式结构**：`[Camera & Lens] + [Subject & Physical Action/Contact] + [Environment & Safe Zone] + [Lighting & Modifiers] + [Material & Texture Authenticity]`
- **参数映射（`model_parameters`）**：
  - `ar`：`--ar 16:9` / `--ar 9:16` / `--ar 3:4`
  - `stylize`：商业产品/写实控制建议 `--s 100` 至 `--s 250`（避免过高自由发挥改坏产品结构）
  - `raw`：追求真实摄影质感建议开启 `--style raw`
  - 参考图：`--oref`（角色/物体参考）或 `--sref`（风格参考），在 JSON 中通过 `reference_bindings` 记录。
- **排雷**：用 `--no` 或 `negative_prompt` 排除 `neon purple, floating shoe, airbrushed skin, studio beauty glow` 等违禁词。

### 1.2 FLUX / GPT Image / Gemini Image (`flux-pro`, `gpt-image`, `gemini-image`)
- **句式结构**：完整清晰的自然语言英文段落，优先写物理空间关系、材质对比与排版负空间位置（例如 `"The upper-right 35% of the frame is clean, out-of-focus cool grey wet asphalt negative space reserved for typography."`）。
- **文字与 Logo**：`gpt-image` 与 `gemini-image` 对明确引号内的短英文标牌/Logo 还原较好，但仍需在 `art_direction` 中锁定简洁字样；复杂品牌标建议留出参考图绑定或后期贴合。

### 1.3 ComfyUI / RunningHub / `haukuen-CANVAS`
- **铁律**：绝不编造未验证的节点 ID 或本地模型文件名。
- 输出标准 `image_prompt.json` 字段（`prompt`、`negative_prompt`、`aspect_ratio`、`reference_bindings`、`model_parameters`），由画布或工作流适配器映射到具体节点的正负向提示词框、宽高比与参考图连线。

---

## 2. 视频模型编译（`schemas/video-prompt.schema.json`）

### 2.1 通用 I2V（Kling / Veo / Seedance / WAN I2V）
- **起手式**：先写唯一的 `primary_camera_move`（如 `Slow dolly-in at ground level` 或 `Locked-off static camera`），禁止同一镜写两个互相打架的运镜。
- **逐秒节拍**：用 `0-2s: ... 2-4s: ... 4-6s: ...` 描述物理动作推进与落幅如何停住（settle）。
- **双保险约束**：
  - `keep_unchanged`：锁定鞋型/服装/肤色/背景光源颜色不变。
  - `must_not`：禁止突然加速、禁止肢体穿模、禁止镜头额外拉远变全景、禁止文字闪烁变形。

---

## 3. 空词清洗对照表（编译前必查）

| 禁用空词 | 替换为具体物理描述 |
| :--- | :--- |
| `cinematic`, `电影感` | 具体焦段 + 机位高度 + 光比（如 `50mm at chest height, 4:1 side key light with negative fill`） |
| `8K`, `4K`, `ultra realistic` | 具体材质微结构（如 `visible open-cell foam pores, rubber outsole grain, natural skin pores`） |
| `masterpiece`, `stunning` | 具体构图秩序与情绪动作（如 `lower-left rule-of-thirds placement, heel lifting mid-stride`） |
| `dramatic lighting` | 具体灯位与附件（如 `45-degree overhead strip box with grid, deep contact shadow`） |
