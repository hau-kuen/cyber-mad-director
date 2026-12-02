# 镜头语言与提示词写法

写提示词时先读本文件。这里整理的是「怎么把一场戏写成模型听得懂的拍摄指令」，不是又一套风格库。来源是 2026-12 对照 X 上较细的 Grok Imagine / AI 视频提示词实践，以及本 skill 洗手间案例 v1 的复盘。

## 原则：写镜头，不要写空话

禁止在提示词里堆这些空词：`cinematic`、`stunning`、`8K`、`4K`、`masterpiece`、`ultra realistic`、`超写实`、`电影感`、`唯美光影`、`大师杰作`。它们不但没有机位信息，还容易把画面推向塑料感。

每一镜写完必须能回答四件事：

1. 相机在哪（位置、高度、角度、距离）
2. 什么焦段，透视因此变成什么样
3. 光从哪来，落在谁的哪一面
4. 第几秒发生什么（转视频时）

先查到技法的准确英文叫法，再让模型执行。词典保证不了成片，但能把“电影感”变成具体拍摄要求。

## 长提示词结构

全片共用一段短的全局锁定，然后逐镜写，不要把锁定块写到挤掉机位和表演。

1. **全局锁定**（全片只写一次，后面每镜引用）：角色身份与服装、场景与色彩方向、必须保持不变的东西、必须禁止的东西。
2. **关键帧**：按 `prompt-blocks.md` 的关键帧模板，第一句写相机。演员用动词和阻力，不用情绪形容词。
3. **转视频**：按 I2V 节拍模板。一个运镜动词放第一句；按秒写出动作；写清 Keep unchanged 和 Must not。

对照自查：删掉所有空形容词之后，上面四件事如果缺一项，就还没写完。

## 需要准确技法名时查阅

打开对应网站查叫法、看演示或复制运镜词，不要凭记忆生造术语：

- [GrokFilm](https://grokfilm.app/)：专为 Grok Imagine 整理的镜头、灯光、剪辑术语索引，可按难度和氛围筛选。
- [Melies cinematic techniques](https://melies.co/cinematic-techniques)：技法带视频演示，并附可抄的 Prompt。
- [AI Camera Movements](https://aicameramovements.com/)：推拉摇移等运镜词，带动态预览。
- [SHOT.CAFE](https://shot.cafe/)：电影截图搜索库，用来找构图和光的参考，不要拿来当机位裁切源。
- [FILMGRAB](https://film-grab.com/)：名作全套剧照，用来统一构图和冷暖。
- [Eyecandy](https://eyecannndy.com/)：拍摄手法动图字典，用来核对工业级英文术语。

整理来源（X）：[陈发财谈 GrokFilm](https://x.com/Chenfacai0/status/2122259379088957571)，[Eric 的六个参考站](https://x.com/Eric_aifilms/status/2117545960062824583)，[Cara 讲去 AI 味](https://x.com/caravfxaigc/status/2119764295370072112)，[jle 的镜头四件套](https://x.com/jle1030071/status/2119598841859305853)，[澜森的结构化长提示词](https://x.com/lansenai/status/2125047444488786008)。
