# 微表情与情绪流露库

写面部特写、超近特写，或需要看见情绪如何从克制里漏出来时，打开本文件。按需选用模块，不要一次堆多个事件。后续新部位或新流露模式用同一格式补充：块名、适用、英文原文、使用注意。

本库只提供可观察的面部行为与流露过程，不提供 happy / sad 之类情绪贴纸。科学名称（微表情、局部流露、动作单元）写在说明里，不要把分类标签直接塞进提示词。

## 原则

1. **写看得见的微行为，不写情绪标签。** 先写眉、睑、视线、唇、颌、喉等部位发生了什么，再让观众自己读出情绪。这与 FACS 的立场一致：先描述面部动作，再谈含义。
2. **写流露过程，不写摆好的表情。** 镜头里应能感到人物在忍、在听、在想；真情绪是漏出来的，不是演出来的。
3. **一镜一次面部事件。** 一个镜头只做一件事。5–8 秒里的变化必须小、慢、不规则，不要把一场情绪蒙太奇塞进同一段。
4. **思考在先，表情是结果。** 给角色一个具体念头或欲望，脸因思考而动。不要先规定“这张脸应该看起来悲伤”。
5. **演克制，不演释放。** 摄影机往往更在意人物不想让人看见的东西，以及几乎破裂却没有破裂的那一下。
6. **空脸不是克制。** 布雷亚要的是不由自主的流露，不是故意面无表情。少做，但里面要有想法；眼睛必须是活的。

### 需要分清的几类现象

这些区分帮助选模式和掌握分寸，不必写进提示词。

- **宏观表情（macro）**：通常认为的“正常”表情，大约 0.5–4 秒，较明显，若在说话则往往与语气内容相符。
- **微表情（micro）**：整张脸的情绪被压缩到半秒或更短（有记录可短至约 1/25 秒），常被错过。可能来自有意识的压抑，或本人尚未察觉的抑制，是真情绪的短暂泄漏。
- **微弱 / 局部表情（subtle / partial）**：常常只出现在一个区域（眉、睑、颊、鼻、唇），强度很低。可能是情绪刚起，或强情绪没能完全遮住。对 5–8 秒镜头，这类比科学意义上的闪切微表情更常用、也更可拍。
- **假装 / 掩饰（false / masked）**：脸上摆出并非正在感受的情绪，或用另一种表情盖住真实感受。假笑常停在嘴角，外眼角肌肉不参与；掩饰时上下半脸可能短暂不一致。
- **展示规则（display rules）**：社会教人如何管理脸上的情绪，例如减弱、中性化、用别的情绪盖住、或完全装出来。戏剧里的“体面”“礼貌”“不服软”，往往就是展示规则在起作用。

经验研究还提示：完全假装很难做到滴水不漏；不一致的泄漏常常只出现在上半脸或下半脸；掩饰（用别的表情去盖）时眨眼可能变多，中性化（努力绷成空白）时眨眼可能变少。泄漏只说明有什么东西没对上，不能当成说谎的证据。本库把它当作表演结构来用，不把它写成测谎结论。

### 对模型时间的改写

科学微表情往往短于半秒，当前 image-to-video 很难稳定做出 1/25 秒的整脸闪切，也容易做成抽搐或跳切。本库在 5–8 秒镜头里，默认写的是：**一次克制下的局部流露，或一次思考转折**——起始慢、幅度小、高峰很短、然后消退或收回。不要在提示词里要求“a 1/25 second micro-expression”。

## 怎么拼一条提示

1. 从「流露与思考转折模式」选 **一个** 主模式。
2. 从「面部地图」选 **两到三个** 部位词块，通常以上半脸或下半脸之一为主，不要上下同时大动。
3. 拼上 `prompt-blocks.md` 里的环境光、皮肤质感；转视频时再加呼吸与微动。
4. **静态关键帧**写起始状态：还在克制、还在听、或上一镜留下的残留张力，不要把高潮表情已经摆满。
5. **5–8 秒运动提示**只写这一次面部事件的时间结构（起始—停留—消退，或几乎发生又收回），镜头保持锁定或极慢不规则漂移。

