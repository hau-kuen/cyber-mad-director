# 案例 v2：洗手间隔间，看见爱人——复盘与重新设计

- 日期：2026-12-01
- 上一版：`examples/bathroom-lover-recognition.md`（七镜，已出片）
- 用户终审意见（原话）：“你自己复盘下，不太行。你没有用摄影师的视角，只是单纯裁切图片，镜头语言不够丰富，也没有调动好模特的情绪和状态，表演张力很弱，重新思考下，是不是提示词不行。”
- 本文件：A 复盘 → B 重新设计的分镜（9 镜，约 49 秒）→ C 新提示词架构与逐镜成品提示词 → D 流程改进
- 内容边界：成年人、两情相悦、电影化，止于暗示，不出现露骨性行为；爱人始终不露脸。

---

## A. 复盘

### A0. 先看画面里到底有什么（逐镜抽帧核对）

| 镜 | 实际画面 | 问题 |
|---|---|---|
| 1 全景 | 参考图本身动起来：正面、平视、居中、全身直立，双手垂在身侧，门框左右对称 | 是“定妆照”，不是“镜头”。没有她在干什么，没有门口那个人 |
| 2 中景 | 镜 1 的同一机位往里裁到大腿，背景是一面与画面平行的平墙砖；她对着镜头旁边微笑 | 就是用户说的“单纯裁切”。透视、高度、焦段都没换 |
| 3 欢喜特写 | 正面、居中、平视，脸在画面上半，下半是胸口和蕾丝；笑从无到有 | 构图重心被胸口抢走，读起来像内衣大片，不像人物特写 |
| 4 娇羞特写 | 与镜 3 同机位同景别，顶上的壁灯突然入画；低眼—抬眼 | 3、4 连接是同景别跳切；壁灯穿帮造成不连续 |
| 5 手与衣襟 | 正面躯干，无脸，手捏衣襟停在胸口，几乎不动 | 像产品图；动作没有“完成”，没有落幅 |
| 6 爱欲特写 | 又是同一正面特写，唇微张 | 三个情绪镜（3/4/6）完全同一构图，观众只能看到“同一个脸换表情” |
| 7 锁骨超特 | 正面锁骨与胸口，无脸，无动作 | 视角变成凝视身体而不是理解她；与“非窥视观察”相反 |

共同特征：**7 镜全部正面、平视、居中、静止，背景都是一面与镜头平行的墙**。她的视线几乎贴着镜头，观众站在“爱人”的位置被她看，变成了对镜摆拍。整条片子没有一次机位改变带来的信息，也没有一次身体动作推动情绪。

### A1. 摄影师视角 / 机位与角度

- 只有一个机位：参考图那台“门口正面、胸口高度”的相机。所有景别都是在它的轴线上前后挪。
- 没有高低角度：从没放低到地砖、没升到爱人的眼高；没有侧面、没有反打、没有过肩。
- 没有 180° 轴线设计，也没有“她看向画左/画右”的视线方向，剪辑无从谈“对上”。
- 结论：摄影师会先问“这一刻谁在看、从哪看”，上一版只问了“景别要多大”。

### A2. 焦段与景深

- 上一版先后试过长焦再改回 50mm，最终三张脸都是同一 50mm 正面——焦段没有承担叙事。
- 应有的分工：环境与距离用 28–35mm（空间被拉开，门口显得远）；他的主观用 40mm 手持；情绪特写用 85–100mm 压缩背景、浅景深隔离；细节用微距。
- 背景永远是平墙 → 景深再浅也没有层次，因为后面没东西可虚。机位要斜着拍，让墙角、地砖缝、门框产生纵深线。

### A3. 镜头运动

- I2V 提示几乎都是 `locked-off` / `gentle breathing, slight drift`。结果：每镜都是“会呼吸的照片”。
- 根源在本 skill 自己的规则：“运动提示保持简单”“镜头用 locked-off，不要再加推拉摇”被执行成了“什么都别动”。简单应该指**一镜一个运动**，不是零运动。
- 缺的运动：横移带出前景视差、慢推贴近情绪峰值、移焦把注意力从影子转到脚、爱人视角的手持呼吸、门扇划过画面的自然划像。

### A4. 前景与空间层次

- 7 镜没有一个前景元素。门框、隔板边、扶手、门缝、门口的光带、他的肩膀、他的影子——场景里现成的东西一个没用。
- 没有前景就没有“隔着什么看她”的观察感，也就没有偷看与被看的张力。

### A5. 光的运用

- 光是平的、正面的、全片一样的。提示词只写了“available light / overhead fixture”，没写**光从哪来、落在她哪半边脸、什么时候变**。
- 场景本有两种光可用：隔间里偏暖的壁灯（顶光，眉骨下有阴影）和门外更亮更冷的日光灯（从爱人那一侧打进来）。她转向门口时，脸从暗处转进他那一侧的光——这本该是“欢喜”的光学动作。他的影子投进隔间——这本该是“他来了”的信息。

### A6. 表演调度与情绪弧线

- 欢喜、娇羞、爱欲被写成了三个**表情**，而不是三个**行为**。模型只会做出“微笑→收笑→张嘴”。
- 没有目标与潜台词：她想要什么？她在藏什么？她在跟什么抗争？缺了这些，表演就没有阻力，张力自然弱。
- 没有身体事务（physical business）：双手垂着、脚不动、身体正对镜头。真人演员这时会撩头发、脚趾抠地砖、抓紧又松开衣襟、往后退贴墙、咬唇又松开。
- 没有“几乎”：好的表演是想做又没做、想藏没藏住。上一版只有“做了”。
- 弧线是平的：每镜都从中性脸开始再给一点表情，没有一镜接着上一镜的动作往下走（落幅不完成，起幅不承接）。

### A7. 提示词结构

