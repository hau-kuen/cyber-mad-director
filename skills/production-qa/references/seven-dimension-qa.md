# 七维视觉质检与定向返工（Seven-Dimension Visual QA）

> 对应 `schemas/visual-qa.schema.json`，确保看图审稿有客观标尺、问题可定位、返工可执行。

---

## 1. `review_mode` 诚实声明原则

- **`visual_image_review`**：确实读取并目视检查了生成的静态图像文件。
- **`video_keyframe_review`**：确实读取并检查了生成视频的抽帧序列（首帧/中段/尾帧）。
- **`prompt_precheck_only`**：当前环境无法直接看图，仅对 Prompt 包和 JSON 参数做静态逻辑与规则审计。**严禁在未看图的情况下填写 `visual_image_review` 或给出最终 `verdict: "pass"`**；前置检查通过时统一使用 `verdict: "precheck_passed_pending_visual"`。

---

## 2. 七维评分标尺（0–10 分）

| 维度 | 8–10 分（通过线） | 5–7 分（需局部返工） | 0–4 分（硬失败） |
| :--- | :--- | :--- | :--- |
| **`creative_quality`** | 视觉隐喻清晰击中核心卖点，一眼有记忆点 | 画面好看但隐喻弱，像普通商业图 | 跑题、与核心主张无关 |
| **`visual_quality`** | 构图干净、无明显 AI 伪影/畸变/脏点 | 边缘有轻微杂物或局部小瑕疵 | 严重多指、穿模、结构崩坏 |
| **`photography_craft`** | 焦段透视真实、光位统一、接触阴影扎实 | 光比略平或局部高光微溢 | 明显贴图悬浮感、广角人脸畸变、多光源打架 |
| **`brand_consistency`** | 严格符合 `Visual Bible` 60/30/10 色板与调性 | 轻微偏色或出现边缘禁用色倾向 | 整体色调跑偏（如出现禁止的赛博霓虹） |
| **`product_accuracy`** | 产品廓形、核心卖点结构、Logo 清晰准确 | 小细节（如鞋带/缝线）微瑕 | Logo 错乱、产品结构被改写、关键特征丢失 |
| **`production_feasibility`** | 排版安全区纯净可用，比例符合渠道 | 安全区略窄或有轻微纹理干扰 | 主体顶死边缘，完全无法放标题与 Logo |
| **`continuity`** | 多图/多镜间人物、服装、光线、轴线完全连贯 | 微小衣褶或道具位置漂移 | 换脸、换装、跳轴（单张静物设 `applicable: false, score: null`） |

---

## 3. 定向返工路由表（`owner_department`）

发现问题时按根因回退给对应部门，而不是盲目加长 Prompt：
- **产品结构/Logo 畸变或缺少参考约束** → `production-qa`（加强 `reference_bindings` 权重 / 换模型 / 局部重绘）
- **机位透视畸变、光线平庸或动作僵硬** → `photography-director`（调整焦段、光比、负向补光与姿态动词）
- **没有留出安全区、色板跑偏或道具抢戏** → `art-director`（修正 `safe_zones`、`color_system` 与 `anti_keywords`）
- **分镜跳切、多镜动作不顺接** → `film-director`（调整景别跨度、180° 轴线与落幅）
- **核心隐喻无法支撑商业卖点** → `creative-director`（切换备选 `concept_options`）
