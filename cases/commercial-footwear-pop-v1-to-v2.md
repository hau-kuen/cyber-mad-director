# 商业实战复盘案例：夏季轻户外徒步鞋终端 POP（v1 翻车 → MJ 编译纠偏 → v2 商用过稿）

> **脱敏说明**：本案例提炼自真实一线商业鞋类终端 POP 制作闭环，所有品牌名称、货号、科技名与原图均已完全脱敏（文中以虚拟代号 `TERRAIN-LITE 06` 替代），完整保留真实的 Brief 纠偏、看图 Visual QA、Midjourney 编译调优与返工决策过程。
> **适用场景**：运动鞋服终端 POP、订货会 KV、户外/跑步鞋上脚图、Midjourney 商业底图生产。

---

## 1. 原始 Brief 与先期冲突诊断（Art Director / Photography Director）

### 需求摘要
- **物料类型**：终端门店竖版 POP（2:3），上脚图，**画面视觉重点展示鞋子**。
- **产品定位**：夏季轻户外徒步鞋（虚拟代号 `TERRAIN-LITE 06`）——浅雾灰单层梭织透气网布鞋面、雕塑感厚实缓震中底、足弓外侧橡胶向上延伸包覆抗扭、全覆盖锯齿耐磨橡胶大底。
- **核心卖点**：轻弹缓震 / 稳固抓地 / 舒适透气。

### 动手前先抓出甲方参考图的 3 处冲突（拒绝盲从 Brief）
1. **参考图 A vs B 互相打架**：图 A 调性清爽有夏季感，但鞋子在画面里不到 8%，长裤盖死鞋领，浅灰鞋踩在浅灰土岩上直接顺色消失；图 B 贴地超广角把鞋放大得很有冲击力且顶部有蓝天安全区，但整体偏黑沉厚重、像秋冬季且有广角拉长鞋头风险。
2. **卖点未可视化**：如果直接拍普通爬山照，根本看不出“厚中底轻弹”、“足弓侧包覆防侧翻”与“单层网布透气”。
3. **真实 SKU 生产边界**：真实商用鞋款有固定拼接与 Logo，必须走 **Stage 1 商业底图锁构图光影 → Stage 2 真实白底鞋图换品融图** 的两段式流程，绝不幻想纯文生图一步出准货号。

---

## 2. v1 实测出图与真实 Visual QA 毒舌复盘（`visual_image_review`）

### v1 犯的错
第一版直接用了一段 ~180 词的长自然语言英文 Prompt 喂给 Midjourney（偏 FLUX/GPT 写法），并在正向里写了 `rather than into the camera`、`without edge distortion` 等自然语言否定句，且同时细写了前脚踩石和后脚蹬离。

### v1 真实看图终审结果：`reject_hard_fail`

| 维度 | v1 实测分 | 肉眼实锤问题 |
| :--- | :---: | :--- |
| 视觉质量 | **2.0 / 10（Blocker）** | 极低仰角跨步下，模特胯下凭空多长出**第三条腿 + 第三只虚焦鞋**，手臂折叠僵硬 |
| 产品准确性 | 5.0 / 10 | 机位太仰导致鞋底翻起占了 45%，遮压鞋面网布；鞋身像搭桥一样架空在两块石尖缝隙之间，像“踩空快崴脚”，直接背离“稳固抓地” |
| 摄影专业性 | 6.0 / 10 | 极低仰角正对女性宽松短裤裤管口往上拍，**触犯商业广告防走光红线**（品牌与商场审核必拒） |
| 品牌一致性 | 6.0 / 10 | 色温漂移成黄昏暖棕/秋日硬核越野调，丢失“夏季轻户外”的清爽通透感 |
| 做对的部分 | 8.5 / 10 | 真实光学与材质质感极强（零 AI 塑料感）、主鞋占幅比例与顶部 ~30% 天空安全区成立 |

---

## 3. 根因拆解与 v2 定向返工策略（Production & Visual QA + Photography Director）

不靠瞎抽卡，针对 4 个根因逐一改写底层结构：