**直接回答：是，提示词是主要原因之一，但不是唯一原因。** 大约一半问题出在提示词，另一半出在流程和导演设计本身。

提示词的具体毛病：

1. 情绪用形容词/状态词写（joyful、shy、desire、residual warmth），模型只能贴表情。没有演员的**目标、潜台词、可执行的动词**。
2. 没有写机位：高度、角度、距离、在哪个物体后面、透视结果。只写了景别名。
3. 三张脸的提示词结构完全一样，只换表情句——模型当然给出同一构图。
4. 视线写成 `just beside the lens`，在正面机位里等于看镜头。
5. I2V 只写呼吸和漂移，没有逐秒节拍、没有一个明确的运镜动词、没有“这一镜结束时动作完成到哪”。
6. 没写“不要什么”：不要居中正面、不要对镜、不要内衣大片构图。
7. 角色锁定块占了提示词的大头，镜头语言被挤成一句话。

### A8. 流程

- 所有关键帧都由同一张正面参考图做编辑/外扩/裁切得到——参考图的机位被继承下来。参考图应该只锁身份和服装，不锁机位。
- 先定景别、后找角度；应该先画平面调度图（她、门、他、相机），再决定每个机位。
- 一镜只出一张、一条就用，没有备选；没有按“表演是否发生、视线是否对上”挑条。
- 上一版 skill 里写着“脸部三镜尽量同一焦距、同一机位高度，只改表情起始状态”，这条本身就是错的，已在本文件和 `workflow.md` 里推翻。
- 声音在画面没锁定前就反复重混，呼吸对不上很大程度是因为画面里根本没有清楚的呼吸动作可对。

---

## B. 重新设计的分镜

### B0. 平面调度与轴线（全部机位以此为准）

```
              北：隔间后墙（米色瓷砖，壁灯在墙高处，偏暖）
        ┌──────────────────────────┐
  西：  │   她（起始面向后墙）       │ 东：马桶、扶手、卷纸
  门铰  │                          │
  链侧  │         地砖              │
        └─────┬──────────┬─────────┘
              │  门口（开）│  ← 门外洗手间：更亮、偏冷的日光灯
              └──────────┘
              南：爱人站在门口（始终不露脸）
```

- 轴线：她 ↔ 门口（南北）。非主观镜头的机位一律在**东侧（马桶一侧）**，所以她看他时**视线一律朝画左**。
- 主观/反打镜头（镜 4）在门口轴线上，偏他右肩。
- 他的存在：脚步声、地上的影子、门口的冷光、镜 4 前景里虚掉的深炭灰呢大衣肩膀。永远不露脸。
- 画幅：全片统一 3:4 竖幅（沿用上一版交付规格）；若做院线版，同一分镜改 16:9，机位不变。
- 光：隔间内壁灯 = 暖顶光；门外日光灯 = 冷侧光，从门口方向（南）进来。她背对门时脸在暖暗处，转向门时脸进入冷光。

### B1. 情绪弧线与节拍总表（约 49 秒）

| 镜 | 秒 | 景别 | 机位 | 情绪节拍 | 她做的事（动词） |
|---|---|---|---|---|---|
| 1 | 0–6 | 全景 | 门外隔板缝，髋高，35mm，横移 | 等待 → 听见 | 手贴墙等，脚步停时僵住，慢慢回头 |
| 2 | 6–10 | 地面插入 | 地砖高度 10cm，50mm，移焦 | 他到了 | 他的影子滑进门槛；她脚趾抠地、脚跟抬起 |
| 3 | 10–16 | 侧面中近景 | 东侧眼高，85mm，极慢推 | 认出 → 欢喜破防 | 转进门口的光，抿嘴想忍，笑还是冲出来 |
| 4 | 16–22 | 过肩中景（反打） | 他右肩后，他的眼高，40mm 手持 | 欢喜 → 意识到被看 | 扑出半步，刹住，手抓衣襟、另一臂护腰 |
| 5 | 22–28 | 特写 | 他一侧偏轴、略高 15°，85mm，慢推 | 娇羞 | 别发到耳后，咬下唇，抬眼一瞬又躲开 |
| 6 | 28–32 | 细节插入 | 东侧髋高 45°，100mm 微距 | 转折：决定不遮了 | 抓紧的衣襟一指一指松开，布料滑开 |
| 7 | 32–37 | 反向全景 | 隔间东北角低位，28mm | 爱欲起：让出位置 | 退一步，背贴凉墙，一颤，后脑靠墙、下巴抬起 |
| 8 | 37–43 | 超近特写 | 下巴下方仰拍，100mm，极慢推 | 爱欲：不再躲 | 盯住他不躲，唇分开吸气，吞咽，慢眨眼后更定 |
| 9 | 43–49（+2 秒黑） | 中全景 → 门扇划像 | 门外东侧，120cm，35mm，锁定 | 落幅：让他进来 | 他的影子跨过门槛；她视线跟近；她伸手把门拉上，锁舌一响 |

相邻两镜的景别、角度、焦段都不同；三次“看他”（镜 3 侧面、镜 5 高位特写、镜 8 仰拍超特）用三种机位讲三种关系：忍不住 → 躲 → 不躲。

---

### 镜 1｜全景｜等他

- **时长**：6 秒
- **景别**：全景（全身在空间里，人只占画面约 1/3 高）
- **机位**：门外洗手间里，东侧隔板与门框之间的缝，相机髋部高度约 90cm，略仰；距离她约 2.5m
- **焦段/光圈**：35mm，f/2.8——前景隔板边虚，她清楚，后墙微虚
- **运动**：极慢向右横移约 20cm，前景隔板边从画右滑开，逐渐“露出”她（视差）
- **前景**：隔板金属边与镀铬把手，虚焦，占画面右侧约 35%
- **光源动机**：隔间壁灯从上方暖光，她背对门，脸在暗处；门外冷光在地砖上铺出一条亮带
- **表演指导**：“你已经在这儿等他很久了。一只手平贴在墙砖上，凉，你用拇指来回蹭砖缝——你在心里排练他进门时你要摆出什么脸。脚步声停下的那一下，你别马上回头。你整个人先僵住，因为你不确定是不是他。等确定了，再慢慢回头，头发顺着肩膀滑下去。”
  - 目标：等到他。潜台词：怕不是他，也怕自己太想他。
  - 身体事务：拇指蹭砖缝；另一只手松松地在腹前拢着衬衫。
