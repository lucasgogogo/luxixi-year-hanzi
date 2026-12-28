# 我的年度汉字

## 直接复制提示词，免安装

[打开纯文字版](./prompt.txt) · [只看提示词，方便全选复制](https://raw.githubusercontent.com/lucasgogogo/luxixi-year-hanzi/refs/heads/main/prompt.txt)

把全文复制到能画图的 AI 对话里。想用手里的空白底图，可以和提示词一起发。没有底图也能画。纯文字版由 AI 排版，字体和位置可能略有变化。

用语音或打字说一件今年忘不了的事。AI 最多问三次。说完了，随时回一句「可以画了」。人物的动作或物件的轮廓会成为汉字的笔画，下面三行小字写下你的经历、记得的瞬间和当时的感受。

## 安装技能，使用固定底版

想让每张海报的题头、装饰、三行小结和署名位置固定，可以让支持安装技能的 AI 从本仓库安装或更新。复制下面这段话即可。

> 请从 https://github.com/lucasgogogo/luxixi-year-hanzi 的主分支安装或更新「我的年度汉字」技能。请保留完整目录，包括 SKILL.md、assets、scripts 和 agents。装好后检查底版、字体和排版程序是否都在。

装好后新开一个对话，发这六个字。

> 我的年度汉字

AI 会问你「一想到2026年，你脑子里最先浮现的是哪件事？大事小事都行。」

你可以直接说。聊到一个让你难忘的瞬间，讲讲它对你意味着什么。最多问三次，聊够了也可以随时说「可以画了」。聊完就开始画，不用再确认选字和排版。

[旧版安装包 v1.1.0](https://github.com/lucasgogogo/luxixi-year-hanzi/releases/download/v1.1.0/luxixi-year-hanzi.zip) · [发行说明](https://github.com/lucasgogogo/luxixi-year-hanzi/releases/tag/v1.1.0) · [腾讯官方安装说明](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market)

这个旧包不含本次新增的构图要求和对应检查。想用这两项改进，请用上面的纯文字版，或从主分支安装技能。

### 固定底版的哪些地方会变

小号的年度字、中间藏进故事的大字、下面三行自己的话。其余部分沿用同一张深胭脂红底版，连灯笼、花枝和最后一行署名的位置都一样。

### 技能版出图需要什么

AI 要能画图并执行本地脚本。排版程序使用 Python 3.8 或更高版本，以及 Chrome、Edge 或 Chromium，无需额外安装字体或第三方库。插画用方图，排版程序把它放进 948 × 1659 像素的竖版海报。排版在本地完成。

如果客户端弹出系统权限或费用提示，按客户端要求操作。无法自动启动浏览器时，技能可交付一个离线网页，打开后点「保存图片」。只支持文字的 AI 可以给出选字、三行小结和单字绘图提示词。

字库由 [Noto Serif SC](https://github.com/google/fonts/tree/main/ofl/notoserifsc) 提取常用字制成，随包附[字体许可](assets/OFL.txt)。生僻字使用本机可用的中文字体。

Skill 由撸西西AI私教开发