## 面部地图

下列英文是可直接拼接的词块。中文说明何时用、不要写成什么。可按部位继续追加变体。

### 眉与眉心

适用：担忧、隐痛、克制的怒意刚冒头，或努力维持镇定但眉心先漏。

```
inner brows slightly drawn together, a faint vertical tension at the glabella, no theatrical frown
```

```
a barely visible lift at the inner brows, the rest of the forehead almost still
```

注意：不要写 deep furrowed brow、angry frown。内眉微抬或眉心一线紧张已经足够。外眉单侧轻抬接近“怀疑”的社交信号，只能偶用，不要当成万能微表情。

### 眼睑

适用：警觉、疲倦、忍住不看、怒意被压在眼里，或故意睁大的表演需要被避免时。

```
upper lids slightly heavier than a posed alert look, a faint tightening around the palpebral aperture, no widened cartoon eyes
```

```
eyes a fraction more open than rest, whites faintly more visible, the lids otherwise quiet
```

注意：不要写 eyes wide with shock、dramatic glare。上睑微开与睑缘微收是两种力，不要同时写成又圆又挤。

### 视线与视线轴

适用：几乎所有面部特写。视线先说明人在看谁、在想什么，再谈表情。

```
stable off-camera eyeline just beside the lens, eyes actively thinking, gaze holding without looking into the camera
```

```
the eyes stay on the same point until a thought arrives, then the gaze shifts a few millimetres and holds again
```

注意：不要写 looking at the camera，除非用户明确要求打破第四面墙。视线只能在念头改变时移动一次。近镜头里不要让眼睛四处游走。

### 眨眼

适用：思考落地、紧张被按住、或从努力中性化的少眨眼状态里漏出一口气。

```
infrequent, irregular blinking, one delayed blink after a thought lands, not a nervous flutter
```

```
blink rate slightly reduced while composure is held, then a single heavier blink as the feeling is pushed down
```

注意：不要写 rapid blinking、fluttering lashes。特写里无意义的连眨会像紧张或空转。中性化的克制可以少眨；用笑容去掩饰时，可以允许比平时稍多、但不要抖成表演。

### 泪膜与湿润

适用：悲伤、羞赧、被刺痛却不许自己哭。拍“哭前”，不拍“哭戏”。

```
eyes gradually glazing with a thin tear film, moisture gathering at the lower lid, no tears falling, no crying performance
```

注意：不要写 weeping、tears streaming、trembling chin of sadness。目标是湿润与忍住，不是把眼泪挤出来。

### 鼻翼

适用：屏息、厌恶被压住、欲望或怒意在呼吸里先漏。适合超近特写。

```
a barely visible flare of the nostrils on a held breath, then a small irregular release
```

注意：不要写 nose wrinkled in disgust（那是更大幅度的皱鼻）。屏息后的鼻翼微动比皱鼻子更适合本 skill。

### 脸颊

适用：真笑与假笑的分别，或笑意是否抵达眼睛。

```
a faint lift in the cheeks that slightly narrows the eyes, crow's-feet barely suggested, never a broad posed grin
```

```
the mouth hints at a smile but the cheeks and eyes stay uninvolved
```

注意：不要写 big smile、perfect Hollywood grin。面颊提起并轻轻带动眼轮匝肌，和只动嘴角，是两种完全不同的事。

### 鼻唇沟

适用：不对称的克制、嘲讽被按住、笑意或厌恶只在一侧加深。

```
a slight deepening of one nasolabial fold, uneven and restrained, not a carved theatrical crease
```

注意：不要两侧同时刻出深深的法令纹。轻微、不对称、很快收回，才像泄漏。

### 唇与人中

适用：话到嘴边、笑意起灭、忍住不说、开口前的准备。超近特写可只拍嘴。

```
lips gently pressed together, a tiny unsettled movement at the philtrum, the mouth starting a shape and abandoning it
```

```
lip corners begin to lift a millimetre, then die back to a neutral close
```

```
the lips thin slightly as they press, no snarl and no pout
```

注意：不要写 biting lip seductively、sad pout、angry snarl。舔唇、轻抿、嘴形起了又放弃，当作人物自己的习惯性动作即可，不要写成调情套路。