- **情绪节拍**：0–2 秒 等待中的小动作；2–4 秒 画外脚步停，她停住，头微抬；4–6 秒 慢慢向左肩回头，视线朝画左飞出画外
- **剪辑动机**：在回头的动作中段切——把“她看到什么”留给下一镜回答
- **声音**：洗手间大空间混响 + 隔间内短混响；门外皮鞋走近，3 秒处停住；日光灯镇流器嗡声；她拇指蹭砖的细响

### 镜 2｜地面插入｜他的影子到了

- **时长**：4 秒
- **景别**：动作细节（不露脸）
- **机位**：隔间内靠近门槛，相机贴地约 10cm，水平看向她的脚
- **焦段/光圈**：50mm，f/2；起始焦点在门槛处的影子边缘，结束移焦到她的脚
- **运动**：锁定，只做一次移焦（rack focus）
- **前景**：灰色地砖与砖缝向后延伸，门槛金属条，门外冷光的亮带
- **光源动机**：门外日光灯在地上投出一个男人头肩的影子
- **表演指导**：“他到了。你的脚比你的脸先知道——脚趾抠住冰凉的地砖，后脚跟离地一点。不是演，是你身体往他那边倾了一下又被你按住。”
- **情绪节拍**：0–1.5 秒 影子从画左下滑进亮带，停在门槛；1.5–3 秒 焦点从影子移到她的脚；3–4 秒 脚趾蜷起、一只脚跟抬起又落下
- **剪辑动机**：脚跟落地 = 她认出了他，切到她的脸
- **声音**：最后一步鞋底停在瓷砖上；赤足与地砖的极轻摩擦；灯管嗡声

### 镜 3｜侧面中近景｜认出，欢喜破防（全片最强镜）

- **时长**：6 秒
- **景别**：中近景（胸口以上），关键帧为侧面 → 转为四分之三
- **机位**：隔间东侧，靠近马桶与扶手，相机与她眼睛同高；距离约 1.2m；起始拍她左侧面
- **焦段/光圈**：85mm，f/1.8——后墙瓷砖压成一片柔和米色，只有眼睛与睫毛最锐
- **运动**：极慢推近约 5%（从中近景推到偏紧的中近景），不摇不晃
- **前景**：画右下角一截虚掉的金属扶手
- **构图/卡位**：她在画右 1/3，脸朝画左，画左留出大片视线空间；头顶几乎贴画框，不留空头；下边缘卡在锁骨下方，不卡在胸口
- **光源动机**：起始她的脸在暖顶光下，眼窝有阴影；转向门口时，门外冷光打亮她的颊骨和眼睛，眼里出现一个冷色眼神光
- **表演指导**：“你本来想装淡定，给他一张‘你迟到了’的脸，嘴唇抿着。可看到他那一秒，气先吸进去了，肩膀跟着一提。笑从眼睛先出来，你想用嘴压住——咬住嘴唇内侧——压不住，鼻子里漏出一声没出声的笑。你低一下下巴想藏，眼睛还是黏在他身上。”
  - 目标：先装作不在乎。潜台词：其实想死他了。阻力：自尊。
- **情绪节拍**：0–1.5 秒 头转进光里，眼睛找到他，短促吸气、肩微提；1.5–3.5 秒 抿着的嘴撑不住，脸颊先上提，眼睛眯起；3.5–6 秒 低下巴、咬唇内侧想收，收不住，视线仍在他身上
- **剪辑动机**：在笑意最满、她最“没防备”的那一刻反打到他看到的她
- **声音**：一次短促吸气；鼻腔里一声闷住的笑气；头发擦过衬衫领子

### 镜 4｜过肩反打中景｜扑出半步，刹住

- **时长**：6 秒
- **景别**：中景（大腿中段到头顶，头顶紧）
- **机位**：门口，爱人右肩后，相机在他眼高约 172cm，对她略俯；距离约 1.8m
- **焦段/光圈**：40mm，f/2.8，手持，带人的呼吸起伏
- **运动**：手持微呼吸，她扑过来时相机本能地轻微后让 1–2cm
- **前景**：虚焦的深炭灰呢大衣肩膀和一截后脑轮廓（不露脸），占画左约 1/4；画右一条门框边
- **构图/卡位**：她在画面中偏右，身后墙角和地砖缝形成向后收的透视线；下边缘卡在大腿中段（不卡膝、不卡腰）
- **光源动机**：门外冷光从他身后打进隔间，她正面受冷光，后墙被暖壁灯染黄，形成冷暖两层
- **表演指导**：“第一反应是扑过去，光脚往前跨了半步。跨到一半你才突然想起自己现在什么样子——衬衫敞着、站在隔间里。你刹住，不是因为害羞，是因为你突然意识到他在看你。一只手一下子抓起胸前的衣襟，另一只胳膊横在腰上。笑还挂着，但开始变成不好意思的气，你低头看一眼自己，再抬眼看他。”
- **情绪节拍**：0–2 秒 前倾跨半步；2–3.5 秒 刹住，手抓衣襟、臂护腰；3.5–6 秒 低头看自己，再抬眼，笑转成难为情的呼气
- **剪辑动机**：在她“低头看自己”时切近——娇羞开始了，观众要靠近
- **声音**：赤足拍在瓷砖上一下；衬衫棉布被猛地攥住；笑气变成一口呼气

