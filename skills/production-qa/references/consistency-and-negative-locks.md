# 一致性与失真抑制（Consistency & Negative Locks）

> 供 `Production & Visual QA` 编写 `global_locks`、`negative_prompt` 与 `must_not` 时查阅。

---

## 1. 四维 `global_locks` 写法模板

在跨多张海报或多镜分镜的 `image_prompt.json` 中，提取共用锁定句：
- **`style_lock`**：真实商业摄影光学与色彩基调（如 `"Cool-neutral pre-dawn urban realism, 60% wet dark grey asphalt, 30% matte charcoal, 10% electric orange accent, natural specular roll-off"`）。
- **`product_lock`**：产品不可变几何与材质（如 `"AERO-CARBON 01 running shoe with sculpted thick foam midsole, exposed lateral carbon plate window, engineered mesh upper, crisp lateral logo"`）。
- **`character_lock`**：模特体态、年龄、发型与服装固定描述（避免每镜换人）。
- **`texture_lock`**：微观物理肌理约束（如 `"authentic skin pores and subtle sweat sheen, open-cell midsole foam micro-texture, rough asphalt aggregate"`）。

---

## 2. 常见 AI 失真症状与精准抑制词

| 失真现象 | `negative_prompt` / `must_not` 精准抑制 |
| :--- | :--- |
| **蜡像磨皮 / 塑料皮肤** | `airbrushed skin, plastic sheen, wax figure, overly smooth skin, beauty filter` |
| **产品悬浮 / 无接触阴影** | `floating product, missing contact shadow, cut-and-paste composite look` |
| **赛博霓虹污染（商业禁用时）** | `cyberpunk neon, purple magenta glow, artificial energy particles, lens flare` |
| **文字/Logo 乱码** | `garbled text, distorted logo, extra random letters, watermark` |
| **图生视频崩坏（I2V）** | `sudden zoom out, camera whip pan, morphing shoe sole, extra fingers, flickering text` |
