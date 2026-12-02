# 多模型 Prompt 编译规范与真实 SKU 生产 SOP（Model Prompt Compilers）

> 供 `Production & Visual QA` 将上游 `photography_plan.json` / `shot_list.json` 编译为各模型原生语法。**严禁把同一段 200 词长自然语言直接喂给不同架构的模型。**

---

## 1. 主流图像模型能力差异与编译规则（`schemas/image-prompt.schema.json`）

| 模型 | 最佳 Prompt 长度与结构 | 否定句处理机制 | 文字/Logo 能力 | 参考图锁定方式 | 商业选型建议 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Midjourney v7 (`midjourney-v7`)** | **65–85 词高密度短句**；前 35 词权重最高 | **正向严禁自然语言否定词**！所有排除项必须抽成纯名词放 `--no` | 弱（短词偶尔准，复杂 Logo 必歪） | `--oref <url> --ow 150–300`（锁主体）、`--sref`（锁色调风格） | **商业质感、光影与构图首选底图引擎**，适合出商业人景底图与大片氛围 |
| **FLUX Pro / Dev (`flux-pro`, `flux-dev`)** | **120–220 词完整自然语言段落** | 弱于 `--no`，主要靠正向精确描述想要的状态 | 中（短英文清晰） | Kontext / Redux / ControlNet / LoRA（ComfyUI） | **局部重绘、产品替换融合、可控构图**与本地批量生产首选 |
| **GPT Image / Gemini Image (`gpt-image`, `gemini-image`)** | **120–220 词清晰指令式自然语言** | 较好理解空间排除指令（如保留干净负空间） | **强**（短标题、标牌、简洁排版最稳） | 多图直接输入作参考编辑与换品融合 | **带文字海报、精准多图参考编辑、SKU 融图**与快速方案可视化首选 |

### 1.1 Midjourney 商业出图 4 条硬铁律（已实测验证）

1. **词数红线（65–85 词）**：MJ 超过 100 词后半段注意力严重衰减（顶部安全区、5600K 色温会被直接忽略）。
2. **黄金词序（权重从高到低）**：
   - `1–20 词`：品类 + 精确机位角度 + 焦段光圈（例：`Commercial summer outdoor footwear POP photograph, low outer side-profile 3/4 view, 28mm lens at f/8`）
   - `21–45 词`：前景主产品位置 + 物理接触 + 关键结构（例：`Foreground lower-left: light-grey sculpted-midsole hiking shoe planted flat on dark charcoal granite rock with tight contact shadow`）
   - `46–65 词`：人物姿态（强调干净分离轮廓）+ 合身穿搭 + 环境与色温（`5600K`）+ 补光光比（`3:1`）
   - `66–85 词`：排版安全区（`Upper 30% clean pale blue sky negative space`）+ 真实材质肌理 + 参数尾巴
3. **正向零否定词原则（极易踩坑！）**：
   - ❌ 错写法：在正向里写 `no gaping shorts, without warm yellow cast, not looking at camera` → MJ 会忽略 `no/without`，反而画出 `yellow cast` 和 `gaping shorts`！
   - ✅ 对写法：正向只写正面目标（`fitted cycling shorts, cool neutral 5600K daylight, looking forward`），把所有排除项变成**纯名词/形容词**塞进 `--no`（例：`--no extra leg, third leg, sunset, golden hour, orange tint, loose shorts, floating shoe, branches in sky`）。
4. **商业写实参数锁**：
   - 必加 `--style raw` 抑制 MJ 默认艺术滤镜；
   - 商业鞋服/产品把 `--s`（stylize）压在 **`80–150`**（高于 250 时 MJ 会自由发挥改坏鞋型、拉成夕阳暖色调或凭空加肢体）。

### 1.2 Midjourney 三槽参考图分流与 QA 联动调权规则

商业项目使用 MJ 参考图投喂时，**必须按用途严格分流到 3 个独立槽位，严禁混放**：

| 参考槽位 | MJ 参数 / 网页槽 | 正确用途 | 推荐权重 | Visual QA 联动调权规则 |
| :--- | :--- | :--- | :---: | :--- |
| **主体/产品锁** | `--oref <URL>` + `--ow`（Omni Reference） | 投喂真实鞋款/产品白底图或固定模特身份 | `--ow 150–250` | 审图发现产品廓形/拼接偏离真实 SKU → 上调至 `250–300`；若粘带僵硬棚拍感 → 回落至 `120–160` |
| **风格/影调锁** | `--sref <URL/码>` + `--sw`（Style Reference） | 投喂 Visual Bible 色调光感图或已验证风格码 | `--sw 150–250` | 审图发现色温漂移或 Lookbook 跨图不统一 → 挂载统一 `--sref` 并锁 `--s 80–120` |
| **构图/骨架锁** | `<URL>` + `--iw`（Image Prompt） | 投喂**自动刷出的 8.5 分骨架图**或上一轮构图极佳的底图，锁死机位、双腿分离与顶部安全区 | `--iw 1.2–1.6` | 审图发现构图已稳但材质/光影欠佳 → 设为 Image Prompt 并给 `--iw 1.4` 重渲质感；**严禁把产品白底图放此槽**（会把场景拖成白棚） |

