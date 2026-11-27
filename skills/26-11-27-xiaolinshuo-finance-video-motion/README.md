# 26.11.27-小lin说-动效

`$26-11-27-xiaolinshuo-finance-video-motion` · Codex Skill

## 定位

把关系、数字、时间和文件变成动效制作单，并通过 howoneai 的 `xiaolin-explainer-packaging` Remotion 引擎渲染。准备脚本获取固定版本的引擎，随工程提供原版参考和示例。

![同一组讲解分镜在剪纸、报刊、终端、纸币、档案、粉笔、像素七套主题下的样子](assets/upstream/styles7.jpg)

同一组 AI、城市和医疗分镜对照七套主题。选题照片、道具和图表内容按本期素材单独配置。 [上游项目](https://github.com/howoneai/xiaolin-explainer-packaging) · [预览素材许可](assets/upstream/LICENSE.txt)

## 适用场景

| 场景 | 用法 |
|---|---|
| 关系图与时间轴 | 标记关系含义、日期及状态变化。 |
| 对比图与计算 | 按口播揭示比较对象、单位和公式变量。 |
| 文件证据卡 | 先显示文件身份，再高亮条款并保留必要语境。 |
| 口播讲解包装 | 用时间线对齐字幕、动效触发、镜头与转场。出镜片段由用户提供，可按上游配置全屏或画中画。 |

| 上游模块 | 接入内容 |
|---|---|
| 主版式 | 片名和章节卡、巨型数字、卡片墙、白卡图表、文件高亮、网页截图、实体卡、公式与计算器 |
| 扩展版式 | 折线图、时间轴、饼图和环形图、流程图、树状拆解、世界地图、左右对比、关系图 |
| 选题包装 | 照片背景、道具动画、象形图、主题切换、20 种道具画风 |
| 时间与镜头 | 按口播锚点揭示，安排镜头跟随、场景过渡、字幕和画中画 |
| 上游完整制作 | 真实素材准备、关键帧审片、分段视频渲染、音效与混音属于上游工作流。当前快速脚本输出无声 MP4。 |

## 输入

带段落 ID 的口播、已核实数据或文件、画幅、字幕安全区。

## 输出

带状态、锚点、留屏终态和交付规格的动效制作单。需要实际视频时，按 [Remotion 渲染指南](references/remotion.md) 建工程并交付 MP4。

## 安装与调用

将整个 `26-11-27-xiaolinshuo-finance-video-motion/` 文件夹复制到 Codex 项目的 `.agents/skills/`，在请求中用 `$26-11-27-xiaolinshuo-finance-video-motion` 调用。样本和预览随目录一起复制。

制作单可以直接在对话中交付。要渲染视频，进入 Skill 目录执行下面三步。首次准备需要联网下载上游引擎并安装 npm 依赖。Windows PowerShell 可用 `npm.cmd`。

```text
python scripts/remotion_project.py prepare --project ./motion-project
npm --prefix ./motion-project install
python scripts/remotion_project.py render --project ./motion-project --output ./motion.mp4
```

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

### 主版式和卡片墙

![上游九种主版式](assets/upstream/layouts.jpg)

![卡片墙动效，镜头跟到当前项，其余卡片压暗](assets/upstream/demo_wall.gif)

卡片墙适合依次讲几个同等级原因。主持人读到哪一项，画面就跟到哪一项。

### 扩展版式和地图

![八种扩展版式，从折线、时间轴到对比和关系图](assets/upstream/layouts7.jpg)

![世界地图动效，航线画出后有圆点沿线移动](assets/upstream/demo_map.gif)

时间轴呈现先后，关系图解释持股或资金关系。地图用于航线和地点示意，涉及正式地图使用场景时采用符合要求的素材。

### 七套整体主题

在工程的 `project.json` 中用 `theme` 选择。开头的风格预览图使用同一组分镜对照各主题。

| 主题 | 画风 | 适合的内容 |
|---|---|---|
| `finance` | 剪纸印刷 | 拆账、商业机制 |
| `press` | 报刊纸本 | 历史回顾、社会议题 |
| `terminal` | 复古终端 | 技术和系统运转 |
| `banknote` | 纸币雕版 | 货币、金融、正式叙事 |
| `casefile` | 档案证据墙 | 调查、事件复盘 |
| `chalk` | 黑板粉笔 | 原理、计算、教学 |
| `pixelgame` | 像素关卡 | 游戏、闯关叙事 |

### 按选题定制画法

![咖啡主题的版式骨架与加上照片和专题道具后的对比](https://raw.githubusercontent.com/howoneai/xiaolin-explainer-packaging/36b89c3cc4cfa3cabc96be4ec30685f731d2dc74/docs/treat_before_after.jpg)

![咖啡和 OpenClaw 两个选题的九种画法](https://raw.githubusercontent.com/howoneai/xiaolin-explainer-packaging/36b89c3cc4cfa3cabc96be4ec30685f731d2dc74/docs/treat_grid.jpg)

![收件箱动效，龙虾道具把邮件逐封投入垃圾桶](https://raw.githubusercontent.com/howoneai/xiaolin-explainer-packaging/36b89c3cc4cfa3cabc96be4ec30685f731d2dc74/docs/demo_inbox.gif)

让道具承担叙事。例如把咖啡杯与成本份额联系起来，或用货轮的位置讲产地到消费地的路径。选题相关照片按原始许可署名。 [上游示例素材署名](https://github.com/howoneai/xiaolin-explainer-packaging/blob/36b89c3cc4cfa3cabc96be4ec30685f731d2dc74/xiaolin-explainer-packaging/templates/demo_assets/CREDITS.md)

### 二十种道具画风

![同一套咖啡豆与货轮道具的二十种画风小样](assets/upstream/prop_styles.jpg)

用 `prop_look` 选择当期道具画风。画册覆盖贴纸、层叠剪纸、粉笔、复古广告、软胶、孔版印刷、扁平插画、线条色块、波普、黏土、实物棚拍、水彩、报纸版画、木刻、水墨、撕纸、白线稿、工业剖面、霓虹和像素。工程中的 `upstream-examples/prop_styles.json` 记录样图、提示词后缀和适用背景。

### 网页证据和真实素材

![上游 OpenClaw 样片中的蓝图主题、数字和网页证据](https://raw.githubusercontent.com/howoneai/xiaolin-explainer-packaging/36b89c3cc4cfa3cabc96be4ec30685f731d2dc74/docs/openclaw_blueprint.jpg)

![网页证据动效，跟着台词高亮关键词并移动到当前句](https://raw.githubusercontent.com/howoneai/xiaolin-explainer-packaging/36b89c3cc4cfa3cabc96be4ec30685f731d2dc74/docs/demo_webshot.gif)

原文可先显示出处，再随台词高亮相关句。新闻截图等混合素材的预览来自上游页面。 [真实素材说明](https://github.com/howoneai/xiaolin-explainer-packaging/tree/36b89c3cc4cfa3cabc96be4ec30685f731d2dc74#真实素材)

### 本 Skill 的可复现样片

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
| [assets/upstream/LICENSE.txt](assets/upstream/LICENSE.txt) | 本地上游画册的许可 |

案例源自小Lin说 B 站公开投稿，逐条带原片定位。 [案例与证据](../../EVIDENCE.md) · [许可与致谢](../../NOTICE.md) · [返回项目总览](../../README.md)
