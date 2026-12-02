# 商业出图与视频高频翻车修复库（Commercial Failure Modes）

> 来源：真实商业鞋服/静物出图看图审稿（`visual_image_review`）实战沉淀。供 `Production & Visual QA` 在发现画面缺陷时**按根因定点返工**，拒绝“再抽一轮碰运气”。

---

## 1. 解剖与姿态翻车

| 翻车症状 | 真实根因 | 责任部门 | 定点修法（直接照做） |
| :--- | :--- | :---: | :--- |
| **低仰拍跨步长出“第三条腿 / 三只鞋”** | 极端仰角下前后腿重叠透视 + Prompt 同时细写前脚与后脚动作，模型把遮挡部分多算一条腿 | `photography-director` + `production-qa` | 改为**纯外侧 3/4 侧面机位**让双腿沿对角线彻底分开；80% 笔墨只写前景主鞋；MJ 末尾加 `--no extra leg, third leg, three shoes` 并将 `--s` 降至 `80–120` |
| **低机位拍女性宽松短裤触犯防走光红线** | 仰角 >25° 且机位偏两腿内侧下方 + 宽松敞口裤脚 | `photography-director` + `art-director` | 机位移至身体**纯外侧 3/4 侧面**（仰角 ≤15°）；服装换成**合身五分骑行短裤 / 合身利落短裤**（`fitted matte cycling shorts`）；MJ 加 `--no loose shorts` |
| **人物僵硬定妆站桩 / 盯镜头笑** | 没写身体重心、阻力与视线落点 | `photography-director` | 写清重心前倾、发力腿与后蹬腿状态、视线看向运动前方或远景（MJ 避免在正向写 `not looking at camera`，直接写 `looking forward up the ridge`） |

---

## 2. 产品结构与物理接触翻车

| 翻车症状 | 真实根因 | 责任部门 | 定点修法（直接照做） |
| :--- | :--- | :---: | :--- |
| **鞋底像“搭桥”一样架空在石缝上 / 像要崴脚** | 岩石过于凹凸尖锐 + 仰角太大，鞋底翻起朝向镜头 | `photography-director` | 相机抬至与主鞋中底接近平齐（仰角 `10°–15°`）；地面指定为**连续斜坡整岩面**（`sloped granite rock surface`）；鞋底指定 `planted flat and firmly with tight continuous contact shadow`；若仅剩极小缝隙，直接局部重绘填岩补影 |
| **鞋底翻起占满画面，遮挡鞋面网布与侧面 Logo** | 镜头过低过仰（>30°），被迫从底部仰视鞋底 | `photography-director` | 强制锁死 **外侧 3/4 完整侧面轮廓（`full lateral profile`）**，减少仰角，让中底切面、足弓包覆与鞋面网布占视觉主角 |
| **广角拉长鞋头变形（像船尖）** | 焦段 <20mm 或把主鞋放在画面最底角边缘吃广角桶形拉伸 | `photography-director` | 焦段收敛到 **24mm–28mm**，主鞋放**下 1/3 偏左/中位置**，远离画幅死角 |
| **纯文生图画错真实 SKU 细节与 Logo** | 试图靠纯 Prompt 还原精确商用货号结构 | `production-qa` | 立刻切入**两段式生产 SOP**：Stage 1 锁构图/光影/安全区底图 → Stage 2 用真实白底多角度 SKU 图通过编辑模型/Kontext/Inpaint 换品并重打接触影 |
| **喂入产品白底图后，户外场景被拖成棚拍白背景** | 在 Midjourney 里把白底产品图错放进了 **Image Prompt（`--iw`）槽**，而非 **Omni Reference（`--oref`）槽** | `production-qa` | 产品白底图严格只放 `--oref`（`--ow 150–250`）；`Image Prompt` 槽只放带真实场景构图的骨架图（`--iw 1.2–1.6`） |

---

## 3. 色彩、光线与排版安全区翻车

| 翻车症状 | 真实根因 | 责任部门 | 定点修法（直接照做） |
| :--- | :--- | :---: | :--- |
| **夏季轻户外拍成了“秋日黄昏暖棕调”** | 模型默认给“outdoor sunlight”加夕阳滤镜；或在 MJ 正向里写了 `without warm yellow cast` 反而触发暖黄 | `photography-director` + `production-qa` | 正向锁定 `summer 10am daylight, cool neutral 5600K white balance` + 冷色岩石（`dark charcoal-grey granite`）；MJ 抽进 `--no sunset, golden hour, orange tint` 且 `--s 80–120` |
| **浅灰/白鞋与地面顺色“隐身”** | 浅色鞋配了浅灰花岗岩或过曝水泥，且没有低位补光 | `art-director` + `photography-director` | 强制切换深暗承托面（深炭灰冷岩/深沥青）+ 前侧低位 **3:1 柔光补光**提亮浅灰鞋身、拉开立体切面 |
| **顶部安全区被树枝/杂物/头顶占满，POP 无法排字** | Prompt 过长把安全区词挤到末尾（MJ 权重衰减），或未限定安全区占比 | `art-director` + `production-qa` | MJ 严格控在 65–85 词内；明确写 `Upper 30% clean pale blue sky negative space` + `--no branches in sky`；人物重心压在中下部 |
| **画面出现多余小杂物（垂落包带/杂草遮鞋）** | 模型补充的次要细节干扰视觉重心 | `production-qa` | 底图本身大局已达 8.5+ 分时**不要推倒重抽**，直接 1 次局部修补擦除杂物即可进换品阶段 |
