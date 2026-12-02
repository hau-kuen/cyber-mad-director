# 模块化提示词块

写静态关键帧和 image-to-video 提示词时，按需拼接，不要改到失去原意。后续新模块用同样格式：块名、适用、英文原文、使用注意。

写法总则见 `lens-language.md`：写镜头不要写空话，禁止堆 cinematic / 8K / 电影感；每镜必须写清相机、焦段、光线和节拍。

## 环境光锁定

适用：几乎每镜都加，除非用户明确要求例外。

```
realistic available light only from existing fixtures, no studio lighting, uneven illumination, soft film grain
```

注意：不要再叠加 softbox、rim light、beauty dish、cinematic three-point lighting。

## 皮肤质感

适用：有皮肤可见的镜头，尤其是面部和超近特写。

```
realistic skin texture with visible pores and natural imperfections, slight sheen of sweat, not smooth
```

注意：不要写 porcelain skin、airbrushed、beauty retouch。

## 呼吸与微动

适用：image-to-video 的运动提示；静态关键帧可只保留轻微存在感，不要写成动作指令。

```
gentle breathing movement, chest rising and falling subtly, irregular slow camera drift
```

注意：单镜只保留这一种主运动，或再加一个极简单的动作（如眨眼、手微移），不要堆叠走位、转头、大幅度运镜。

## 面部微表演锁定

适用：面部特写、超近特写，或中景里脸仍然可读的时候。详细部位词块和流露模式见 `micro-expressions.md`，本块只提供默认的克制基线；选定具体模式后，用该模式替换或接在本块后面，不要同时堆多个面部事件。

```
a still, thinking face with active eyes and no posed expression, held composure, emotion present only as a small irregular leak rather than a performed feeling
```

注意：不要再叠加 sad face、happy expression、angry look，或任何已经摆满的高潮表情。静帧写起始的克制，5–8 秒运动提示只写一次来自 `micro-expressions.md` 的面部事件。


---

以下模块来自 `../examples/bathroom-lover-recognition-v2.md` 复盘（2026-12-01）。上一版的问题：七镜全正面、平视、居中、静止，三张脸同构图，情绪写成形容词。表演写法另见 `performance-direction.md`。

## 机位词汇（Camera position）

适用：每一张关键帧的第一句。景别只是结果，先写相机在哪。

```
shot from {position: through the gap between X and Y / behind his right shoulder / from the floor tiles / from the back corner / in profile from the side}, camera at {height: 10cm floor level / hip height 90cm / her eye level / his eye height 172cm}, {angle: low angle looking up 20 degrees / eye level / 15 degrees above her eye line}, about {distance} from her, {focal}mm lens at f/{stop}, {perspective consequence: compressed background / converging floor-tile lines / near-far depth}
```

常用机位清单：
- 门缝/隔板缝前景偷看感（但不是窥视裁切）：through the narrow gap between the partition and the door frame, the out-of-focus edge filling one third of the frame
- 贴地低位：camera lying on the floor, lens 10cm above the tiles, looking level along the floor
- 侧面：in near profile from the side, facing frame left with wide lead room
- 过肩反打（对方不露脸）：from behind his right shoulder at his eye height, his out-of-focus shoulder filling the left quarter, no face
- 反向全景：from the back corner, looking past her shoulder toward the bright doorway
- 仰拍超特：slightly below her chin looking up 20 degrees
- 高位特写：15 degrees above her eye line, off-axis
- 反射：in the mirror / window / metal door surface, only if the set really has it

焦段分工：28–35mm 空间与距离；40mm 手持主观；85–100mm 情绪特写与压缩背景；100mm 微距细节。

注意：相邻两镜不得同时同机位、同景别、同焦段；三个情绪特写要用三个不同角度。

## 构图卡位（Composition）

```
she sits in the {left/right} third, facing frame {left/right} with lead room, the top of her head nearly touches the top edge with no empty headroom, the frame bottom cuts at {mid-thigh / just below the collarbones / the chin}
```

注意：中景卡大腿中段或腰上，不卡膝和关节；特写下缘卡锁骨或衣领，不让胸口占半个画面；避免居中对称正面。

## 视线（Eyeline）

```
eyeline locked on {the man in the doorway}, off-frame {left}, not looking into the lens
```

注意：先定轴线；非主观镜头里她看向画面同一侧。正面机位里写 `just beside the lens` 等于看镜头，不要用。

## 动机光（Motivated light）

```
{warm wall fixture high on the back wall giving soft top light}, {cooler brighter spill through the doorway from the frame-left side}, uneven falloff, real shadows under brow and chin
```

注意：写清哪束光落在哪半边脸、什么时候变化（例：转向门口时脸进入冷光）。光的变化本身可以是情绪动作。

## 关键帧模板（Keyframe）

```
[SHOT] {shot size}, {aspect} frame.
[CAMERA] (机位词汇)
[COMPOSITION] (构图卡位), sharp focus on {…}.
[FOREGROUND] {real set object} out of focus, occupying {portion}.
[ACTOR] caught mid-{turn/step/gesture}: {physical business as verbs}; her face mid-transition: {what shows} while {what she hides}; (视线)
[LIGHT] (动机光)
[CHARACTER LOCK] [TEXTURE LOCK] [AVOID]
```

## I2V 节拍模板（Image-to-video beats）

适用：替代旧的“呼吸与微动”作为默认运动提示。旧块只在“情绪过后的残留”镜头里单独使用。

```
{ONE camera move, verb first, with speed}. Start exactly from the provided frame. One continuous shot, no cuts.
0–2s: {action verb + body part}, {eyeline}.
2–4s: {action verb + body part}, {what she almost does / hides}.
4–6s: {follow-through: the action completes and settles}.
Keeps moving: {hair, fabric, breath, light flicker, shadow}.
Keep unchanged: face and identity, hair, wardrobe, set layout, light direction.
Must not: look into the lens, broad posed grin, pose, speak, warp face or hands, change outfit, add people, cut.
```

注意：4 秒 = 一个动作 + 一个运镜；6–8 秒 = 动作、反应、落幅三拍，不超过三拍。运镜动词放第一句（slow push-in / lateral slide / rack focus / handheld breathing / locked-off）。简单 = 一镜一个运镜，不是零运镜。

## 反模式清单（Anti-patterns）

- 所有镜头从同一张参考图的机位裁切或外扩。
- 全片正面、平视、居中、静止；背景是一面平行于镜头的墙。
- 连续两镜同景别同角度（跳切感）；三个情绪特写同构图只换表情。
- 情绪写成形容词（joyful / shy / desire / seductive）。
- 静帧是表情高峰，I2V 只写 `gentle breathing, slight drift`。
- 没有前景、没有光源变化、没有对方存在的痕迹（影子、门口光、肩膀）。
- 视线贴镜头，观众被迫站在“被摆拍”的位置。
- 特写构图让胸口占下半画面，读成内衣大片。
- 动作没完成就切，没有落幅。
- 角色锁定块太长，挤掉机位与表演。
