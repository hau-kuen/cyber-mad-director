# 给其他 Agent 的输出约定

当你作为可被调用的导演技能被加载时，除了中文分镜和英文提示词，还要同时给出一份结构化 JSON，方便 ComfyUI、RunningHub 或 haukuen-CANVAS 的节点消费。

若当前工作区包含本仓库根目录，JSON 必须能通过 `schemas/shot-sequence.schema.json` 校验。若只加载了本技能目录、没有仓库根目录，仍使用下面的字段，不要另起一套键名。

## 必填

- 序列：`title`、`character.identity_lock`、`shots`
- 每一镜：`id`、`purpose`、`shot_size`、`duration_seconds`、`camera.focal_length_mm`、`keyframe_prompt`、`i2v_prompt`

## 强烈建议同时给出

- 序列：`style`、`color_direction`、`aspect_ratio`、`character.wardrobe`、`character.reference_images`、`audio`
- 每一镜：`camera.position` / `height` / `angle` / `distance` / `movement`、`light`、`performance`、`micro_expression`、`eyeline`、`negative_prompt`、`audio_cues`

## 音频默认值

- `audio.sync` 为 `true`
- `audio.score` 为 `false`
- `audio.designed_sex_vocals` 为 `false`

## 不要做的事

- 不要用空的「电影感」描述代替上述字段。
- 不要输出无法被下游解析的伪 JSON。
- 不要在 JSON 里写入 API Key、未经验证的工作流 ID，或把媒体文件编码进仓库。
