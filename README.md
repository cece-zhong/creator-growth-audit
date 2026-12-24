# creator-growth-audit · 社交媒体创作者增长诊断 Skill

> **Crafted by [Cece (@cece-zhong)](https://github.com/cece-zhong)** — *Ideas made useful.*
>
> **Turn raw social media creator analytics + covers + videos (Xiaohongshu, Douyin, TikTok, Instagram, YouTube, Bilibili) into a step-by-step, executable dual wine-red bilingual HTML diagnosis report — zero generic AI fluff.**
>
> 将创作者在任意社交平台（小红书 / 抖音 / B站 / TikTok / Instagram / YouTube）的后台数据截图 / CSV、封面图与视频片段，转化为一份**打开就能照着改封面、念前 5 秒口播、剪中段节奏、发置顶评论**的双酒红高定交互式 HTML 诊断报告（支持右上角 `中文 / EN` 一键切换 + Notion 风格左侧折叠目录）。

---

## ✨ 核心亮点 / Key Features

- **双轨数据标尺（Dual-Track Benchmarks）**：自动对照「平台/赛道领域参考线 + 本账号中位数」输出红/黄/绿评级，支持 `--platform (xiaohongshu|douyin|bilibili)` 与 `--niche (tool_tutorial|consumer_goods|lifestyle|opinion)` 自适应切换。
- **自动异常拦截与小样本防误导**：自动隔离 `观看 > 曝光`、`均播 > 视频总长` 等异常口径，自动给 `观看 < 300` 或 `老粉占比 > 25%` 的作品打防误导标签。
- **强制 5 步解剖锁（No Generic Fluff）**：封面与标题 / 前 5 秒开头 / 中段观看进度 / 互动钩子四大板块，全部强制执行「双轨标尺 → Top vs Bottom 并排拆解 → 共性提炼 → Before/After 逐字逐帧改稿 → 单一变量实验卡」。
- **开箱即用的高定交互报告**：
  - 30 秒体检总控台（4 张漏斗 KPI 大卡）
  - 3:4 手机比例封面安全构图线框（含底部避让区）
  - 通用 5 步前 5 秒黄金文案逻辑公式
  - 一键复制置顶评论 / 总结帧 / 提词器话术
  - 开拍前 60 秒交互式勾选自检清单（自动本地保存）+ 可编辑 24h/72h/7d 实验追踪表
  - 右上角 **`中文 / EN`** 无刷新双语切换 + 左侧 **Notion 风格折叠目录**

---

## 📦 目录结构 / Repository Structure

```text
creator-growth-audit/
├── examples/
│   └── sample-posts.csv              # 匿名化示例数据（可直接试跑）
└── creator-growth-audit/             # 可直接安装的完整 Skill 目录
    ├── SKILL.md                      # 完整诊断工作流与强制 5 步解剖规范
    ├── references/
    │   ├── platform-benchmarks.md    # 多平台曝光机制、互动权重与双轨标准
    │   ├── anatomy-frameworks.md     # 四大板块解剖模板与 5 步开头公式库
    │   └── report-design-system.md   # 双酒红视觉系统与交互组件规范
    ├── templates/
    │   └── report-template.html      # 零隐私依赖的通用单页 HTML 报告模板
    └── scripts/
        ├── audit_and_benchmark.py    # 数据核验、双轨评级、掉点定位与选题矩阵
        ├── extract_video_frames.py   # 基于 ffmpeg 的 0–5s 及中段抽帧工具
        └── render_report.py          # 一键渲染自包含交互式 HTML 报告
```

---

## 🚀 30 秒安装与使用 / Quick Start

### 1. 安装 Skill 到你的 AI Agent（任选其一）

```bash
# Antigravity (Global)
cp -R creator-growth-audit ~/.gemini/config/skills/

# Claude Code (Global)
cp -R creator-growth-audit ~/.claude/skills/

# Cursor / Workspace-local (.agents)
cp -R creator-growth-audit .agents/skills/
```

安装完成后，直接在新对话里丢入你的后台截图 / CSV 表格 / 封面图，说：
> **「用 creator-growth-audit 帮我分析这批账号数据并生成可执行诊断报告」**

### 2. 或直接用命令行试跑示例数据 / Try the CLI on Sample Data

```bash
# Step 1: 核验数据、计算双轨基准与漏斗掉点
python3 creator-growth-audit/scripts/audit_and_benchmark.py \
  examples/sample-posts.csv \
  --platform xiaohongshu \
  --niche tool_tutorial \
  --output sample-audit.json

# Step 2: 一键渲染自包含双语 HTML 报告
python3 creator-growth-audit/scripts/render_report.py \
  sample-audit.json \
  --output sample-report.html

# Step 3: 浏览器打开预览
open sample-report.html
```

---

## 🔒 隐私说明 / Privacy

本仓库不含任何真实创作者隐私数据或个人图片；`.gitignore` 已默认忽略本地截图与导出报告。使用本 Skill 时，所有数据分析与 HTML 渲染均在本地完成。

## 📄 License

MIT License