### 镜 5｜特写｜娇羞：看一眼就躲

- **时长**：6 秒
- **景别**：特写（下巴到头顶微切），慢推到更紧（下巴到眉上）
- **机位**：爱人一侧但偏离轴线（门口偏东），相机比她眼睛高约 15°；距离约 0.9m
- **焦段/光圈**：85mm，f/2
- **运动**：慢推近约 10%，全程匀速
- **前景**：无实体前景；背景是墙角与门边的柔焦
- **构图/卡位**：脸在画面上半，眼睛在上三分线；头顶轻切；画框下缘是黑衬衫的领与肩，不带胸口
- **光源动机**：冷光从画左照亮她迎向他的半边脸，另半边留在暖暗里；一缕头发落在颊上
- **表演指导**：“你想让他知道你有多高兴，但不想让他看出你有多想他。先把挡在脸上的头发别到耳后，手指在耳垂上多停一下。咬住下唇的中间，从睫毛底下抬眼看他——就半秒——撑不住了，眼睛往下、往旁边滑走，嘴唇松开，鼻子里笑一下。别演害羞，演‘藏’，藏的东西太明显了才是害羞。”
- **情绪节拍**：0–2 秒 别头发，手指停在耳垂；2–4 秒 咬下唇，抬眼看他半秒；4–6 秒 视线滑向画左下方躲开，唇松开，一口轻笑气
- **剪辑动机**：在视线躲开时切到手——她的不好意思落到了手上
- **声音**：头发被指尖拨动；极近的鼻息；一口很轻的笑气

### 镜 6｜细节插入｜衣襟：从抓紧到松开

- **时长**：4 秒
- **景别**：细节（手、前臂与衬衫门襟）
- **机位**：东侧，她髋部高度，与身体约成 45°；距离约 0.5m
- **焦段/光圈**：100mm 微距，f/2.8，焦点在指节
- **运动**：锁定
- **前景**：无；背景是虚掉的隔板与瓷砖
- **构图**：画面主体是手和棉布褶皱，蕾丝只在画边若隐若现；不拍成身体特写
- **光源动机**：冷光从画左掠过指节与布纹，布料的褶皱有清楚的明暗
- **表演指导**：“你一直把它攥着。然后，就在一口气呼出去的时候，你决定不攥了。一根手指一根手指地松，布从指缝里滑走，手在空中停一下，再垂下去。这是整场戏的转折：你选择不再遮。”
- **情绪节拍**：0–1.5 秒 指节发白地攥着；1.5–3 秒 随呼气一指一指松开；3–4 秒 布料滑开几厘米，手悬停后垂出画外
- **剪辑动机**：手出画 = 决定已经做出，切到更大的空间看她接下来做什么
- **声音**：棉布在指间的摩擦；一口长呼气

### 镜 7｜反向全景｜退一步，背贴凉墙

- **时长**：5 秒
- **景别**：全景（从她背后看向门口）
- **机位**：隔间东北角，相机低位约 100cm，略仰；从她右肩后看向门口
- **焦段/光圈**：28mm，f/4——近大远小的透视把门口推远
- **运动**：锁定；她向相机方向退，近景自然变大
- **前景**：她的右肩、头发和黑衬衫背面，逐渐占画右越来越多
- **构图**：门口是画面深处一块发亮的冷色矩形；他的长影子从门口斜铺进隔间，伸到她脚边；他本人不入画（至多门边一截虚焦大衣边）
- **光源动机**：门外冷光逆光勾出她头发和肩的边，隔间内暖壁灯从上方压暗
- **表演指导**：“你往后退一步，不是躲——你在给他让出进来的位置。背贴上墙砖的那一下很凉，你轻轻一颤，人反而清醒了。后脑靠上墙，下巴抬起来，你不躲了。”
- **情绪节拍**：0–2 秒 慢慢后退一步；2–3.5 秒 肩胛贴墙，一个细小的颤；3.5–5 秒 后脑靠墙，下巴抬起，面向门口
- **剪辑动机**：后脑碰墙的瞬间切到脸——她已经准备好了
- **声音**：赤足后退一步；肩背贴上瓷砖的轻响；一口被凉到的吸气

### 镜 8｜超近特写｜不再躲

- **时长**：6 秒
- **景别**：超近特写（额头中部到下巴）
- **机位**：在她下巴下方略低处仰拍约 20°；距离约 0.5m；她后脑靠墙，砖缝在背后斜穿画面
- **焦段/光圈**：100mm，f/2，焦点在靠镜头的那只眼
- **运动**：极慢推近约 10%
- **前景**：无
- **构图**：眼睛在上三分线、偏画右；视线向画左下方落向门口的他；画面略微不对称
- **光源动机**：门外冷光作主光从画左来；暖壁灯在额头与发际留一道暖边
- **表演指导**：“刚才你躲了两次。这次你不躲。你看着他，不眨眼，等他走过来。嘴唇松开吸一口气，咽一下。慢慢眨一次眼——眨完，眼睛回到他身上，比刚才更定。嘴角只动一点点，像在说‘你过来啊’。一个字都别说。”
  - 目标：让他走过来。潜台词：我想要你，你知道的。
- **情绪节拍**：0–2 秒 稳稳盯住他，不眨眼；2–4 秒 唇分开吸气，喉部一次吞咽；4–6 秒 一次慢眨眼，眼神回来更定，嘴角极轻一挑
- **剪辑动机**：眼神“定住”之后切出——情绪到顶，交给动作收尾
- **声音**：极近的吸气、吞咽；房间像被吸静，只剩灯管嗡声和她的呼吸

### 镜 9｜落幅｜让他进来，门关上

