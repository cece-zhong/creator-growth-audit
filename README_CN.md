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

- **双轨数据标尺（平台 & 赛道自适应）**：同时对照「平台/赛道经验参考线 + 本账号中位数」输出红/黄/绿状态，支持 `--platform` 与 `--niche` 灵活切换。
- **自动异常拦截与小样本防误导**：自动隔离 `观看 > 曝光`、`均播 > 视频总长` 等异常口径，并自动标记 `观看 < 300` 或 `老粉占比 > 25%` 的小样本，避免学错榜样。
- **强制 5 步解剖锁**：封面与标题 / 前 5 秒开头 / 中段观看进度 / 互动钩子四大核心环节，强制输出「双轨标尺 → Top vs Bottom 并排拆解 → 共性提炼 → 手把手 Before/After 改稿（含 5 步前 5 秒文案公式与一键复制话术）→ 单一变量实验卡」。
- **零依赖单文件自包含 HTML**：双酒红交替翻页、滚屏缩放过渡、右上角 `中文 / EN` 无刷新切换、左侧 Notion 风格折叠目录，双击即可在浏览器离线查看。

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
# 1. 数据核验、双轨评级与漏斗掉点定位
python3 creator-growth-audit/scripts/audit_and_benchmark.py \
  examples/sample-posts.csv \
  --platform xiaohongshu \
  --niche tool_tutorial \
  --output sample-audit.json

# 2. 一键渲染自包含双语 HTML 报告
python3 creator-growth-audit/scripts/render_report.py \
  sample-audit.json \
  --output sample-report.html

# 3. 浏览器打开预览
open sample-report.html
```

---

## 🔒 隐私与开源协议

- **100% 本地运行**：所有数据核验与报告生成均在本地完成，不上传任何创作者隐私数据。
- **协议**：[MIT License](./LICENSE)