1. **治三条腿**：机位从“斜前下仰拍”改为 **纯外侧 3/4 侧面机位**（`low outer side-profile 3/4 view`），双腿沿画幅对角线彻底拉开不重叠；80% 笔墨集中给前景主鞋，去掉后脚多余细写。
2. **治架桥悬空与翻鞋底**：相机抬高至距地 `25cm`、微仰角压到 **`12°`**（接近与中底平齐），踩在连续斜坡暗灰岩面上，明确要求 **`full lateral shoe profile` + `planted flat and firmly with tight contact shadow`**。
3. **治短裤仰拍红线**：改为纯外侧机位 + 下装明确为 **`fitted matte dark-grey cycling shorts`**（合身五分骑行短裤，彻底替代宽松敞口短裤）。
4. **治黄昏偏色与 MJ 长句衰减**：
   - 按 Midjourney 专属编译器把 Prompt 压缩到 **~75 词高密度短句**，前 35 词锁定机位、焦段与前景主鞋；
   - **彻底清除正向中的所有自然语言否定词**，全部抽成纯名词放进 `--no`；
   - 锁定 `summer 10am daylight, cool neutral 5600K white balance` + `dark charcoal-grey granite rock` + `--style raw --s 120`。

### v2 实测通过的 Midjourney 编译 Prompt（已脱敏）

```text
Commercial summer outdoor footwear POP photograph, low outer side-profile 3/4 view, 28mm lens at f/8, camera 25cm above ground tilting slightly up 12 degrees. Foreground lower-left: a light-grey sculpted thick-midsole trail hiking shoe planted flat and firmly on a sloped dark charcoal-grey granite rock with tight contact shadow, showing full lateral shoe profile, raised arch support and breathable woven mesh. Clean side profile of a fit East Asian female hiker stepping upward to the right, legs widely separated, wearing fitted matte dark-grey cycling shorts, crisp white athletic crew socks, clean white technical tee, small light-grey daypack, looking forward up the ridge. Bright crisp summer 10am daylight, cool neutral 5600K white balance, low front-left fill flash illuminating the light-grey shoe cleanly. Upper 30% clean bright pale blue summer sky negative space. Authentic photographic texture, natural skin and rock grain --ar 2:3 --style raw --s 120 --no extra leg, third leg, three shoes, sunset, golden hour, orange tint, upturned sole, floating shoe, loose shorts, branches in sky, long pants, heavy backpack, plastic skin
```

---

## 4. v2 实测验收结果与微修收尾

- **实测通过率**：8 张出图中 **8/8 零多腿穿帮**，全部呈现夏季 5600K 清爽浅蓝天空 + 深炭灰冷岩托起浅雾灰鞋面的高反差商业大片质感；前景主鞋完整展示外侧雕塑中底、单层网布与锯齿大底；顶部 30%–35% 纯蓝天安全区可直接进 POP 排版。
- **主图精选与最后 5 分钟局部微修（8.8 / 10）**：
  - 选出单主鞋焦点最纯粹、手臂后展最有轻弹动势、视角干净利落的主图；
  - 对 2 处微小细节做局部修补（不推倒重抽）：① 把足弓正下方透出的一小块三角形蓝天补成深灰岩石+压实接触影；② 抹除大腿下方垂落的一小截背包带；
  - 随后进入 Stage 2：结合真实多角度白底棚拍 SKU 图完成精准换鞋与接触影融合交付。

---

## 5. 反向沉淀进系统知识库的硬资产

本次复盘直接反哺升级了以下 4 个核心模块：
1. `skills/art-director/references/brief-audit-and-pop-rules.md`（Brief 纠偏 + 色彩反差表 + POP 3 米识别标准）
2. `skills/photography-director/references/footwear-and-apparel-field-guide.md`（低机位防畸变、女性短裤防走光红线、卖点物理可视化字典、5600K 外拍补光）
3. `skills/production-qa/references/model-prompt-compilers.md`（Midjourney 65–85 词高密度词序 + 正向禁否定词 + 真实 SKU 两段式 SOP）
4. `skills/production-qa/references/failure-modes.md`（低仰拍三条腿、鞋底架桥、走光视角、黄昏漂移定点修法）
