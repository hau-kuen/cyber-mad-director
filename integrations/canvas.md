# 在 haukuen-CANVAS 中使用

[haukuen-CANVAS](https://github.com/hau-kuen/haukuen-CANVAS) 是本地无限画布，创作 Agent 可以一次选择最多 5 个 Skill 来指导当前任务。本仓库作为外部技能包被它调用，不默认把代码合并进 CANVAS。

CANVAS 的能力边界以它自己的文档为准。和本技能包直接有关的几点是：

- 用户 Skill 目前是单文件导入和编辑；未登录保存在浏览器本地，登录后按账号保存。
- 系统 Skill 可以带目录和附属 Markdown，Agent 用 `read_skill_file` 按相对路径读取。
- Skill 根内容和单个附属文件最多 20000 个 Unicode 字符。
- 图片、视频和生成配置节点可以写入相机、镜头、焦距和光圈，并自动组进提示词。
- 视频渠道可以走 RunningHub（工作流 ID + Key）或其他已配置的视频接口。
- Agent 默认可以关闭「自动提交生成」：先建节点和连线，经你确认后再生成。

## 推荐用法：用户 Skill（单文件）

1. 复制 [`integrations/canvas/SKILL.md`](canvas/SKILL.md) 的全部正文。
2. 在 CANVAS 的 Agent 输入框中导入为用户 Skill，名称保持 `cyber-mad-director`（或保留旧名 `电影导演` 兼容）。
3. 做商业摄影、KV、Lookbook、分镜或出片任务时，在输入框选中这个 Skill（可与其他 Skill 同时选，总数不超过 5 个）。
4. 让 Agent 按该 Skill 产出方案，并把每一帧/每一镜写成画布节点，而不是只在对话里给一段提示词。

这个精简版已经把三档裁剪、领域模式切换、安全区、提示词写法和画布落点写进单文件，严格控制在 CANVAS 的 20,000 个 Unicode 字符限制以内。

## 可选用法：系统 Skill（完整包）

若你有 CANVAS 系统 Skill 的管理权限，可以把 [`skills/master-director/`](../skills/master-director/) 与对应部门目录（`creative-director` / `art-director` / `photography-director` / `film-director` / `production-qa`）安装为系统 Skill，以便 Agent 按需读取附属文件。注意：

- `skills/film-director/examples/bathroom-lover-recognition-v2.md` 超过 20,000 个 Unicode 字符，不要作为附属文件导入。需要时在仓库里打开，或只导入 `examples/README.md`。
- 其余当前附属文件（含 `micro-expressions.md`）均在限制以内，可以按目录安装。
- 安装后不要再叠加 CANVAS 内置的默认创作路由来改写本技能包的方法。

## 建议的画布落点

- 角色参考：一张图片节点，后续各镜都连到它，不要每镜换一套身份。
- 每镜关键帧：独立的图片节点或生成配置节点。把该镜的 `camera.focal_length_mm` 写入节点摄像机，并打开摄像机提示词。
- 每镜图生视频：视频节点，起始帧连接对应关键帧，时长使用分镜里的秒数。
- 分镜说明和 JSON：文本节点，放在序列旁边，便于回改。
- 相邻镜头不要复制同一节点后只改几个词；景别和机位必须重新配置。

若当前 CANVAS 环境没有剪辑、调色或混音工具，Agent 应如实说明，并建议在外部完成同期声和成片，不要声称画布里已经生成最终合成文件。

## 暂不改 CANVAS 仓库

把本技能包写进 haukuen-CANVAS 的系统 Skill 目录、技能锁定文件或发行包，属于对 CANVAS 仓库的修改，需要你另外明确要求后再做。