### 下颌

适用：把情绪咬住、然后出现一丝松开；或怒意、决心只存在于咬肌。

```
jaw set with quiet tension, a faint engagement at the masseter, then a millimetre of release
```

注意：不要从第一帧就死死咬牙到结束，那会像在用劲演戏。先有咬住，再有几乎看不见的松开，戏才在过程里。

### 吞咽与喉结 / 脖颈

适用：布雷亚式面部停留、开口之前、把涌上来的东西咽回去。可与不露脸的脖颈超近特写连用。

```
a half-suppressed swallow, a small rise in the throat before any speech, no gulp for emphasis
```

注意：不要写 dramatic gulp、visible swallow to show anxiety。一次就够，动作要克制到几乎能错过。

### 微颤与残留张力

适用：冲动过去之后，脸没有回到光滑的空脸；或忍住时皮肤下有极轻的不稳定。

```
a residual tightness left in the face after the impulse passes, a faint irregular tremor under the skin, not a reset to a blank beauty face
```

注意：不要写 shaking with emotion、vibrating jaw。残留比发作更有电影感；微颤必须极轻，否则会像伪影。

## 流露与思考转折模式

每个模式是一条可复用的英文块，通常用于 image-to-video；静态关键帧只用它的起始状态。一次只选一个模式。可按主题继续追加。

### 1. 克制崩开一线

适用：一直维持体面，真情绪只在一个部位闪过，随即被按回去。

```
the face holds a composed, socially correct stillness; a small inconsistent change leaks in one region only — the inner brows or the mouth, not both — then composure is recovered without a posed reset
```

注意：泄漏只发生在上半脸或下半脸之一。恢复时不要变成假面般的光滑，留下一点残留张力。

### 2. 思考落地后的延迟眨眼

适用：听懂了一句话，或心里忽然有了一个决定，但脸上几乎不动。

```
eyes remain open and still on a fixed eyeline while a thought lands; after a short delay, one slower blink, then the face stays nearly unchanged
```

注意：这是一次思考事件，不是“伤心的眨眼”。不要再加转头或开口。

### 3. 眼里起雾但不哭

适用：悲伤、羞愧、被刺痛，人物在阻止自己崩溃。拍抵抗，不拍释放。

```
the face stays composed and almost still; over several seconds the eyes gradually film with moisture, the lower lids grow slightly heavier, breath stays shallow, no tear falls and the mouth does not crumple
```

注意：如果用户要哭出来，应另起一镜，并且仍然先经历这一段“哭前”。不要从第一秒就开始掉泪。

### 4. 开口前的吞咽

适用：有话要说却先咽下去；或话到嘴边又改主意。也可作为超近特写单独一镜。

```
the mouth parts as if to speak, then closes; a half-suppressed swallow moves through the throat, the jaw settles, and the person remains silent
```

注意：不要真的说出台词，除非这条镜头的唯一事件就是开口。嘴形启动又放弃，本身已经是事件。

### 5. 笑意起又灭

适用：礼貌、掩饰、欲望被收回、明明不该笑却几乎笑了。

```
the mouth begins a small smile that never reaches the eyes; the lift dies within a second or two, leaving the lips slightly tighter than before
```

注意：这不是灿烂的假笑表演。幅度要小到几乎像没发生。若要写“强颜欢笑维持到结束”，改用模式 11，不要和“起又灭”叠在一起。

### 6. 下颌咬紧后松开一丝

适用：怒意、忍耐、把已经涌上来的冲动重新咬回去。

```
the jaw is already set; after a beat the masseter tightens a little more, then releases a millimetre, the lips staying closed and the eyes almost still
```

注意：事件在“再紧一下然后松开”，不是从放松突然变成咬牙切齿。

### 7. 延迟反应

适用：坏消息、意外、侮辱刚到达。先是令人不安的静止，意义后到。

```
after the off-screen cue, the face stays unnervingly still for a couple of seconds, breath held; only then a small recognition change — a slight lid movement or a delayed blink — as the meaning arrives, without playing the final emotion
```

