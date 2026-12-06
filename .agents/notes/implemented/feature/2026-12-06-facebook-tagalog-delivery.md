# Agent Note: Facebook 专页投放与他加禄语（Taglish）短剧默认做法

Status: implemented

## Problem

套件默认的变现模型是国内平台的付费卡点集，台词、语速、字幕都按中文和英文写。创作者要做他加禄语（Tagalog / Taglish）AI 短剧并在 Facebook 专页变现时，技能里没有任何依据：

- 不知道 Facebook 现在怎么付费。In-stream ads、Ads on Reels 与 Performance Bonus 已于 2025-08-31 停止，Content Monetization 按受邀加入、按合格播放与观看时长计酬。
- Meta 提醒混用多种语言的 reel「可能无法变现」（标题、描述、音频、字幕、画面文字、音乐）。Taglish 口语本身混英文词，按英文习惯配英文字幕恰好踩线。
- 2026-12-02 起，可能被误认为真实拍摄的 AI 视频与人声须由创作者打开 AI 标签，否则失去推荐；反复不标可波及整个专页。
- 他加禄语没有语速起点，词比英文长，直接用约 3 词/秒会让估时偏短。

## Decision

全部为 `craft_default`，只写知识，不改脚本、不新增规则 ID。应创作者要求，新增段落用英文写，他加禄语示例原样保留；笔记与更新日志仍按仓库约定写中文。

- `short-drama-develop/references/platform-facebook.md`（新）：截至 2026-12-06 的 Meta 变现事实及其对分集策划的影响、60–120 秒起步的集长与四拍结构、一集一种语言的字幕/标题做法、他加禄语约 2.3 词/秒起点与校准步骤、菲律宾常见题材到既有题材卡的映射。从本技能 `SKILL.md` 按需链接。
- `short-drama-develop/references/episode-architecture.md`：`format.pacing` 一条补上他加禄语按词计、约 2.3 词/秒。
- `short-drama-write/references/dialogue-craft.md` §6.3：从场景直接写 Taglish，英文只留日常就说英文的词，`po`/`opo` 与亲属称谓当作出招，字幕照抄口语不加英文翻译。
- `short-drama-edit/references/editing-guide.md`：他加禄语字幕照抄、拼写、竖屏约 28–32 字符一行。
- `short-drama-review/references/generated-media.md` 第五节：投 Facebook 时的四项提醒（同一语言、AI 标签、开头与动态、诱导互动），最高记 `minor`，不判 `REVISE`。

依据（2026-12-06 打开核对）：

- Meta Business Help Center「Facebook Content Monetization ads in videos with multiple languages」<https://www.facebook.com/business/help/2227280144061833>
- Meta Business Help Center「Country and language availability」<https://www.facebook.com/business/help/267128784014981>（列有 The Philippines 与 Tagalog，未列 Filipino）
- Meta for Creators「New tips to help you earn on Facebook Content Monetization」2026-03-30 <https://creators.facebook.com/blog/new-tips-to-help-you-earn-on-facebook-content-monetization/>
- Meta for Creators「Evolving our approach to labeling AI-generated content」2026-12-02 <https://creators.facebook.com/blog/evolving-our-approach-to-labeling-ai-generated-content>
- Meta for Creators「Combating unoriginal content」2025-07-14 <https://creators.facebook.com/blog/combating-unoriginal-content>
- 禁止变现的格式清单（静态图轮播、低动态、循环片段、文字拼贴）来自第三方汇总 <https://www.sirency.com/blog/facebook-content-monetization>，因 Meta 原页面折叠内容未能加载。

技能文档内只写来源名称与日期、不写网址，因为 `tests/test_shipping_boundaries.py` 只允许技能目录出现声明过的模型供应商网址。

## Alternatives considered

- **做成独立的 `short-drama-facebook` 技能**。最强理由：平台知识集中一处，不懂中文的创作者好找。不用：集长、台词、字幕、审查分别属于不同负责技能，单独成技能要么跨目录链接（违反技能自包含），要么把别的技能的产物规则搬过来。
- **把一集一种语言、AI 标签写成 `reviewed_invariant` 审查规则**。最强理由：漏了会直接影响收入。不用：这是会变的平台政策而非剧作底线；Meta 也只说「可能」不合格；新增阻断规则还需按 CONTRIBUTING 跑匿名样本盲评。先作提醒，政策稳定后再议。
- **在脚本里检测字幕语言与音频是否一致**。最强理由：可机械发现英文字幕。不用：Taglish 本身夹英文词，按字符或词表判断语言就是猜语义，违反软门禁原则。
- **按中文写新增段落**。最强理由：与仓库其余文档一致。不用：创作者选择英文，以便自己阅读修改；他加禄语示例在英文语境中也更好读。

## Consequences

- **收益**：投 Facebook 的他加禄语项目在开发、写作、剪辑、审查各阶段都有可用的起点；最容易损失收入的两条（字幕语言不一致、真实感 AI 未标注）在审片时会被提醒。
- **代价**：平台事实会过期，文档写了核对日期并要求创作者在 Professional Dashboard 复核；约 2.3 词/秒和 60–120 秒集长均未经实测；技能内出现中英混排文档；字幕字体仍固定为 Noto Sans CJK SC（含拉丁字母与 `ñ`，可用但不是拉丁字幕的最佳观感），可配置字体另行处理。
