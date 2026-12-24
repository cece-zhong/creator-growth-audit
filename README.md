# creator-growth-audit

**English** | [简体中文](./README_CN.md)

> **Crafted by [Cece (@cece-zhong)](https://github.com/cece-zhong)** — *Ideas made useful.*

An **AI Agent Skill** for creators across **YouTube, Instagram, TikTok, LinkedIn, Facebook, Xiaohongshu (RedNote), Douyin & Bilibili**.

Instead of generic AI advice like *"improve your hook"* or *"post more consistently,"* `creator-growth-audit` pairs your verified performance metrics with your actual **covers, titles, 0–5s openings, mid-video pacing, and engagement hooks**, compares **Top vs. Bottom performers** to extract concrete commonalities, and generates a **step-by-step, bilingual (`EN / 中文`) interactive HTML growth audit report** with Before/After rewrites and next-week filming plans.

---

## 🖼️ Report Preview (Generated from Anonymized Sample Data)

### 1. 30-Second Health Console & View Distribution
*Dual-track Red/Yellow/Green KPI cards, Notion-style collapsible outline rail, and click-to-inspect post cards.*

![30-Second Health Console Preview](./assets/preview-overview.png)

### 2. Cover CTR Benchmark & 3:4 Safe-Zone Wireframe
*Side-by-side performance ranking paired with a ready-to-use 3:4 cover layout wireframe (with UI avoid zones).*

![Cover CTR and 3:4 Wireframe Preview](./assets/preview-cover-wireframe.png)

### 3. Pre-Publish 60-Second Interactive Checklist & Experiment Tracker
*Auto-saved filming checklist + editable 24h / 72h / 7d experiment table to close the growth loop.*

![Pre-Publish Checklist and Experiment Tracker Preview](./assets/preview-action.png)

---

## ✨ What Makes This Different

- **Dual-Track Benchmarks (`--platform` + `--niche`)**: Evaluates every post against both **platform/niche reference lines** and **your own account median** so you never misread performance.
- **Automatic Outlier & Small-Sample Guardrails**: Isolates anomalous metrics (e.g., `views > impressions`, `avg_watch > duration`) and flags low-sample / high-fan-share posts (`views < 300` or `fan_share > 25%`) so you never accidentally copy a non-viral outlier.
- **Mandatory 5-Step Anatomy Lock**: Every core funnel stage (**Cover & Title**, **0–5s Opening**, **Mid-Video Depth**, **Engagement & Conversion**) strictly outputs:
  1. Dual-track data benchmark (Green / Yellow / Red)
  2. Top vs. Bottom real-content comparison
  3. Concrete commonalities (what to repeat vs. stop)
  4. Step-by-step **Before → After** rewrites (including a reusable **5-Step 0–5s Hook Formula** and 1-click copyable CTAs)
  5. Single-variable experiment card
- **Zero-Dependency Self-Contained HTML**: Dual wine-red editorial design, instant **`中文 / EN`** toggle, Notion-style collapsible sidebar TOC, smooth scroll-scale page transitions, and 100% local privacy.

---

## 📦 Repository Structure

```text
creator-growth-audit/
├── README.md                         # English documentation
├── README_CN.md                      # 简体中文文档
├── assets/                           # Anonymized report preview screenshots
├── examples/
│   └── sample-posts.csv              # Fictional sample dataset for quick testing
└── creator-growth-audit/             # Installable AI Agent Skill
    ├── SKILL.md                      # End-to-end audit workflow & 5-step anatomy lock
    ├── references/
    │   ├── platform-benchmarks.md    # Multi-platform traffic mechanics & dual-track rules
    │   ├── anatomy-frameworks.md     # 4-pillar anatomy templates & 5-step opening formulas
    │   └── report-design-system.md   # Dual wine-red editorial design & interaction spec
    ├── templates/
    │   └── report-template.html      # Zero-privacy-data universal bilingual HTML template
    └── scripts/
        ├── audit_and_benchmark.py    # Data validator, dual-track grader & topic matrix engine
        ├── extract_video_frames.py   # ffmpeg helper to extract 0–5s & mid-video keyframes
        └── render_report.py          # Renders a self-contained bilingual HTML report
```

---

## 🚀 Quick Start (30 Seconds)

### Option 1: Install as an AI Agent Skill

```bash
git clone https://github.com/cece-zhong/creator-growth-audit.git

# Antigravity (Global)
cp -R creator-growth-audit/creator-growth-audit ~/.gemini/config/skills/

# Claude Code (Global)
cp -R creator-growth-audit/creator-growth-audit ~/.claude/skills/

# Cursor / Workspace-local (.agents)
cp -R creator-growth-audit/creator-growth-audit .agents/skills/
```

Then simply drop your analytics screenshots / CSV export + post covers into a chat and ask:
> *"Use `creator-growth-audit` to diagnose my creator metrics and build an actionable bilingual HTML growth report."*

### Option 2: Run the CLI Directly on Sample Data

```bash
# 1. Audit metrics, compute dual-track benchmarks & locate primary bottlenecks
python3 creator-growth-audit/scripts/audit_and_benchmark.py \
  examples/sample-posts.csv \
  --platform xiaohongshu \
  --niche tool_tutorial \
  --output sample-audit.json

# 2. Render the self-contained bilingual HTML report
python3 creator-growth-audit/scripts/render_report.py \
  sample-audit.json \
  --output sample-report.html

# 3. Preview in your browser
open sample-report.html
```

---

## 🔒 Privacy & License

- **100% Local & Private**: No creator screenshots, covers, or private metrics are ever uploaded to external servers.
- **License**: [MIT](./LICENSE)