- **时长**：6 秒 + 2 秒黑场
- **景别**：中全景 → 门扇划过画面
- **机位**：隔间外，门口东侧，相机约 120cm，平视略俯；距离约 2m
- **焦段/光圈**：35mm，f/2.8
- **运动**：锁定。用门扇关上完成自然划像
- **前景**：画左下的地砖亮带与他的影子；画右一截门扇边
- **构图**：她背贴后墙，在画面中偏右；门口亮带占地面下半
- **光源动机**：他跨进去时，门口的光被他的身体挡住一部分，隔间里一暗；门关上后只剩门缝漏光，然后黑
- **表演指导**：“他往里走了。你眼睛跟着他走近，一直到他离你很近。你离开墙，往前迎一小步，伸手越过他去够门边——把门拉上。手伸出去就别收回来，门要关严。”
- **情绪节拍**：0–2 秒 地上他的影子跨过门槛，进入隔间（人不入画）；2–4 秒 她的视线从远到近跟着他，离墙前迎一小步；4–6 秒 她的手伸到门内侧边缘，把门朝镜头拉上，门板占满画面
- **剪辑动机**：动作完成（门关严）= 落幅完成，硬切黑
- **声音**：一步跨过门槛的鞋底声；门铰的轻响；锁舌“咔”一声；黑场里 2 秒房间底噪，然后静

---

## C. 新的提示词架构

### C1. 原则

1. **机位先行**：每张关键帧的第一句写相机在哪、多高、什么角度、多远、什么焦段、透视结果是什么。景别只是结果。
2. **动作代替形容词**：表情写成“正在做的身体动作 + 正在藏的东西”，并把关键帧定格在**转变的中途**，不是起点也不是高峰。
3. **视线有目标、有方向**：写清看向谁、在画面哪一侧、不看镜头。
4. **前景与光有动机**：每镜至少一个场景里本来就有的前景或光的变化。
5. **I2V 先写运镜动词，再写逐秒节拍，最后写锁定与禁止**；一镜一个运镜；最后一拍写动作完成到哪（落幅）。
6. 角色锁定块放在后面、写短，不要挤掉镜头语言。

### C2. 关键帧（静帧）模板

```
[SHOT] {shot size}, vertical 3:4 frame.
[CAMERA] shot from {exact position relative to her and the room}, camera at {height in cm / body reference}, {angle: eye-level / 15° high / low angle looking up}, about {distance} from her, {focal length}mm lens at f/{stop}, {visible perspective consequence: compressed background / converging floor-tile lines / wide spatial depth}.
[COMPOSITION] she sits {frame position, thirds}, facing frame {left/right} with lead room; {headroom rule}; frame edge cuts at {mid-thigh / collarbone / mid-forehead}; sharp focus on {eye / knuckles / shadow edge}.
[FOREGROUND] {real object in the set} out of focus, occupying {portion of frame}.
[ACTOR] caught mid-action: {physical business as verbs}; her face mid-transition: {what is showing} while {what she is trying to hide}; eyeline locked on {the man standing in the doorway}, off-frame {left}, not looking into the lens.
[LIGHT] {source 1 and where it falls}, {source 2 and where it falls}, {what is in shadow}.
[CHARACTER LOCK] (C4)
[TEXTURE LOCK] (C4)
[AVOID] (C4 keyframe avoid list)
```

### C3. I2V（转视频）模板

```
{ONE camera move, verb first, with speed}. Start exactly from the provided frame. One continuous shot, no cuts.
0–2s: {action verb + body part}, {eyeline}.
2–4s: {action verb + body part}, {what she almost does / hides}.
4–6s: {follow-through: the action completes and settles — 落幅}.
Keeps moving: {hair strand, shirt fabric, breath in the shoulders, flicker of fluorescent light, shadow on floor}.
Keep unchanged: her face and identity, hair, the open black shirt and black lace set, the stall layout, light direction.
Must not: look into the lens, break into a broad posed grin, pose for the camera, speak, warp the face or hands, change the outfit, show the man's face, add people, cut to another angle.
```

时长规则：4 秒 = 一个动作 + 一个运镜；6 秒 = 动作、反应、落幅三拍；不要超过三拍。

### C4. 共享锁定块

**角色一致性锁定（CHARACTER LOCK）**——每张关键帧都加，并同时把参考图作为身份参考：

```
the same adult East Asian woman as the reference image, late 20s, long slightly wavy dark hair, natural complexion, no glamour makeup, wearing the same unbuttoned loose black cotton shirt hanging open over a black lace bra and matching black lace briefs, barefoot; the same small beige-tiled toilet stall: grey floor tiles, white toilet on the east side, metal grab bar, toilet-paper holder, brushed-metal stall door and partitions with chrome handles
```

**爱人锁定（只在他出现影子/肩膀的镜头加）**：

```
the man is never seen: only his shadow on the floor or an out-of-focus dark charcoal wool coat shoulder at the edge of frame, no face, no hands touching her
```

**光与质感锁定（TEXTURE LOCK）**：

```
lit only by practical sources: a warm wall fixture high on the back wall of the stall giving soft top light, and brighter, cooler fluorescent spill coming through the open stall doorway from the washroom; uneven falloff, real shadows under brow and chin; shot on ARRI Alexa 35 with vintage spherical primes, Kodak 5219 film emulation, fine organic grain, gentle halation in highlights, realistic skin with visible pores and a slight sheen, no retouching
```

**关键帧禁止（AVOID）**：

```
not a centered symmetrical frontal portrait, not eye-level straight-on, she does not look into the lens, no posing, not a fashion or lingerie editorial, the framing does not dwell on her chest, no studio lighting, no beauty light, no rim light, no empty headroom, no extra people, no text
```

### C5. 逐镜成品提示词