注意：不要在线索出现的同一瞬间把结果表情摆出来。静止本身是表演，不是空镜。

### 8. 倾听中只在一个字上变化

适用：反应镜头、对面有人在说话。人物一直在听，只对某一个词作出一次反应。

```
a listening face with a steady eyeline and soft, irregular breath; on one off-screen word the eyes change and the breath catches, then the person tries to hide it and returns toward composure, still listening
```

注意：反应要短于那句台词的想象长度，并绑在一个具体的词上，不要对整段话持续表演情绪。

### 9. 几乎要发生又收回

适用：几乎要哭、几乎要笑、几乎要转头、几乎要开口。张力在“几乎”。

```
an impulse almost happens — the mouth nearly opens, or the head nearly turns, or the eyes nearly fill — then the movement is aborted mid-way and the body settles back, residual tension remaining
```

注意：只允许一个“几乎”。中途收回后不要再补第二次企图。

### 10. 情绪过后的残留脸

适用：高潮已经过去，摄影机留在脸上。不要再演情绪，演它留下的东西。

```
the peak has already passed; the face is not posing and not empty, only the residue remains — slightly wet or tired eyes, loosened jaw, irregular shallow breath, a gaze that has not yet decided where to go
```

注意：静态关键帧就可以从“过后”开始。运动提示不要再制造一次新的爆发。

### 11. 假笑下面的上半脸泄漏

适用：社交微笑、祝贺、掩饰轻蔑或难受。嘴在做对的事，眉或眼在做另一件事。

```
a polite mouth-only smile is held; the eyes and brows do not join it, and a brief inconsistent tightness appears in the upper face before the smile continues, slightly less convincing
```

注意：不要写成小丑般的假笑或单侧冷笑漫画。泄漏要短，微笑还在，只是不再完整。

### 12. 中性脸的少眨眼与一次泄漏

适用：人物把自己关掉、拼命不让脸上有东西，但没能维持到底。

```
the face is held almost blank, blink rate reduced, jaw quietly set; then a brief leak appears in one region and is immediately suppressed, the blankness returning with a little more tension than before
```

注意：空白期间眼睛仍要有思考，否则会变成美容空脸。泄漏一次即可。

## 5–8 秒时间结构

把一次面部事件写成有因果的时间，而不是一张表情的循环。

### 推荐节奏

可用这条因果链（不一定写进提示词，但写运动提示时要能对上）：

**触发 → 接收 / 认出 → 克制或改写 → 下一步或残留**

对应到面部动作的时间，用 FACS 里对单次动作的常见分法来控制分寸：

- **起始（onset）**：从几乎看不出，到变化刚被看见。宜慢、宜不规则。
- **停留（apex）**：最高点很短，常常不到一秒，不要在高峰上摆住。
- **消退（offset）**：比起始可以更慢，留下残留，不要弹回光滑空脸。

5–8 秒里，通常前 1–2 秒维持起始状态（让观众先看见克制），中间出现一次小变化，后段用于收回或残留。不要前半秒就到达表情高峰。

### 运动提示写法

静帧已经决定了构图、光、环境和起始脸；运动提示只写会发生的事。可用自然语言顺序，或粗略时间戳：

```
the locked-off camera remains still; the face holds composure, then a small irregular change arrives, then it decays, leaving residual tension; gentle breathing only, no other action
```

```
[00:00-00:02] composed stillness, shallow breath, steady eyeline. [00:02-00:05] one small facial change as the thought lands. [00:05-00:08] the change decays, residual tension remains, one delayed blink.
```

注意：

- 先确认这段顺序能在所选时长里自然发生；事件越简单越稳。
- 镜头用 locked-off，或沿用 `prompt-blocks.md` 里极慢的 irregular drift，不要再加推拉摇。
- 除这次面部事件和呼吸外，不要加走位、大幅度转头、说话、手部大动作。
- 若静帧里已经含有动势（运动模糊、已经摆满的表情），先改静帧，再转视频。

### 静帧与转视频的分工

