# 26.11.27-小lin说-动效

`$26-11-27-xiaolinshuo-finance-video-motion` · Codex Skill

## 定位

把关系、数字、时间和文件变成可交给剪辑或动画师的画面规格。定义初始状态、逐步变化和终态留屏。

## 适用场景

| 场景 | 用法 |
|---|---|
| 关系图与时间轴 | 标记关系含义、日期及状态变化。 |
| 对比图与计算 | 按口播揭示比较对象、单位和公式变量。 |
| 文件证据卡 | 先显示文件身份，再高亮条款并保留必要语境。 |

## 输入

带段落 ID 的口播、已核实数据或文件、画幅、字幕安全区。

## 输出

带状态、锚点、留屏终态和交付规格的动效制作单。需要实际视频时，按 [Remotion 渲染指南](references/remotion.md) 建工程并交付 MP4。

## 安装与调用

将整个 `26-11-27-xiaolinshuo-finance-video-motion/` 文件夹复制到 Codex 项目的 `.agents/skills/`，在请求中用 `$26-11-27-xiaolinshuo-finance-video-motion` 调用。样本和预览随目录一起复制。

## 使用示例

```text
用 $26-11-27-xiaolinshuo-finance-video-motion，为 S01 写一张 16:9 动效制作单。
口播：门店从 100 家增到 120 家，同期营收从 1.0 亿元降到 0.9 亿元。
E01 是门店数，E02 是营业收入。按点名顺序揭示数据并给出终态。
```

| 状态 | 触发锚点 | 画面变化 |
|---|---|---|
| 初始 | 段落开始 | 显示两组指标名称和上期、本期标签 |
| 门店 | 「门店从……增到……」 | 按顺序揭示 100 家与 120 家 |
| 营收 | 「同期营收从……降到……」 | 按顺序揭示 1.0 亿元与 0.9 亿元 |
| 终态 | 解释下一句之前 | 停留四个数字、期间和各自单位 |

剪辑可按目标画幅、帧率和字幕安全区把制作单带入工程。

要复现仓库中的可播放样片，按渲染指南执行准备、安装和渲染三步。示例制作单使用口播锚点，随附样片使用模板里的固定时间。 [Remotion 渲染指南](references/remotion.md)

## 效果预览

下面的对比卡由上游 Remotion 引擎渲染。门店数和营收按时间分步出现，末段保留两期数字和各自单位。 [播放 6 秒 MP4](assets/remotion-demo.mp4)

![Remotion 对比卡终态，门店和营收各显示两期数据](assets/remotion-demo.png)

![分组揭示两期门店数和营业收入的 GIF](assets/chart-reveal.gif)

门店数和营业收入分组展示，按口播放出数值。终态停留供读图。图中为虚构案例。

## 能力边界与交接

制作单可独立交付。随附 Remotion 流程输出 1920×1080、24 fps 的 H.264 无声 MP4，依赖 Python、Node.js、固定版上游引擎和可启动的浏览器。

接收剪辑的口播锚点与字幕安全区。交回制作单和经检查的视频文件，注明关键状态及终态时段。

## 文件与来源

| 路径 | 内容 |
|---|---|
| [SKILL.md](SKILL.md) | 操作步骤、判断规则与验收 |
| [references/samples.md](references/samples.md) | 7 条岗位案例、视频时点和交付例 |
| [references/remotion.md](references/remotion.md) | 上游固定版本、初始化和渲染命令 |
| [scripts/remotion_project.py](scripts/remotion_project.py) | 创建工程和渲染 MP4 |
| [templates/scenes.py](templates/scenes.py) | 用上游对比组件编排的示例 |
| [assets/chart-reveal.gif](assets/chart-reveal.gif) | 本页原创预览 |

案例源自小Lin说 B 站公开投稿，逐条带原片定位。 [案例与证据](../../EVIDENCE.md) · [许可与致谢](../../NOTICE.md) · [返回项目总览](../../README.md)
