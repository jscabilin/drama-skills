# Facebook Page delivery and Tagalog series defaults

Read this when the creator says the series will be posted to a Facebook Page, or the project language is Tagalog (`tl`) or Taglish. Everything here is `craft_default` (see [stage-contract.md](stage-contract.md) for the rule tiers): it is advice for planning the series, not a gate, and the creator's own choices win.

Platform rules change. The facts in section 1 were checked against Meta's own help and creator pages on 2026-12-06. Before relying on one for money decisions, tell the creator to confirm it in Professional Dashboard, and never quote payout rates: Meta publishes none.

## 1. Facebook monetization facts that shape the series

| Fact (as of 2026-12-06) | What it changes in planning |
|---|---|
| In-stream ads, Ads on Reels and the Performance Bonus ended on 2025-08-31. Content Monetization replaced them and is invite-only. | No mid-roll ad breaks to write around. Long videos are counted as reels. Do not promise the creator income; eligibility comes by invitation. |
| Content Monetization pays per qualified view, and more for longer watch time. Views under 5 seconds and repeat views from one viewer in a session do not count. Content under 10 seconds earns nothing. | The first 3 to 5 seconds decide whether a view pays. Every episode must run well past 10 seconds. |
| Tagalog is on Meta's supported ad-language list and the Philippines is a supported country. "Filipino" is not listed by name. | Tell the creator to set the post language to Tagalog. |
| Meta warns that reels mixing languages "might not be eligible", covering title, description, audio, on-screen text, captions and music. A denied reel can be edited and resubmitted. | Keep each episode in one language: subtitles and title match the spoken words. See section 3. |
| Reposted, stitched or watermarked third-party clips lose reach and can lose monetization. Still-image slideshows, low-motion video, looping clips and text montages do not earn. | Episodes must have real motion and original story, voice and edit. Prefer motion comics or full animation over static panels with narration. |
| "Watch till the end" and similar prompts count as engagement bait unless the payoff is real. | Never write "Comment 1 for part 2" or "Panoorin hanggang dulo" into captions or voice-over. A real cliffhanger does the same job. |
| From 2026-12-02, AI video or voices that someone could mistake for real must carry the creator's "Add AI label" toggle, or they lose recommendations; repeats can make the whole Page unrecommendable. The label itself is not penalized. Clearly stylized cartoons or anime are exempt. Pages that regularly feature an AI-generated person should add the AI-generated Page label. | For realistic or semi-realistic AI drama, remind the creator in the delivery notes to label every episode and the Page. Labeling a stylized series too costs nothing. |

## 2. Episode length and shape

Start at 60 to 120 seconds per episode and adjust from the Page's own watch-time numbers after about 10 episodes. Meta only sets the 10-second floor and tells creators to test lengths; under 60 seconds a drama episode rarely fits a setup and a payoff, and past 3 minutes retention usually needs a very strong story.

Shape each episode in four beats, in line with [episode-architecture.md](episode-architecture.md):

1. **0 to 3 seconds, the hook.** Open mid-conflict: a slap, a line such as "Hindi mo ako kilala", or a reveal object (DNA result, hospital bill, wedding ring in the wrong pocket). No logo or title card first.
2. **3 to 10 seconds, who to root for.** One line or image that tells a cold viewer who is wronged and what is at stake.
3. **Middle, one turn.** A secret comes out, someone is humiliated, or someone fights back.
4. **Last 5 seconds, payoff then cliffhanger.** Pay off this episode's question, then cut one beat before the next reveal (`end_on_peak`).

A recap of at most 2 to 3 seconds at the top helps viewers who arrive mid-series. Put "Part N" or "Episode N" with the series title in the caption so the Page can group episodes.

## 3. Language plan for Tagalog and Taglish

- **Tagalog-led Taglish.** Tagalog sentence structure, with the English words Filipinos actually say in English (office, boss, meeting, sorry, okay, deadline, brand names, money amounts). No whole English sentences and no English narration over Tagalog scenes. A conyo or balikbayan character may speak more English, as characterization.
- **One language per episode on screen.** Subtitles copy the spoken words verbatim. Title, description and on-screen text are in Tagalog. Never burn English subtitles over Tagalog audio. Music is instrumental or Tagalog.
- **Speech rate.** Set `format.pacing.spoken_words_per_second` to about `2.3` and leave the characters-per-second rate empty. This is an estimate, lower than English's 3 because Tagalog words carry affixes and reduplication (`nagmamadali`, `kinakailangan`); no measured study backs it. Calibrate once: generate 10 typical lines with the series voice, divide total words by total seconds of speech, and replace the number.

## 4. Filipino genre fit

Filipino viewers already know these engines, so map the chosen genre card onto them with local settings (sari-sari store, barangay hall, jeepney, BGC condo, province fiesta, OFW remittance center):

| Local engine | Closest genre card |
|---|---|
| Ganti and reversal: the humiliated wife or employee who strikes back | [复仇打脸](genre-cards/复仇打脸.md) |
| The maid or driver who is secretly the heir | [身份错位](genre-cards/身份错位.md) |
| Rich-family romance and arranged marriage | [豪门婚恋](genre-cards/豪门婚恋.md) |
| OFW and family sacrifice, inheritance fights | [家庭关系](genre-cards/家庭关系.md) |
| Kabit and infidelity, hugot romance | [破镜重圆](genre-cards/破镜重圆.md) |
| Hidden parentage, switched babies | [亲子隐秘](genre-cards/亲子隐秘.md) |
| Kababalaghan, aswang and folk horror | [悬疑规则](genre-cards/悬疑规则.md) |

Keep the content advertiser-friendly: slaps and shouting are fine; graphic violence, sexual content, and mockery of real brands, politicians or private people restrict ads or break Meta's rules. Never use real people's names or faces.