- 静帧：完整环境、环境光、皮肤质感、视线方向、**起始脸**（克制、倾听、残留）。
- 转视频：一次面部事件的时间过程。
- 若要拍“过后的脸”，静帧可以直接是残留状态，运动提示只保留呼吸、泪膜微光或一次延迟眨眼。

## 禁用项

- **夸张表演 / 指示情绪（indicating）**：皱眉等于担心、瞪眼等于吃惊、撇嘴等于伤心。这是舞台尺度的路标，特写里会立刻假。
- **表演结果**：从第一帧就摆出这场戏结尾该有的表情，跳过接收、理解与克制。
- **美容空脸**：皮肤光滑、五官静止、眼睛无事可想。少做不是关掉思考。
- **emoji 脸**：对称的标准喜怒哀乐、示范式假笑、漫画皱眉。
- **单镜情绪蒙太奇**：同一 5–8 秒里从惊到怒再到哭。一镜只做一件事。
- **每句话都抬眉、每秒都眨眼、无意义转头**：特写里这些都会被放大成噪音。
- **把哭当作目标**：挤泪、下巴发抖、抽泣。要拍的是阻止自己哭的努力。
- **看镜头、头在特写里乱点**：视线轴被破坏，或脸移出焦点。
- **把科学微表情时长写进提示词**：`1/25 second micro-expression`、`flash the whole face with fear` 容易变成抽搐。
- **用情绪单词代替部位**：只写 `sad face`、`happy expression`、`angry look`。必须落到具体部位和一次变化。

## 来源与取用说明

下列来源都经过实际打开。本库是重新组织后的导演提示词架构，不是手册摘录。不把受版权保护的 FACS 动作单元全表或教材段落原文搬进词库；部位名称只用公共教育材料中已广泛出现的观察说法。

