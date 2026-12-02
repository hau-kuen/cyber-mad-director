# 任务路由矩阵（Task Routing Matrix）

> 供 `Master Director` 判断任务类型、选择流程档位（L1 轻量 / L2 标准 / L3 完整）及确定调用的部门与输出 Schema。

---

## 1. 三档流程定义（核心原则：按需裁剪，不强走全流程）

| 档位 | 适用特征 | 调用部门 | 必出 Schema | 跳过环节 |
| :--- | :--- | :--- | :--- | :--- |
| **L1 轻量** | 单张/单组快速出图、单镜提示词改写、已有明确创意只需落地摄影与 Prompt | `Photography Director`（或 `Film Director`）→ `Production & Visual QA` | `image_prompt.json` 或 `video_prompt.json`（可选附轻量 `photography_plan.json`） | 跳过 `Creative Director`、完整 `Visual Bible`、不相关媒介部门 |
| **L2 标准** | Lookbook、主视觉 KV、产品静物系列、单支已有明确创意的短片/分镜 | `Art Director` → `Photography Director`（或 `Film Director`）→ `Production & Visual QA` | `creative_brief.json` → `visual_bible.json` → `art_direction.json` / `photography_plan.json`（或 `storyboard.json` + `shot_list.json`）→ Prompt JSON → `visual_qa.json` | 跳过完整 Campaign 策略比选，或跳过不涉及的静态/动态部门 |
| **L3 完整** | 新品上市全案 Campaign、品牌升级视觉体系、平面 KV + 视频 TVC 联动项目 | `Creative Director` → `Art Director` → `Photography Director` + `Film Director` → `Production & Visual QA` | 全链路按媒介分支生成，平面与视频共享同一份 `visual_bible.json` | 无（按交付清单精确启用分支） |

---

## 2. 六类典型业务场景路由表

| 场景编号 | 用户典型需求 | 默认档位 | 调用顺序 | 关键模式参数 |
| :--- | :--- | :---: | :--- | :--- |
| **S1 单图/单镜快出** | “给这双碳板跑鞋写 3 条城市夜跑广告图 Prompt（MJ v7）” | **L1** | `Photography Director` → `Production & QA` | `lighting_mode: commercial_mixed`，跳过剧本与策略 |
| **S2 产品商业静物 KV** | “给新款运动鞋/耳机/护肤品拍一组高质感棚拍主视觉 KV” | **L2** | `Art Director` → `Photography Director` → `Production & QA` | `lighting_mode: studio_controlled`，重点锁产品外观准确性 |
| **S3 鞋服 Lookbook / POP** | “为男装品牌做 2026 春夏 Lookbook（含订货会 KV 和终端 POP 版式）” | **L2** | `Art Director` → `Photography Director` → `Production & QA` | 输出版式安全区 + 服化道规范 + 多套 Look 一致性控制 |
| **S4 全案商业 Campaign** | “为一双旗舰竞速跑鞋策划上市广告 Campaign（主视觉 + 社交图 + 15s 预告）” | **L3** | `Creative Director` → `Art Director` → `Photography Director` + `Film Director` → `Production & QA` | 2–3 套创意概念先给用户拍板，再锁 `visual_bible.json` 双线展开 |
| **S5 品牌宣传片 / TVC** | “制作一支 30 秒运动品牌宣传片分镜与 Kling/Veo 生成方案” | **L2/L3** | (`Creative Director`) → `Art Director` → `Film Director` → `Production & QA` | `film_mode: commercial_tvc`（允许配乐与节奏快剪） |
| **S6 电影短片 / 剧情短剧** | “拍一场 45 秒室内情绪对手戏分镜，王家卫风格、自然光” | **L2** | `Film Director` → `Production & QA` | `film_mode: narrative_cinema`（保留原环境光、同期声、微表情红线） |

---

## 3. 路由判定规则（Master Director 执行检查）

1. **绝不给纯平面摄影强塞视频流程**：只要用户没有要求动态/视频/分镜，就**不调用** `Film Director`，不输出 `storyboard.json` 和 `video_prompt.json`。
2. **绝不给已有明确 Brief 的快单强塞 3 套战略提案**：用户已经明确说“就要冷色调雨夜水泥地俯拍跑鞋”，直接走 L1/L2 落摄影与美术执行，不反过来长篇大论讲品牌战略。
3. **跨媒介必须共享 `visual_bible.json`**：一旦项目同时包含平面 KV 和视频片（如 S4），必须先由 `Art Director` 锁死一份 `visual_bible.json`，再由 `Photography Director` 和 `Film Director` 共同消费，杜绝画面与短片像两个品牌。
4. **只要产出了真实图片或视频帧，必须进入 Visual QA**：Prompt 写完不等于交付完成；拿到生成结果后进入 `Production & Visual QA` 跑七维审核（最多 3 轮定向返工）。
