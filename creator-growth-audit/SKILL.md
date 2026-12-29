---
name: creator-growth-audit
description: Diagnose a social media creator's account and posts (Xiaohongshu, Douyin, TikTok, Instagram, Bilibili, YouTube) by pairing verified performance metrics with real content slices (covers, titles, 0–5s openings, mid-video pacing, and engagement hooks), comparing Top vs. Bottom performers to extract concrete commonalities, and generating a step-by-step, executable dual wine-red bilingual HTML report with Before/After rewrites. Use whenever the user uploads creator analytics screenshots, CSV/JSON exports, post covers, or video clips/transcripts and asks for a content performance review, virality analysis, cover/opening/structure optimization, or next-week filming plan.
---

# 社交媒体创作者增长诊断与内容优化 Skill（Creator Growth Audit）

将创作者的后台数据、封面图、标题、视频片段/逐字稿与评论反馈强绑定，通过 **「双轨数据标尺 → Top vs Bottom 原素材并排解剖 → 好/坏共性提炼 → 手把手 Before → After 逐字/逐帧改造 → 下期可验证任务单」** 的刚性流程，输出一份**打开就能照着改封面、念口播、剪片子**的暗红杂志风单页 HTML 诊断报告。

> **核心铁律：拒绝泛泛而论，且必须按内容类型自适应路由。** 任何板块都不允许退化成“建议优化开头节奏”“建议增加互动引导”这类空话，也**严禁拿“教程痛点公式”硬套 Vlog、探店或人物故事**。分析前必须先识别账号/单篇作品的 **内容类型**（教程工具 / Vlog 生活方式 / 知识口播 / 好物测评 / 探店旅行 / 人物访谈），再按 `references/anatomy-frameworks.md` 对应类型的专属封面、标题、前 5 秒、中段节奏与互动公式给出逐字逐帧改造。每一条建议必须落实到具体的作品、具体的时间码（`0–2s / 2–4s / 4–5s`）、可直接照念的口播、可直接替换的封面与标题，以及发布后的单一验证指标。

---

## 0. 输入接收、分级起步与 30 秒核对（极低门槛混合输入）

各社媒平台后台私有数据（曝光、CTR、2s/3s 退出、5s 留存、流量来源）无法仅凭主页链接抓取。支持**两档起步模式**（各平台 30 秒取数路径见 `references/platform-benchmarks.md`）：
- **轻量起步版（1 分钟出报告 · 无需视频文件）**：仅提供 **5–10 张后台截图（或 1 份 CSV）+ 对应封面图** → 立刻生成 30 秒体检总控台、流量入口拆解、Top 3 vs Bottom 3 封面标题解剖与选题定位矩阵，并明确提示“补传哪 2 条视频前 5 秒即可解锁逐秒改稿”。
- **完整深度版**：额外提供 **2–3 条代表作（高分与低分）的视频片段或逐字稿 + 评论区原话** → 解锁 `0–2s / 2–4s / 4–5s` 逐秒改稿与中段节奏重构。

**核对原则**：
- 以每篇作品为最小单元，分配稳定 `post_id`，绑定所有数据与素材。
- 严格区分 **可见数据 / 计算派生值 / 内容观察 / 待验证假设**。缺失字段标记为 `待补`，**绝不编造数字，也绝不声称看过未提供的视频画面**。
- 若存在不同日期的后台截图，优先采用最新快照并注明采样日期，不在同一张总表里静默混用矛盾数字。

---

## 1. 数据核验与双轨基准计算（必须先跑脚本）

在写任何分析结论前，先将提取的数据整理为 CSV/JSON 并运行核验与基准脚本：

```bash
python3 scripts/audit_and_benchmark.py <input.csv_or_json> \
  --platform xiaohongshu \
  --niche tutorial_tool \
  --output audit_result.json

# 二次复盘对比模式（自动生成 v1 vs v2 改稿战绩对比卡）
python3 scripts/audit_and_benchmark.py <round2.csv_or_json> \
  --platform youtube \
  --niche vlog_lifestyle \
  --previous round1_audit.json \
  --output round2_audit.json
```

> **全球 7 平台 & 6 大内容类型自适应**：
> - `--platform` 支持：`xiaohongshu | youtube | instagram | tiktok | linkedin | douyin | bilibili`
> - `--niche` 支持：`tutorial_tool | vlog_lifestyle | knowledge_opinion | product_review | food_travel | story_interview`（兼容旧别名 `tool_tutorial / consumer_goods / lifestyle / opinion`）

脚本会自动完成：
1. **异常拦截与小样本防误导**：检查 `views > impressions`、`avg_watch_s > duration_s`、占位标题、缺失快照日期/视频时长；自动对 **观看 < 300 或老粉占比 > 25%** 的作品打上 `small_sample_guard` 标签，避免在 Top 排序中误导创作者学错榜样。
2. **派生率计算**：收藏率、评论率、分享率、关注转化率、总互动率、相对观看深度（`avg_watch_s / duration_s`）。
3. **双轨评级（红/黄/绿）**：同时对照 **领域参考线**（见 `references/platform-benchmarks.md`）与 **本账号中位数**，避免“行业算优秀但本号已拖后腿”的误判。
4. **最大漏斗掉点定位**：按 `曝光入口 → 封面点击 → 前5秒留存 → 中段深度 → 互动与关注` 为每篇作品标出第一瓶颈。
5. **选题类型分组统计**：按题材/任务类型汇总各组播放、首页占比、CTR、5s 留存、收藏率，用数据直接回答“账号定位与选题方向”。

若用户提供了本地视频文件，运行抽帧脚本生成前 5 秒及中段关键帧拼图，确保真正“看见”画面后再拆解：