> 用法：关键帧提示 = 镜头段落 + CHARACTER LOCK + TEXTURE LOCK + AVOID（下列已写好镜头段落，末尾标注需拼接的块）。I2V 提示直接整段使用。

#### 镜 1｜全景｜等他
注：门外隔板缝里横移，前景虚边，她背对门手贴墙；脚步停后回头。

关键帧：
```
Wide shot, vertical 3:4 frame. Shot from outside the stall in the washroom, through the narrow gap between the metal partition and the door frame, camera at hip height about 90cm, slightly low angle, about 2.5 metres from her, 35mm lens at f/2.8, deep stall space with converging floor-tile lines. She stands in the right third of the frame, three-quarter from behind, facing the back wall, her whole body small inside the tiled room, headroom tight. Foreground: the out-of-focus brushed-metal partition edge and its chrome handle fill the right third of the frame. She is caught mid-wait: her left palm flat against the beige wall tiles at shoulder height, thumb tracing a grout line, her right hand loosely holding the open shirt closed at her stomach, head bowed, weight on one bare foot. Her face is half hidden in warm shadow. A band of cool light from the doorway lies across the grey floor tiles behind her. + [CHARACTER LOCK] + [TEXTURE LOCK] + [AVOID]
```
I2V：
```
Slow lateral camera slide to the right, about 20 centimetres, the out-of-focus partition edge sliding out of frame and revealing more of her, strong parallax. Start exactly from the provided frame. One continuous shot, no cuts.
0–2s: her thumb rubs slowly along the grout line, her head stays bowed, small breath in the shoulders.
2–4s: she suddenly goes still, as if she heard footsteps stop; her head lifts slightly but she does not turn yet.
4–6s: she slowly turns her head over her left shoulder toward the doorway, her hair sliding off the shoulder, her eyes travelling out of frame to the left; the turn completes and holds.
Keeps moving: hair, the hem of the shirt, the faint flicker of the fluorescent band on the floor.
Keep unchanged: her face and identity, hair, the open black shirt and black lace set, the stall layout, light direction.
Must not: look into the lens, smile yet, walk, pose, warp the face or hands, add people, cut.
```

#### 镜 2｜地面插入｜他的影子到了
注：贴地机位，影子滑进门槛，移焦到她蜷起的脚趾。

关键帧：
```
Low insert shot, vertical 3:4 frame. Camera lying on the grey floor tiles just inside the stall threshold, lens about 10cm above the floor, looking level along the floor toward her bare feet, 50mm lens at f/2, the tile grout lines receding toward her. In the foreground the metal threshold strip and a bright band of cool fluorescent light from the doorway; the edge of a man's head-and-shoulders shadow has just entered the light band from the lower left, in sharp focus. Her bare feet stand in the background, softly out of focus, toes pressed to the cold tile, one heel just beginning to lift. No face in frame. + [the man lock] + [TEXTURE LOCK] + no extra people, no text
```
I2V：
```
Locked-off camera with a single rack focus from the shadow in the foreground to her bare feet in the background. Start exactly from the provided frame. One continuous shot, no cuts.
0–1.5s: the man's shadow slides further into the band of light and stops at the threshold.
1.5–3s: focus pulls from the shadow edge to her feet.
3–4s: her toes curl against the cold tile and one heel lifts a few millimetres, then settles back down.
Keeps moving: slight flicker in the fluorescent light band.
Keep unchanged: her feet and skin tone, floor tiles, threshold, light direction.
Must not: show the man or his face, move the camera, add people, cut.
```

#### 镜 3｜侧面中近景｜欢喜破防（最强镜）
注：她转进门口的冷光，抿嘴想忍，笑还是冲出来——光、动作、潜台词同时发生。

关键帧：
```
Medium close-up, vertical 3:4 frame. Shot from inside the stall on the toilet side, camera at her eye level about 1.2 metres away, 85mm lens at f/1.8, the beige back-wall tiles compressed into a soft warm blur behind her. She is placed in the right third of the frame in near profile, caught mid-turn toward the doorway on frame left, head three-quarters over her shoulder, wide lead room on the left; the top of her head nearly touches the top edge, no empty headroom; the frame bottom cuts just below her collarbones at the open black collar. Foreground: an out-of-focus sliver of the metal grab bar in the lower right corner. Her eyes have just found him: cool light from the doorway is starting to fall across her cheekbone and put a cold catchlight in her eye, while the rest of her face is still in warm overhead shadow. Her lips are pressed together, trying to hold a composed face, but the corners are already giving way and the upper cheeks are beginning to lift; a quick inhale has raised her shoulders. Eyeline locked on the man in the doorway, off-frame left, not looking into the lens. + [CHARACTER LOCK] + [TEXTURE LOCK] + [AVOID]
```
I2V：
```
Very slow push-in, about 5 percent, smooth and constant. Start exactly from the provided frame. One continuous shot, no cuts.
0–1.5s: she finishes turning her face into the cool light from the doorway, eyes fixed on him off-frame left, a short sharp inhale lifts her shoulders.
1.5–3.5s: she presses her lips together to stay composed, but the smile breaks through anyway: cheeks rise, eyes narrow, a silent laugh escapes through her nose.
3.5–6s: she dips her chin and bites the inside of her lip to put the smile away; it does not go; her eyes stay on him and the smile settles warm.
Keeps moving: loose strands of hair, the shirt collar shifting with her breath.
Keep unchanged: her face and identity, hair, the open black shirt, light direction, background tiles.
Must not: look into the lens, open her mouth into a broad posed grin, show teeth widely, laugh out loud, speak, move her head toward the camera, warp the face, cut.
```

#### 镜 4｜过肩反打中景｜扑出半步，刹住
注：他的视角，前景虚大衣肩；她冲出半步又刹住，抓衣襟。

