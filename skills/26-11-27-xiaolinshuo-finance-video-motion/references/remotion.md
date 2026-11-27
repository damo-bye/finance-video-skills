# Remotion 渲染指南

使用 howoneai 的 MIT 许可上游引擎，通过套件内脚本接入。上游固定在提交 `36b89c3cc4cfa3cabc96be4ec30685f731d2dc74`。项目在准备时保留上游许可。 [上游源码与许可](https://github.com/howoneai/xiaolin-explainer-packaging/tree/36b89c3cc4cfa3cabc96be4ec30685f731d2dc74)

准备 Python 3、Node.js / npm、可写工程目录和 Chrome 或 Remotion 自带浏览器。首次获取引擎和安装依赖需要联网。验收 MP4 时使用 FFmpeg 和 ffprobe。

从已安装的 Skill 目录执行。PowerShell 可用 `npm.cmd`。

```text
python scripts/remotion_project.py prepare --project ./motion-project
npm --prefix ./motion-project install
python scripts/remotion_project.py render --project ./motion-project --output ./motion.mp4
```

准备脚本会拉取固定提交。已有该提交的检出目录或解压目录时，加 `--upstream <目录>` 可重复使用本机副本。工程内的 `upstream-references/` 包含上游风格、版式、画法、分镜 API 和素材说明。`upstream-examples/` 包含版式画册、跨题材主题示例、道具画风配置及素材。需要复现上游完整演示，例如带占位口播、配乐和音效的流程，先按上游入口准备媒体，再用它的渲染和混音命令。 [固定版本 ZIP](https://github.com/howoneai/xiaolin-explainer-packaging/archive/36b89c3cc4cfa3cabc96be4ec30685f731d2dc74.zip) · [上游完整用法](https://github.com/howoneai/xiaolin-explainer-packaging/tree/36b89c3cc4cfa3cabc96be4ec30685f731d2dc74#不用-agent直接用引擎)

系统已有 Chrome 时可用 `--browser <chrome-executable>`。渲染目录需要允许启动浏览器子进程。脚本按上游主合成输出 1920×1080、24 fps、H.264 无声视频，适合送入剪辑时间线。带声版本需要有授权的人声或配乐并在剪辑端合成。遇到其它画幅、透明通道等需求，先确认目标格式。

优设标题黑由使用者自行准备。现有演示以引擎自带字体回退完成渲染，缺少优设标题黑时浏览器可能记录该字体的 404。

## 替换演示内容

1. 新工程附带一条 6 秒对比卡。用用户实际段落 ID、时长和口播替换 `timeline.json`；用 `scenes.py` 写图形、触发时间与终态。按当前项目测得的时间定位锚点。
2. 对比用 `vs6`，趋势用 `line6`，事件顺序用 `timeline6`，股权或资金用 `graph6`，条款用 `docpage`。需要其参数时，只查对应条目。 [上游版式参数](https://github.com/howoneai/xiaolin-explainer-packaging/blob/36b89c3cc4cfa3cabc96be4ec30685f731d2dc74/xiaolin-explainer-packaging/references/layouts.md)
3. 在 `project.json` 设主题与实际制作署名。准备公开演示时使用演示数据和自有或有权使用的素材。口播出镜片段应由用户提供，按上游格式配置；示例是纯图形段。
4. 渲染后执行 `ffprobe` 检查片长、帧率及分辨率，用 `ffmpeg -v error -i motion.mp4 -f null -` 解码。检查片头、首次揭示、终态的可读性和实际停留。

需要时间线字段、字幕或画中画时，按上游格式配置。 [上游分镜接口](https://github.com/howoneai/xiaolin-explainer-packaging/blob/36b89c3cc4cfa3cabc96be4ec30685f731d2dc74/xiaolin-explainer-packaging/references/storyboard-api.md)