> **保密提醒**：涉及客户未公开新品的私有白底图，优先通过 MJ 网页输入框直接粘贴本地图片上传（不经第三方公网图床），仅在文字 Prompt 中保留对应权重参数（`--ow` / `--sw` / `--iw`）。

---

## 2. 真实商业 SKU 两段式生产 SOP（打破“一步文生图”幻想）

> **行业底线**：对于有真实货号、固定鞋面拼接、特定科技中底纹路与精确 Logo 的商业产品，**纯文生图永远不可能直接达到品牌产品部 100% 验收标准**。

生产部门必须默认规划以下两段式管线（可在 `haukuen-CANVAS` / ComfyUI / MJ+编辑模型执行）：

1. **Stage 1：锁构图、光影、动作与安全区的商业底图**
   - 用 MJ v7（或 FLUX）产出构图、透视、色温、人物姿态、安全区 100% 达标的底图（占位同品类、同主色、同廓形产品；若有产品白底图，MJ v7 可加 `--oref` 提前逼近轮廓）。
   - 先过一次 `visual_image_review`，淘汰解剖穿帮、架桥踩空、走光角度或色温跑偏的废片；对微小杂物（垂落包带、石缝小露空）做 1 次局部修补。
2. **Stage 2：真实 SKU 精准替换与光影重融合（Product Lock）**
   - 输入底图 + 真实产品的**多角度棚拍白底图**（外侧 3/4、正侧、前斜角）；
   - 使用图像编辑模型（FLUX Kontext / GPT Image / Gemini Image / ComfyUI Inpaint + IC-Light）精准替换主体产品；
   - **必做最后融合**：重打鞋底/产品与台面之间的**紧凑接触阴影（Contact Shadow）**，并同步环境色微弱反射（如冷岩面微灰反光），杜绝“抠图贴纸感”。
3. **Stage 3：产品部 4 项视觉终检（`visual_qa.json`）**
   - 廓形与比例无广角拉伸；核心结构/拼接/科技标识零缺失；Logo 锐利无乱码；接触阴影扎实不悬浮。

---

## 3. 主流视频模型编译与选型对照（`schemas/video-prompt.schema.json`）

| 模型 | 推荐模式 | 擅长点 | 推荐单镜时长 | 关键避坑约束 |
| :--- | :--- | :--- | :---: | :--- |
| **Kling (`kling`)** | `i2v_start_frame` / 首尾帧 | 写实人物表演、鞋服物理运动、运镜稳健 | 5s | 单镜只写 1 个主运镜；强约束 `must_not` 防突然拉远切景别 |
| **Veo (`veo`)** | `i2v` / `t2v` | 自然光影质感、水花/风/布料物理细节、同期声配合 | 5–8s | 明确写出镜头速度与停止落幅，避免动作无止境延续 |
| **Seedance (`seedance`)** | `i2v_start_frame` | 商业快节奏动势、多动作节拍连贯性 | 4–6s | 运动幅度大时需锁死产品 Logo 与鞋型不变形 |
| **WAN I2V (`wan-i2v`, 本地/ComfyUI)** | `i2v_start_frame` | 本地免费批量试镜、可控 ComfyUI 节点编排 | 4–5s | 避开复杂多人交互与大幅度转身，优先微推/横移+单动作 |

### 通用 I2V 写法铁律
- **起手唯一主运镜动词**（`Slow ground-level tracking forward` / `Locked-off static camera` / `Subtle 5% push-in`），严禁单镜叠加两个冲突运镜；
- **逐秒动作节拍 + 落幅停住**：`0–2s → 2–4s → 4–6s (settles)`；
- **必写双锁**：`keep_unchanged`（锁身份/产品/服装/光向）与 `must_not`（禁穿模、禁自动变焦拉全景、禁文字闪烁）。

---

## 4. ComfyUI / RunningHub / `haukuen-CANVAS` 边界

- 严禁编造未经验证的 ComfyUI 节点 ID、本地模型文件名或 RunningHub 工作流 ID。
- 统一通过 `image_prompt.json` / `video_prompt.json` 暴露 `prompt`、`negative_prompt`、`aspect_ratio`、`reference_bindings`、`model_parameters`，由本地已验证工作流承接映射。

---

## 5. 空词清洗对照表（编译前必查，并由 `validate_schemas.py` 自动拦截）

| 禁用空词 | 替换为具体物理描述 |
| :--- | :--- |
| `cinematic`, `电影感` | 具体焦段 + 机位高度 + 光比（如 `28mm at 25cm height, 3:1 low fill strobe`） |
| `8K`, `4K`, `ultra realistic` | 具体材质微结构（如 `visible woven single-layer mesh pores, rough granite grain, natural skin pores`） |
| `masterpiece`, `stunning` | 具体构图秩序与动作状态（如 `lower-left third full lateral shoe profile, clean upper 30% sky negative space`） |
| `dramatic lighting` | 具体灯位与色温（如 `5600K mid-morning back-right sunlight with front-left fill flash`） |