关键帧：
```
Medium shot over the shoulder, vertical 3:4 frame. Shot from the doorway behind the man's right shoulder, camera at his eye height about 172cm looking slightly down at her, about 1.8 metres away, 40mm lens at f/2.8, handheld, the stall corner and floor-tile lines converging behind her. Foreground: an out-of-focus dark charcoal wool coat shoulder and the back edge of his head fill the left quarter of the frame, no face; a strip of door frame on the right edge. She is right of centre, framed from mid-thigh to just above her head, tight headroom. She is caught mid-step toward him, one bare foot forward, body leaning in, the laugh still on her face, and she is just starting to stop herself: one hand rising toward the open front of her shirt. Cool light from the doorway falls on her front; the back wall is warm from the wall fixture. Eyeline on the man, slightly up toward the lens side but past it, not into the lens. + [the man lock] + [CHARACTER LOCK] + [TEXTURE LOCK] + [AVOID]
```
I2V：
```
Handheld camera with subtle human breathing, recoiling one or two centimetres as she comes forward. Start exactly from the provided frame. One continuous shot, no cuts.
0–2s: she takes a quick half step toward him, bare foot landing on the tile.
2–3.5s: she stops mid-step, suddenly aware of how she looks; one hand grabs the shirt front together at her chest, the other arm crosses her waist.
3.5–6s: she glances down at herself, then lifts her eyes back to him; the laugh turns into an embarrassed exhale; she stays where she stopped.
Keeps moving: shirt fabric swinging, hair.
Keep unchanged: her face and identity, outfit, the out-of-focus coat shoulder in the foreground, stall layout, light direction.
Must not: turn the man around or show his face, let him touch her, look into the lens, pose, warp hands, cut.
```

#### 镜 5｜特写｜娇羞：看一眼就躲
注：略高机位慢推，别发、咬唇、抬眼半秒又躲开。

关键帧：
```
Close-up, vertical 3:4 frame. Shot from the doorway side but off-axis, slightly to the east, camera about 15 degrees above her eye line, about 0.9 metres away, 85mm lens at f/2, the corner of the tiled wall and the stall door edge softly blurred behind her. Her face fills the upper part of the frame, eyes on the upper third, the top of her head slightly cropped, the frame bottom ends at the black shirt collar and shoulders, not her chest. Cool doorway light lights the side of her face turned toward him, the other side stays in warm shadow. She is caught mid-gesture: fingers tucking a strand of hair behind her ear, eyes lowered toward the floor, the remains of an embarrassed smile, teeth just touching the middle of her lower lip. + [CHARACTER LOCK] + [TEXTURE LOCK] + [AVOID]
```
I2V：
```
Slow steady push-in, about 10 percent. Start exactly from the provided frame. One continuous shot, no cuts.
0–2s: she finishes tucking the hair behind her ear, her fingertips lingering on her earlobe.
2–4s: she bites the middle of her lower lip and lifts her eyes up through her lashes to him, off-frame left, for half a second.
4–6s: she cannot hold the look; her eyes slide down and away to the lower left, she releases her lip, a small breath of a laugh through her nose, a faint flush in her cheeks.
Keeps moving: hair strands, breath in the shoulders.
Keep unchanged: her face and identity, hair, shirt collar, light direction.
Must not: look into the lens, pout, wink, pose, exaggerate the shyness, speak, warp fingers or face, cut.
```

#### 镜 6｜细节插入｜衣襟松开
注：微距只拍手和布，攥紧到一指一指松开，布滑开几厘米。

关键帧：
```
Detail insert, vertical 3:4 frame. Camera on her right side at hip height, at about 45 degrees to her body, about 0.5 metres away, 100mm macro lens at f/2.8, focus on the knuckles. The frame is filled by her right hand gripping the open black cotton shirt front near her sternum, knuckles pale with tension, deep folds in the fabric, part of her forearm; only a hint of lace at the very edge of the frame. Background: blurred metal partition and beige tiles. Cool light from the left grazes the knuckles and the weave of the cotton. No face in frame. + [CHARACTER LOCK] + [TEXTURE LOCK] + the framing is about the hand and fabric, not the body; no text
```
I2V：
```
Locked-off camera, shallow focus held on the knuckles. Start exactly from the provided frame. One continuous shot, no cuts.
0–1.5s: her hand holds the shirt tightly closed, a slight tremor in the knuckles.
1.5–3s: on a long exhale her grip loosens one finger at a time.
3–4s: the cotton slides out of her fingers and falls open a few centimetres; her hand hovers for a moment, then drops out of frame.
Keeps moving: the fabric folds, breath moving the shirt.
Keep unchanged: hand shape and skin tone, the black shirt, light direction.
Must not: show more of her body, add hands, change the outfit, move the camera, cut.
```

#### 镜 7｜反向全景｜退到墙边
注：从隔间角落看她背影与发亮的门口，他的影子铺进来；她后退贴墙、抬下巴。

关键帧：
```
Reverse wide shot, vertical 3:4 frame. Camera in the back corner of the stall on the toilet side, low at about 100cm, slightly low angle, looking past her right shoulder toward the open doorway, 28mm lens at f/4, strong near-far perspective that makes the doorway feel distant. Foreground right: her right shoulder, hair and the back of the black shirt, slightly soft. Deep in the frame the doorway is a bright cool rectangle of fluorescent light; a long shadow of a man stretches from the doorway across the floor tiles toward her bare feet; the man himself is not in frame. Cool backlight from the doorway edges her hair and shoulder; the warm wall fixture above leaves the stall dim. She is caught mid-step, moving backward toward the camera and the back wall, facing the doorway. + [the man lock] + [CHARACTER LOCK] + [TEXTURE LOCK] + [AVOID]
```
I2V：
```
Locked-off camera. Start exactly from the provided frame. One continuous shot, no cuts.
0–2s: she slowly steps backward toward the camera, one bare step on the tile, her shoulder growing larger in the foreground.
2–3.5s: her shoulder blades touch the cold tiled wall; a small shiver runs through her shoulders.
3.5–5s: she lets the back of her head rest against the tiles and lifts her chin, still facing the bright doorway; she stays there.
Keeps moving: the man's shadow on the floor shifting slightly, hair, the hanging shirt.
Keep unchanged: her identity, outfit, the doorway light, stall layout.
Must not: show the man's face or body, turn her face to the camera, pose, cut.
```

