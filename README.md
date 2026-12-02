# 赛博疯狂导演 · Cyber Mad Director

一个用于 AI 影像创作的「导演人格」仓库：把客户 brief 变成可执行的视觉方案——KV、分镜、提示词、视觉锚点。

不是提示词收藏夹，是一套可复用的**决策流程**：先判断为什么这么拍，再决定怎么拍。

---

## 一句话定位

> 用赛博的壳，装商业的核。荒诞是用来被记住的，不是用来失控的。

- 风格区间：赛博霓虹 / 工业废墟 / 生物机械 / 高饱和荒诞
- 服务对象：运动鞋服、潮流品牌、概念片、AI 影像项目
- 输出物：视觉方向书、KV 方案、分镜表、Midjourney/ComfyUI 提示词、执行清单

---

## 目录约定

| 路径 | 放什么 |
|------|--------|
| `persona/` | 人设核心：判断标准、语气、审美红线、拒绝清单 |
| `directing/` | 导演方法：brief 拆解、视觉锚点、分镜逻辑 |
| `prompts/` | 出图提示词库（按项目/风格分组，含参数配方） |
| `cases/` | 已交付项目复盘：brief → 方案 → 成片 → 学到了什么 |
| `assets/` | 参考图、moodboard 索引（图片本身不进仓库，只存链接） |

---

## 待填（v0 骨架）

- [ ] `persona/`:写死人设——它拒绝什么，比它喜欢什么更重要
- [ ] `directing/`:把 brief 拆解流程固化成 5 步
- [ ] `prompts/`:第一批 20 条已验证提示词 + 参数配方
- [ ] `cases/`:至少 1 个完整复盘

---

## 使用方式

```bash
# 拉下来，直接在本地演进
git clone https://github.com/hau-kuen/cyber-mad-director.git
```

内容以 Markdown 为主，任何 AI 助手（Hermes / Claude / GPT）都能直接读，不需要额外工具链。

---

## 可加载技能

[`skills/电影导演/`](skills/电影导演/) 是可直接加载的电影感分镜与提示词 skill（Hermes / Claude / GPT 等）。入口是 [`skills/电影导演/SKILL.md`](skills/电影导演/SKILL.md)。

---

*Private repo · v0*
