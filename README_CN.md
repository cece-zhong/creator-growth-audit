# creator-growth-audit · 社交媒体创作者增长诊断 Skill

[English](./README.md) | **简体中文** | **🌐 [在线交互式报告 Demo ↗](https://cece-zhong.github.io/creator-growth-audit/)**

> **Crafted by [Cece (@cece-zhong)](https://github.com/cece-zhong)** — *Ideas made useful.*

一套面向 **小红书、抖音、B站、YouTube、Instagram、TikTok、LinkedIn、Facebook** 创作者的 **AI Agent 深度复盘与增长诊断 Skill**。

告别泛泛而谈的 AI 空话，它把你的真实后台数据与 **封面、标题、前 5 秒开头、中段节奏、互动钩子** 强绑定，拆解 **高分 vs 低分作品共性**，精准定位最大掉点，并一键生成一份**双酒红杂志风、自带 `中文 / EN` 一键切换与 Notion 侧边目录**的可执行交互式 HTML 诊断报告。

---

## 🖼️ 报告核心精华预览（真实创作者诊断展示）

### 1. 30 秒体检总控台 & 流量入口拆解
*4 张双轨漏斗 KPI 大卡 + 本周最值钱 3 个动作 + 首页双列 vs 视频单列流量入口诊断。*

![30秒体检总控台与流量入口](./assets/preview-1-console-traffic.png)

### 2. Top 3 vs Bottom 3 真封面并排对比 + 好/坏共性提炼
*把真实封面与点击率并排对照，提炼本账号可复用的王牌构图公式与避坑雷区。*

![Top3与Bottom3真封面对比](./assets/preview-2-cover-top-bottom.png)

### 3. 前 5 秒开头深度解剖 + 5 步黄金文案公式与逐秒分镜
*对比高留存 vs 低留存开头共性，并按「痛点 + 成果 + 低代价 + 好处 + 第一步」给出逐秒 Before → After 提词器脚本。*

![前5秒深度解剖与5步公式](./assets/preview-3-opening-storyboard.png)

### 4. 下周作战总表 & 开拍前 60 秒交互式自检清单
*浓缩 3 条高胜率拍摄任务单 + 自动保存进度的 60 秒自检清单 + 实验复盘闭环。*

![下周作战总表与60秒自检清单](./assets/preview-4-checklist-tracker.png)

---

## ✨ 核心特性

- **6 大内容类型自适应爆款公式**（不仅限 AI 教程！）：自动识别账号/作品类型，为 **教程工具、Vlog 生活方式、知识口播、好物测评、探店旅行、人物访谈** 分别匹配专属的封面构图、标题公式、前 5 秒结构、逐段中段节奏时间轴与互动钩子，并透明区分「账号实证 / 行业公开数据 / 剪辑经验」。
- **全球 7 平台双轨基准**：原生支持 `xiaohongshu / youtube / instagram / tiktok / linkedin / douyin / bilibili`，同时对照「平台/赛道参考线 + 本账号中位数」输出红/黄/绿评级，自动拦截小样本与异常口径。
- **30 秒极简取数 · 两档起步**：新手只丢 **5–10 张后台截图（或 1 份 CSV）+ 封面图** 即可 1 分钟跑出漏斗、流量入口与封面诊断；补传 2–3 条代表作视频即可解锁逐秒改稿。
- **二次复盘战绩对比（`--previous`）**：第二轮复盘传入上期 `audit_result.json`，报告顶部自动生成 **改稿前后对比战绩卡**（直观展示 CTR、5s 留存、观看进度涨了多少）。
- **一键复制纯文本拍摄单**：作战总表自带「一键复制纯文本拍摄单」按钮，**零 Markdown 星号 `*` / 箭头 `>`**，直接粘贴进 Obsidian、Notion、备忘录或提词器开拍。
- **零依赖单文件双语 HTML**：双酒红交替翻页、滚屏缩放过渡、右上角 `中文 / EN` 无刷新切换、左侧 Notion 折叠目录，100% 本地隐私运行。

---

## 🎯 适配 6 大创作者内容类型

| 内容类型 | `--niche` 参数 | 专属封面、前 5 秒与中段节奏重点 |
| :--- | :--- | :--- |
| **教程 / AI 工具** | `tutorial_tool` | 成果前置 0–2s + 前 25s 出第一步 + 3s 截图总结帧 |
| **Vlog / 生活方式** | `vlog_lifestyle` | 高情绪切片前置 + 身份锚点 + 环境 ASMR 呼吸段 + 中段小反转 |
| **知识观点 / 职场口播** | `knowledge_opinion` | 反常识结论 + 案例背书 + 每 3–6s 视觉变动 + 二选一讨论钩子 |
| **好物测评 / 避坑种草** | `product_review` | 前后对比实测 + 中段真实槽点拉信任 + 红黑榜对比表 |
| **探店 / 旅行 / 美食** | `food_travel` | 感官特写 + 原声 ASMR + 人均反差 + 实用坐标避坑卡 |
| **人物故事 / 访谈切片** | `story_interview` | 全片最炸 3s 金句原声前置 + 实拍空镜 B-roll + 金句长评共鸣 |

---

## 🚀 30 秒安装与使用

### 方式 1：安装为 AI Agent Skill

```bash
git clone https://github.com/cece-zhong/creator-growth-audit.git

# Antigravity（全局生效）
cp -R creator-growth-audit/creator-growth-audit ~/.gemini/config/skills/

# Claude Code（全局生效）
cp -R creator-growth-audit/creator-growth-audit ~/.claude/skills/

# Cursor / 项目级（.agents）
cp -R creator-growth-audit/creator-growth-audit .agents/skills/
```

安装完成后，在新对话里丢入你的后台数据截图 / CSV + 封面图，直接说：
> **「用 creator-growth-audit 帮我分析这批账号数据并生成可执行诊断报告」**

### 方式 2：命令行直接试跑示例数据

```bash
# 1. 支持 7 大平台 × 6 大内容类型的数据核验与双轨评级
python3 creator-growth-audit/scripts/audit_and_benchmark.py \
  examples/sample-posts.csv \
  --platform xiaohongshu \
  --niche tutorial_tool \
  --output sample-audit.json

# （可选）二次复盘对比模式：传入上期 JSON 自动生成改稿战绩对比卡
python3 creator-growth-audit/scripts/audit_and_benchmark.py \
  examples/sample-posts.csv \
  --platform xiaohongshu \
  --niche tutorial_tool \
  --previous prev-audit.json \
  --output round2-audit.json

# 2. 一键渲染自包含双语 HTML 报告
python3 creator-growth-audit/scripts/render_report.py \
  sample-audit.json \
  --output sample-report.html

# 3. 浏览器打开预览
open sample-report.html
```

### ⚡ 各平台 30 秒极简取数清单
- **小红书**：创作者中心 → 笔记分析 → 截「核心数据」+「流量来源」（5–10 篇即可轻量启动）
- **YouTube**：YouTube Studio → Analytics → Advanced Mode → 右上角 **Export CSV**
- **Instagram**：Professional Dashboard → Insights → 截单条 Reels 数据（关注 Watch Time / Sends / Saves）
- **TikTok**：TikTok Studio → Analytics → Content → 截 Overview + 留存曲线或导出 CSV
- **LinkedIn**：LinkedIn Analytics → Posts → 右上角 **Export**
- **抖音 / B站**：创作者服务平台 / 创作中心 → 稿件数据详情截图或导出表格

---

## 🔒 隐私与开源协议

- **100% 本地运行**：所有数据核验与报告生成均在本地完成，不上传任何创作者隐私数据。
- **协议**：[MIT License](./LICENSE)