- Paul Ekman Group，[Types of Facial Expressions](https://www.paulekman.com/nonverbal-communication/types-of-facial-expressions/)：宏观 / 微 / 微弱表情的区分；假装与掩饰；微弱表情常只出现在一个区域，或出现在情绪刚起时。
- Paul Ekman Group，[Micro Expressions](https://www.paulekman.com/resources/micro-expressions/) 与 [Suppressed Emotions and the Discovery of Micro Expressions](https://www.paulekman.com/blog/suppressed-emotions-and-deception-the-discovery-of-micro-expressions/)：微表情是被压缩的整脸情绪，半秒或更短，可短至约 1/25 秒，是压抑或抑制后的泄漏。
- Paul Ekman Group，[Deception Detection](https://www.paulekman.com/deception/deception-detection/) 与 [Catching Liars](https://www.paulekman.com/blog/catching-liars/)：脸上常同时有想展示的和想藏住的两层信息；假笑往往缺少外眼角肌肉参与；热点只说明有什么不对劲，不是说谎证据。
- Paul Ekman Group，[Facial Action Coding System](https://www.paulekman.com/facial-action-coding-system/)：FACS 按看得见的肌肉动作描述面部，不先贴情绪标签。动作单元的完整编码规则以正式手册为准，本库不转录手册。
- Carnegie Mellon 公共 FACS 说明页：<https://www.cs.cmu.edu/afs/cs/project/face/www/facs.htm>；iMotions 教育导览：[Facial Action Coding System](https://imotions.com/blog/learning/research-fundamentals/facial-action-coding-system/)；University of Miami 百科条目（Prince, Martin, & Messinger）：<https://local.psy.miami.edu/faculty/dmessinger/c_c/rsrcs/rdgs/emot/FACSChapter_SAGEEncyclopedia.pdf>。取用其公共教育层面的观察词汇（内眉、压眉、上睑、面颊提起、压唇、下颌放松等）和强度从“痕迹级”到最大的概念，不照抄动作单元全表。
- Matsumoto & Ekman，Scholarpedia：[Facial expression analysis](http://www.scholarpedia.org/article/Facial_expression_analysis)：下半脸更易随意控制；自主与非自主表情走不同神经通路；FACS 可记录起始、高峰与消退；展示规则包括减弱、中性化、掩饰、夸大、假装等。
- Porter & ten Brinke（Dalhousie；[Psychological Science 摘要](https://pubmed.ncbi.nlm.nih.gov/18466413/) 与 [ScienceDaily 报道](https://www.sciencedaily.com/releases/2008/04/080422200952.htm)）：掩饰时更易出现不一致泄漏、眨眼可能增加；中性化时眨眼可能减少；完整微表情其实少见，且往往只出现在上半脸或下半脸；更常见的是比“微表情定义”更长的不一致流露。
- Tingley's Acting Studio，[The close-up: what changes when the camera gets in](https://tingleysacting.com/blog/craft-and-technique/the-close-up-what-changes-when-the-camera-gets-in/)：特写放大未被意识到的吞咽、眨眼节奏、下颌紧张；用具体思考代替指示情绪；呼吸、眨眼与有意的静止是特写基线。
- Roshan Taneja School of Acting，[How to Act With Your Eyes on Camera](https://www.roshantaneja.com/blog/facial-expressions-in-acting-how-to-act-with-your-eyes-on-camera)；ReplikActor，[In front of the camera](https://replikactor.es/en/acting-technique/acting-on-camera)：摄影机读的是想法；特写里一毫米的眉动都很大；少做不是关掉；固定视线轴；无控制的连眨在特写里像心虚。
- Alza Acting Studio，[Stop Forcing Emotion on Camera](https://alzaactingstudio.com/acting-tips-training/stop-forcing-emotion-on-camera-what-to-do-instead)：演欲望与克制，不演预定结果；情绪可以晚到，甚至不到；摄影机更在意哭前与“几乎破裂”。
- new-cinema / Pro Gear DB，[Hold for Reaction](https://new-cinema.com/en/glossary/filmmaking/hold-for-reaction/)：反应镜头要留下触发、认出、改写和下一步的时间，不是把脸冻在一个表情上。
- Literary Hub 所载布雷亚访谈：<https://lithub.com/robert-bresson-im-not-a-director-i-am-a-filmmaker/>；Hourigan 对《Notes on Cinematography》的转述：<https://www.robert-bresson.com/Words/Hourigan_Stills_1981.html>。把感情摆到脸上是戏剧；电影要的是不由自主的流露，不是故意无表情。“Production of emotion produced by a resistance to emotion.”
- Runway 官方，[Image to Video Prompting Guide](https://help.runwayml.com/hc/en-us/articles/48324313115155-Image-to-Video-Prompting-Guide)：转视频提示以运动和时间为主，不要复述画面里已有的东西；可用先后顺序或粗略时间戳；可用 locked-off、minimal subject motion 压住多余运动。

## 后续可补充

本文件可继续追加，不必改结构：

- 更多单一流露模式（欲望被收回、羞耻后的视线躲开再回来、愤怒转化为过长的礼貌等）。
- 与对白或呼吸声同步的面部提示（仍保持一镜一事）。
- 不同文化展示规则在具体场景里的用法。
- 某次出图或转视频后的效果备注：哪些词块稳定，哪些容易被模型做过头。

## 补充：身体先于脸，脸要有阻力（2026-12-01，来自洗手间案例 v2 复盘）

上一版三个面部特写只有“微笑出现 / 收回 / 唇微张”，观众看到的是同一张脸换表情。修正：

1. **流露要有触发和阻力**：每次面部事件写成“她想做 A（目标），但 B 冒出来（泄漏），她用一个身体动作去压（阻力）”。例：抿嘴想忍 → 笑还是冲出来 → 咬唇内侧想收，收不住。
2. **身体先于脸**：情绪先落在脚趾、手、呼吸、肩上，再到脸。可在面部镜之前插一个身体细节镜（脚趾蜷地砖、攥衣襟）。
3. **机位要跟着关系变**：同一场里多次看对方，每次换一个角度讲一种关系（忍不住 → 躲 → 不躲），不要同一机位只换表情。
4. **运镜放宽**：前文“镜头用 locked-off，不要再加推拉摇”只适用于残留脸和极细微流露；情绪峰值镜头可加**一个**慢推或移焦，配合面部事件的高点。
5. **静帧定格在转变中途**：例：caught mid-turn, lips pressed together but the corners already giving way。
6. 表演写法与身体事务词库见 `performance-direction.md`。