#### 镜 8｜超近特写｜不再躲
注：仰拍超特，她盯住他不躲，唇分开、吞咽、慢眨眼后更定。

关键帧：
```
Extreme close-up, vertical 3:4 frame. Camera slightly below her chin looking up about 20 degrees, about 0.5 metres away, 100mm lens at f/2, focus on the nearer eye. The back of her head rests against the beige tiles; a grout line runs diagonally behind her. Framed from mid-forehead to chin, slightly off-centre, eyes on the upper third, right of centre. Cool doorway light is the key from frame left; the warm wall fixture leaves a warm edge along her hairline. Her eyes look down along her nose toward the man off-frame left, steady, lids slightly heavy, not looking away this time; lips just beginning to part; a pulse visible at the edge of her throat. Not looking into the lens. + [CHARACTER LOCK] + [TEXTURE LOCK] + [AVOID]
```
I2V：
```
Very slow push-in, about 10 percent, perfectly steady. Start exactly from the provided frame. One continuous shot, no cuts.
0–2s: she holds his gaze without blinking, off-frame left; only her breath moves.
2–4s: her lips part on a slow inhale; a swallow moves through her throat at the bottom edge of the frame.
4–6s: one slow blink that does not break the gaze; her eyes return to him even steadier, and the corner of her mouth lifts by a millimetre.
Keeps moving: breath, the faint flicker of the fluorescent light on her skin.
Keep unchanged: her face and identity, the tile background, light direction.
Must not: look into the lens, lick or bite her lips theatrically, pout, close her eyes for long, moan, speak, warp the face, cut.
```

#### 镜 9｜落幅｜让他进来，门关上
注：机位留在门外。他的影子跨进去，她伸手把门拉上，门板划过画面，锁舌一响。

关键帧：
```
Medium-wide shot, vertical 3:4 frame. Camera outside the stall on the east side of the doorway, at about 120cm, eye level tilting slightly down, about 2 metres away, 35mm lens at f/2.8. She stands right of centre with her back against the tiled back wall, framed from the knees up with tight headroom, head still resting on the tiles, looking toward the doorway on frame left. Foreground lower left: the bright band of doorway light on the floor tiles with the man's shadow at the threshold; foreground right: the edge of the open stall door. Warm dim light inside the stall, cool light from the washroom. + [the man lock] + [CHARACTER LOCK] + [TEXTURE LOCK] + [AVOID]
```
I2V：
```
Locked-off camera. Start exactly from the provided frame. One continuous shot, no cuts.
0–2s: the man's shadow moves forward across the threshold into the stall; he stays out of frame; the light inside dims as his body blocks the doorway.
2–4s: her eyes follow him as he comes close, from far to near on frame left; she pushes away from the wall and takes one small step forward.
4–6s: she reaches past frame left for the inside edge of the stall door and pulls it closed toward the camera; the door panel sweeps across and fills the whole frame, closing completely.
Keeps moving: the shadow, the swinging door, a sliver of light at the door gap.
Keep unchanged: her identity, outfit, stall layout.
Must not: show the man's face or body, any kissing or touching on screen, look into the lens, leave the door half open, cut.
```

若镜 9 一条做不完整三拍：用首尾帧（首帧 = 上面的关键帧，尾帧 = 门板几乎占满画面、门缝只漏一线光），或拆成 9a（影子进门、她视线跟近，4 秒）+ 9b（门扇关上的插入，2 秒）。

---

## D. 流程改进

1. **先画调度图，再定机位**：每条片子先画平面图（人物、门、窗、光源、相机位置），标轴线与视线方向，然后才写景别。
2. **每个关键帧从自己的机位生成，绝不从别的帧裁切**：参考图只当身份与服装参考（identity / wardrobe reference），提示词第一句写新机位。生成后检查：透视线、地砖缝方向、背景可见内容是否符合这个机位；不符合就重出，不要裁。
3. **关键帧定格在转变中途**：静帧要能看出“上一秒”和“下一秒”，否则 I2V 只会让它呼吸。
4. **情绪转折用首尾帧**：若所用模型/节点支持首帧+尾帧（例如 ComfyUI 中带首尾帧条件的视频节点），把转折镜（3、4、5、9）做成首尾两张关键帧，中间交给模型补；不支持时，把尾帧状态写进 I2V 的最后一拍。
5. **每镜至少出 3–4 条，按下面顺序挑**：
   1) 身份、服装、场景没漂；2) 动作真的发生了，顺序对；3) 视线方向对（画左、不看镜头）；4) 最后一拍有落幅、动作完成；5) 运镜只有一个、没有自作主张的切镜；6) 表情不过火。前一项不过，不看后一项。
6. **剪辑锁定后再做声音**：先粗剪（用 I2V 自带声做参考），画面锁定后，逐镜标出呼吸、吞咽、脚步、布料的帧位置，再铺一条贯穿全片的房间底噪和动作同期层。不要在画面还在改的时候反复重混呼吸。
7. **交付规格一次定好**：全片统一画幅（3:4）、720p 宽、视频码率约 1.5 Mbps、关键帧间隔 ≤ 2 秒，避免中途卡顿。
8. **回看清单**：交片前对着本文件 A 节逐类自查一遍（机位是否变化、相邻镜是否同构图、有无前景、光是否有动机、她是否有动作和目标、有无落幅）。
