# 高频场景工作流预设（Workflow Presets）

> 供 `Master Director` 快速匹配常见需求，避免每次重新设计编排链路。

---

## Preset 1：跑鞋 / 运动鞋服商业广告 Campaign（L3 完整）
- **触发示例**：“为一双碳板竞速跑鞋策划上市 Campaign（含主视觉 KV、社媒 3 联图和 15 秒预热短片）”
- **执行链路**：
  1. `creative-director` → 输出 `creative_brief.json` + `creative_concept.json`（2–3 个差异化概念对比，建议先确认方向）
  2. `art-director` → 锁定 `visual_bible.json` + `art_direction.json`（含鞋体 hero 角度、KV 版式安全区、运动造型与材质）
  3. 并行展开：
     - `photography-director` → `photography_plan.json`（动态跑姿实景 + 棚拍鞋体细节静物）
     - `film-director`（`commercial_tvc` 模式）→ `storyboard.json` + `shot_list.json`（15 秒 4–5 镜快节奏预告）
  4. `production-qa` → 编译 `image_prompt.json`（MJ / FLUX）+ `video_prompt.json`（Kling / Veo）→ 出图后执行 `visual_qa.json`

## Preset 2：时尚 / 男装品牌春夏 Lookbook（L2 标准）
- **触发示例**：“为一个城市机能男装品牌制作春夏 Lookbook，包含订货会 KV 和终端 POP”
- **执行链路**：
  1. `art-director` → `visual_bible.json` + `art_direction.json`（季节色板、版式留白、服装层次与道具、POP 裁切安全区）
  2. `photography-director` → `photography_plan.json`（统一光位/光比体系、全身/七分/面料特写焦段分工、模特非摆拍姿态）
  3. `production-qa` → 批量输出 `image_prompt.json`（锁定同一套风格锚点与模特/服装一致性）→ 多图连续性 `visual_qa.json`
- **跳过**：`creative-director`（除非用户要求从零重做品牌定位）、`film-director`

## Preset 3：产品广告与商业静物 KV（L2 标准）
- **触发示例**：“为一款新鞋/腕表/香氛瓶设计一组高质感商业静物广告视觉”
- **执行链路**：
  1. `art-director` → `visual_bible.json` + `art_direction.json`（置景材质、支撑结构、色彩对比与产品突出策略）
  2. `photography-director` → `photography_plan.json`（`shoot_category: product_still_life`，写清微距/中长焦透视、控光附件、高光反射带与材质纹理）
  3. `production-qa` → `image_prompt.json`（强调产品参考图绑定与细节防变形约束）→ 重点核查 `product_accuracy` 维度的 `visual_qa.json`
- **跳过**：`film-director`、人物表演库

## Preset 4：单张/单组快速商业出图 Prompt（L1 轻量）
- **触发示例**：“帮我写一张城市黎明跑鞋落地溅水瞬间的商业摄影 Prompt，用 Midjourney”
- **执行链路**：
  1. `photography-director` → 快速确立机位、焦段（如贴地 24mm 或压缩 85mm）、快门凝固意图、光源方向与反差
  2. `production-qa` → 直接编译目标模型（MJ / FLUX / GPT Image）的 `image_prompt.json` 与英文 Prompt
- **跳过**：`creative-director`、完整 `visual_bible.json`、`film-director`

## Preset 5：30 秒品牌宣传片（L2/L3 标准或完整）
- **触发示例**：“做一支 30 秒品牌宣传片分镜和视频生成方案”
- **执行链路**：
  1. 若无明确创意概念：先走 `creative-director` 定核心主张；已有则直接进 `art-director` 锁 `visual_bible.json`
  2. `film-director`（`commercial_tvc` 模式）→ `storyboard.json` + `shot_list.json`（每镜 3–6 秒，附剪辑节奏点与声音/配乐方向）
  3. `production-qa` → 逐镜输出 `image_prompt.json`（关键帧）+ `video_prompt.json`（I2V 节拍与运镜）→ 逐镜挑条与 `visual_qa.json`

## Preset 6：电影感剧情短片 / AI 短剧（L2 标准，兼容原 v0 流程）
- **触发示例**：“写一场 45 秒人物内心戏分镜，自然环境光，王家卫/布雷亚风格”
- **执行链路**：
  1. `film-director`（`narrative_cinema` 模式）→ 完整复用原有风格库、景别系统、表演指导库与 FACS 微表情库，产出 `storyboard.json` + `shot_list.json`（可同时输出兼容 v0 的 `shot-sequence` 结构）
  2. `production-qa` → 逐机位关键帧 + 5–8 秒 I2V + 同期声交付检查
- **跳过**：`creative-director`、棚拍商业布光模块
