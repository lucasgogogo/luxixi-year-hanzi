# 我的年度汉字

讲一件今年忘不了的小事，让 AI 选一个汉字，把你记得的那个瞬间画成笔画，再用三行小字写下你的感受。

## 直接复制提示词，免安装

[打开纯文字版](./prompt.txt) · [全选复制提示词](https://raw.githubusercontent.com/lucasgogogo/luxixi-year-hanzi/refs/heads/main/prompt.txt) · [下载深红空白底图](https://github.com/lucasgogogo/luxixi-year-hanzi/releases/latest/download/frame.png)

把提示词全文发到能画图的 AI 对话里。想用同款版式，就把空白底图一起发。没有底图也能画，字体和位置可能略有变化。

## 安装技能，使用固定底版

[下载最新技能包](https://github.com/lucasgogogo/luxixi-year-hanzi/releases/latest/download/luxixi-year-hanzi.zip) · [查看发行说明](https://github.com/lucasgogogo/luxixi-year-hanzi/releases/latest) · [腾讯官方安装说明](https://www.codebuddy.cn/docs/workbuddy/From-Beginner-to-Expert-Guide/Function-Description/Skills-Market)

安装过旧版的队友，请更新整个技能包。底图和排版程序要配套使用。安装包里也有免安装版 `prompt.txt` 和同一张空白底图 `assets/frame.png`。

如果需要手动解压，请把压缩包里的全部文件放进同一个 `luxixi-year-hanzi` 文件夹，打开文件夹就能看到 `SKILL.md`。

如果你的 AI 支持从仓库安装技能，可直接发这段话。

> 请从 https://github.com/lucasgogogo/luxixi-year-hanzi 的主分支安装或更新「我的年度汉字」技能。保留完整目录，检查技能说明、底版、字体和排版程序是否齐全。

装好后新开一个对话，发这六个字。

> 我的年度汉字

## 接下来怎么说

AI 会问你「一想到2026年，你脑子里最先浮现的是哪件事？大事小事都行。」

你可以直接说。聊到一个让你难忘的瞬间，讲讲它对你意味着什么。最多问三次，聊够了也可以随时说「可以画了」。聊完就开始画，不用再确认选字和排版。

### 固定底版的哪些地方会变

小号的年度字、中间的藏字画、下面三行自己的话。人物的动作或物件的轮廓会直接构成大字的笔画。其余部分沿用同一张深胭脂红底版，连灯笼、花枝和最后一行署名的位置都一样。

### 技能版出图需要什么

AI 要能画图并执行本地脚本。排版程序使用 Python 3.8 或更高版本，以及 Chrome、Edge 或 Chromium，无需额外安装字体或第三方库。插画用方图，排版程序把它放进 948 × 1659 像素的竖版海报。排版在本地完成。

如果客户端弹出系统权限或费用提示，按客户端要求操作。无法自动启动浏览器时，技能可交付一个离线网页，打开后点「保存图片」。只支持文字的 AI 可以给出选字、三行小结和单字绘图提示词。

字库由 [Noto Serif SC](https://github.com/google/fonts/tree/main/ofl/notoserifsc) 提取常用字制成，随包附[字体许可](assets/OFL.txt)。生僻字使用本机可用的中文字体。

Skill 由撸西西AI私教开发
