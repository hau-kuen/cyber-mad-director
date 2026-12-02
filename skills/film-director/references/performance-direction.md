# 表演指导库（给模特/演员的“导演话”，以及怎么写进提示词）

来源案例：`../examples/bathroom-lover-recognition-v2.md` 复盘。上一版把情绪写成形容词（joyful / shy / desire），模型只会贴表情，表演张力弱。本库把情绪改写成**目标、潜台词、阻力和身体事务**，再翻成模型能执行的动词。

参考：Judith Weston《Directing Actors》的“可演指令”（action verbs、objective，不给结果指令）；布雷松“抵抗情绪而产生的情绪”。

## 1. 每个有人的镜头先回答五个问题

| 问题 | 写法示例（洗手间案例 镜 3） |
|---|---|
| 她想要什么（目标，对着对方） | 让他以为她不在乎 |
| 她在藏什么（潜台词） | 其实想死他了 |
| 什么在阻止她（阻力） | 自尊 / 意识到自己衣着 / 场所 |
| 她的手和脚在干什么（身体事务） | 抿嘴、咬唇内侧、低下巴 |
| 这一镜结束时动作完成到哪（落幅） | 笑收不回去，眼睛仍在他身上 |

## 2. 不要写 → 改写成

| 不要写（结果/形容词） | 改写（动作 + 藏） |
|---|---|
| joyful, happy smile | presses her lips together to stay composed, but the smile breaks through anyway; cheeks rise, a silent laugh escapes through her nose |
| shy, blushing | tucks a strand of hair behind her ear, bites the middle of her lower lip, lifts her eyes for half a second, then lets them slide away |
| desire, seductive | holds his gaze without looking away this time, lips part on a slow inhale, swallows, one slow blink that does not break the gaze |
| nervous | thumb rubs along a grout line, weight shifting from foot to foot |
| surprised | goes still mid-gesture, head lifts, does not turn yet |
| embarrassed | stops mid-step, grabs the shirt front together, glances down at herself |
| resolved / decides | on a long exhale her grip loosens one finger at a time |

## 3. 身体事务词库（按部位，可直接拼）

- **手**：tucks hair behind her ear / fingertips linger on her earlobe / grips the shirt front closed / loosens her grip one finger at a time / palm flat against the cold tile / thumb traces a grout line / one arm crosses her waist / hand hovers, then drops
- **脚**：toes curl against the cold tile / one heel lifts and settles / a quick half step forward, then stops / steps backward until her shoulder blades touch the wall
- **头与颈**：turns her head over her shoulder / dips her chin / lets the back of her head rest against the wall / lifts her chin / a swallow moves through her throat
- **嘴**：presses her lips together / bites the inside of her lip / teeth touch the middle of her lower lip, then release / lips part on an inhale
- **呼吸**：a short sharp inhale lifts her shoulders / a silent laugh through the nose / a long exhale / a shiver at the cold

## 4. 导演话（中文）写法

写成对演员说话，第二人称，先给目标，再给阻力，最后给一个具体动作和“别做什么”：

> “你本来想装淡定，给他一张‘你迟到了’的脸。可看到他那一秒，气先吸进去了。笑从眼睛先出来，你想用嘴压住——压不住。别演高兴，演‘藏不住’。”

规则：

- 一镜只有一个目标；可以有两三个身体动作，但都服务同一个目标。
- 必须有“几乎”：想做没做、想藏没藏住。没有阻力就没有张力。
- 同一情绪在连续镜头里要升级或转向，不能重复（例：看他 → 躲 → 不躲）。
- 视线必须有对象和画面方向（看向画左门口的他），不看镜头。

## 5. 翻成提示词

- 静帧：把动作**定格在中途**（caught mid-turn / mid-step / mid-gesture），写“正在显示的”和“正在藏的”。
- I2V：动作按 0–2 / 2–4 / 4–6 秒排成动词句；最后一拍写完成与停住（落幅）。
- 中文导演话只放在分镜说明里，模型提示只放英文动作句。

## 6. 反模式

- 只写情绪名词或形容词。
- 静帧就是表情高峰，I2V 只剩呼吸。
- 双手下垂、身体正对镜头的“定妆站姿”。
- 三个情绪镜用同一构图只换表情。
- 动作没有完成就切（没有落幅）。