```bash
python3 scripts/extract_video_frames.py <video_file> --out-dir frames/
```

---

## 2. 报告结构与强制 5 步解剖锁

报告采用 **「全局定性 → 4 大核心环节强制 5 步解剖 → 账号定位与制作体检 → 汇总执行任务单」** 的阅读顺序，避免将行动页零散穿插在指标页之间：

1. **01 封面（Cover）**：英文花体主标题 + 中文副标题 + 样本范围与采样时间说明。
2. **02 账号总览与流量入口诊断（Overview & Traffic Entry）**：
   - **30 秒体检总控台**：顶部 4 张大数字漏斗 KPI 卡（绿/黄/红一眼看清红灯在哪）+ 本周最值钱的 3 个动作速览条（带锚点一键跳转至对应改稿）。
   - 全账号播放分布（默认展示 Top 5 + Bottom 3 + 一键展开全部，降低视觉过载）+ 平台阶梯流量池机制简析。
   - **流量入口拆解表**（首页推荐双列 vs 视频推荐单列 vs 搜索）：明确区分“封面点击驱动”还是“前 2 秒留存驱动”。
   - **选题类型四象限/表现矩阵**：用数据把“账号定位与内容方向”落到具体题材上。
3. **03 封面与标题深度解剖（Cover & Title）** —— *执行 5 步解剖锁 + 3:4 手机比例封面构图线框预览（含小红书标题/时长避让区）*
4. **04 前 5 秒开头深度解剖（0–5s Opening）** —— *执行 5 步解剖锁 + 显式区分 `[实证改稿]` 与 `[数据推演]` 徽章 + 小样本防误导标记*
5. **05 视频中段结构与节奏解剖（Mid-Video Depth & Pacing）** —— *执行 5 步解剖锁*
6. **06 互动钩子与关注转化解剖（Engagement & Conversion）** —— *执行 5 步解剖锁*
7. **07 制作观感体检（去焦虑版）**：只评估 4 个可改变量（平台画质告警/景别构图 / 光线背景 / 前 5 秒去口癖 / 画面切换频率），绝不使用“眼缘差”等不可执行标签。
8. **08 下周可执行作战总表（Action Plan）**：汇总 2–3 条最高优先级的单篇制作任务单 + **开拍/发布前 60 秒可勾选自检清单（交互式 Checkbox）** + **下一轮实验 24h/72h/7d 追踪对比表**。若有必要的数据口径说明（如 >180 天缺失项或异常隔离），以极简小备注放在本页最底部，不单开冗长的附录页。

### 强制 5 步解剖锁（03 / 04 / 05 / 06 板块全部必须严格遵守）

具体模板与公式库见 `references/anatomy-frameworks.md`。每一个板块必须包含以下 5 个子模块，缺一不可：

1. **双轨数据标尺**：全账号该指标排序条 + 双轨参考线（领域经验线 + 本号中位数）+ 红/黄/绿状态标签。
2. **Top vs Bottom 原素材并排解剖**：
   - 封面：Top 3 vs Bottom 3 真封面+标题并排，拆视觉主体、文字量、信息焦点。
   - 开头：最高留存 vs 最低留存并排，按 `0–2s / 2–5s` 拆解画面、口播原句、承诺兑现速度。
   - 结构：高均播/高完播 vs 低深度并排，画出分段节奏轴（承诺 → 证据 → 步骤 → 转折 → 结尾），标注流失节点与拖沓片段。
   - 互动：高藏/高评/高转作品的具体钩子原话 vs 低互动作品的结尾现状。
3. **好/坏共性提炼**：分别列出 2–3 条好作品共有的可复用动作、2–3 条差作品共踩的雷区（标注样本量，不把相关性强行写成唯一因果）。
4. **手把手 Before → After 改造示范**：挑 1–2 篇证据最充分的待优化作品，左右对照呈现 **原版痛点 → 可直接执行的新版方案**（新封面构图+≤8字大字+3个新标题；`0–1s / 1–3s / 3–5s` 逐秒画面+可直接照念的中文口播+底层文案逻辑；中段删减与 B-roll 插入时间码；可直接复制的片尾口播+置顶评论话术）。
5. **单一变量实验卡**：明确这一项只改哪 1 个核心变量，以及发布后看哪 1–2 个指标验证。

---

## 3. 视觉系统与 HTML 渲染

严格沿用双酒红杂志风视觉体系与可执行组件规范（见 `references/report-design-system.md`），并可直接通过内置通用渲染脚本一键生成自包含 HTML 报告（自带右上角中英文切换、左侧 Notion 风格折叠目录、30 秒体检总控台、3:4 封面构图线框、60 秒交互式自检清单与滚屏缩放切换）：

```bash
python3 scripts/render_report.py audit_result.json --output creator-report.html
```

若需要结合多模态逐帧拆解写出更深度的定制案例改稿，可在生成后的 HTML 或 `templates/report-template.html` 基础上扩展单篇 Before/After 逐字分镜与一键复制话术。

---

## 4. 交付前自检清单

- [ ] 是否跑过 `audit_and_benchmark.py` 并标注了全部异常口径与缺失项？
- [ ] 03 封面、04 前 5 秒、05 中段结构、06 互动钩子是否**全部**包含“双轨标尺 + 高低并排解剖 + 共性提炼 + Before/After 逐字逐帧改稿 + 验证指标”？
- [ ] 是否明确区分了“首页推荐（双列）”与“视频推荐（单列）”的流量入口差异？
- [ ] 所有口播改稿是否可以直接张嘴念出来，而不是“这里可以引入一个痛点”？
- [ ] 若某篇缺少视频或分段曲线，是否如实标记为“待补素材”并给出具体取材清单，而非编造画面？
