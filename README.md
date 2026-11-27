# 中文财经解释视频 Skills

四份可独立使用的 Codex Skills，基于小Lin说 B 站账号 2025-11-27 至 2026-11-27 的 11 条代表性投稿。样本覆盖商业调查、市场变化、政策解读、个人理财和访谈。每份 Skill 有 7 条与岗位对应的案例。

| Skill 页面 | 调用 | 主要交付 |
|---|---|---|
| [编导](skills/26-11-27-xiaolinshuo-finance-video-writing/README.md) | `$26-11-27-xiaolinshuo-finance-video-writing` | 开场、证据表、章节与口播 |
| [剪辑](skills/26-11-27-xiaolinshuo-finance-video-editing/README.md) | `$26-11-27-xiaolinshuo-finance-video-editing` | 锚点、入出点、剪辑表 |
| [动效](skills/26-11-27-xiaolinshuo-finance-video-motion/README.md) | `$26-11-27-xiaolinshuo-finance-video-motion` | 动效制作单和 Remotion MP4 |
| [运营](skills/26-11-27-xiaolinshuo-finance-video-publishing/README.md) | `$26-11-27-xiaolinshuo-finance-video-publishing` | 标题、封面、简介、复盘 |

## 交付预览

四张图使用同一个虚构连锁品牌，演示从选题到包装的交接。每份 Skill 的案例页附有可照做的文字样例。

| 编导选题封面 | 剪辑前后对照 |
|---|---|
| ![编导选题封面](skills/26-11-27-xiaolinshuo-finance-video-writing/assets/cover.png) | ![剪辑决策对照](skills/26-11-27-xiaolinshuo-finance-video-editing/assets/edit-comparison.png) |
| [编导案例与样例](skills/26-11-27-xiaolinshuo-finance-video-writing/references/samples.md) | [剪辑案例与样例](skills/26-11-27-xiaolinshuo-finance-video-editing/references/samples.md) |

| 动效 GIF | 运营包装对照 |
|---|---|
| ![图表逐步揭示动画](skills/26-11-27-xiaolinshuo-finance-video-motion/assets/chart-reveal.gif) | ![运营标题封面对照](skills/26-11-27-xiaolinshuo-finance-video-publishing/assets/title-cover-comparison.png) |
| [动效案例与样例](skills/26-11-27-xiaolinshuo-finance-video-motion/references/samples.md) | [运营案例与样例](skills/26-11-27-xiaolinshuo-finance-video-publishing/references/samples.md) |

动效页包含上游的七套主题、二十种道具画风、主版式与扩展版式，以及卡片墙、航线和网页证据的动效预览。 [浏览动效风格画册](skills/26-11-27-xiaolinshuo-finance-video-motion/README.md)

## 安装

1. 下载或克隆本仓库。
2. 将 `skills/` 下所需的整个 Skill 文件夹复制到目标项目的 `.agents/skills/`，保留内部目录结构。
3. 在 Codex 请求中使用上表的调用名，附上该页列出的输入。动效如需渲染 MP4，先按指南准备 Remotion 依赖。 [Remotion 渲染指南](skills/26-11-27-xiaolinshuo-finance-video-motion/references/remotion.md)

四份 Skill 的界面显示名使用 `26.11.27-小lin说-` 前缀。显式调用使用表中的 ASCII 标识。旧版用户可换用新版目录和调用名。

## 使用示例

> 使用 `$26-11-27-xiaolinshuo-finance-video-writing`，根据附件两份公告，为普通观众拟一段开场和三段主体提纲。请为每段标出证据 ID、画面任务及待核项。

四项可独立使用。组合时，编导先交付段落 ID、证据 ID 和画面任务，剪辑补入出点或口播锚点，动效以锚点制作画面，运营用成片段落核对标题和封面承诺。

## 目录索引

| 内容 | 入口 |
|---|---|
| 视频取样、证据范围与原片时点 | [案例与证据](EVIDENCE.md) |
| 11 条按整片时间线整理的样本 | [全片蒸馏样本](samples/README.md) |
| 提交案例、文档或 Skill 的步骤 | [贡献指南](CONTRIBUTING.md) |
| 发布条目和变更记录 | [变更记录](CHANGELOG.md) |
| 项目归属、素材和上游许可 | [许可与致谢](NOTICE.md) |
