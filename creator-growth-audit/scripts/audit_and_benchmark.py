#!/usr/bin/env python3
"""Audit creator post data with global multi-platform & 6-archetype dual-track benchmarks, small-sample guards, funnel drop-off detection, topic matrix, and v1-vs-v2 round diff."""

import argparse
import csv
import json
from collections import defaultdict
from pathlib import Path
from statistics import median
from typing import Optional

COUNT_FIELDS = ("impressions", "views", "likes", "comments", "saves", "shares", "follows")
PCT_FIELDS = ("cover_ctr_pct", "exit_2s_pct", "retention_5s_pct", "completion_pct")
NUMBER_FIELDS = COUNT_FIELDS + PCT_FIELDS + ("duration_s", "avg_watch_s", "fan_view_pct")

NICHE_ALIASES = {
    "tool_tutorial": "tutorial_tool",
    "tutorial_tool": "tutorial_tool",
    "lifestyle": "vlog_lifestyle",
    "vlog_lifestyle": "vlog_lifestyle",
    "opinion": "knowledge_opinion",
    "knowledge_opinion": "knowledge_opinion",
    "consumer_goods": "product_review",
    "product_review": "product_review",
    "food_travel": "food_travel",
    "story_interview": "story_interview",
}

PLATFORMS = ["xiaohongshu", "douyin", "bilibili", "youtube", "instagram", "tiktok", "linkedin"]
NICHES = [
    "tutorial_tool",
    "vlog_lifestyle",
    "knowledge_opinion",
    "product_review",
    "food_travel",
    "story_interview",
    # Backward-compatible aliases
    "tool_tutorial",
    "consumer_goods",
    "lifestyle",
    "opinion",
]

# Platform base presets (domain reference lines)
PLATFORM_PRESETS = {
    "xiaohongshu": {
        "cover_ctr_pct": {"ok": 8.0, "warn": 4.0, "reverse": False, "label": "封面点击率"},
        "exit_2s_pct": {"ok": 30.0, "warn": 42.0, "reverse": True, "label": "2秒退出率"},
        "retention_5s_pct": {"ok": 50.0, "warn": 35.0, "reverse": False, "label": "5秒完播/留存"},
        "save_rate_pct": {"ok": 6.0, "warn": 3.0, "reverse": False, "label": "收藏率"},
        "comment_rate_pct": {"ok": 0.8, "warn": 0.3, "reverse": False, "label": "评论率"},
        "share_rate_pct": {"ok": 0.8, "warn": 0.3, "reverse": False, "label": "分享率"},
        "follow_rate_pct": {"ok": 1.0, "warn": 0.4, "reverse": False, "label": "关注转化率"},
        "engagement_rate_pct": {"ok": 12.0, "warn": 6.0, "reverse": False, "label": "总互动率"},
    },
    "youtube": {
        "cover_ctr_pct": {"ok": 6.0, "warn": 3.5, "reverse": False, "label": "Impression CTR"},
        "exit_2s_pct": {"ok": 28.0, "warn": 40.0, "reverse": True, "label": "Swiped Away / Early Drop"},
        "retention_5s_pct": {"ok": 65.0, "warn": 50.0, "reverse": False, "label": "Viewed / 5s Hold"},
        "save_rate_pct": {"ok": 2.5, "warn": 1.0, "reverse": False, "label": "Playlist/Save Rate"},
        "comment_rate_pct": {"ok": 0.4, "warn": 0.15, "reverse": False, "label": "Comment Rate"},
        "share_rate_pct": {"ok": 0.6, "warn": 0.2, "reverse": False, "label": "Share Rate"},
        "follow_rate_pct": {"ok": 0.8, "warn": 0.3, "reverse": False, "label": "Sub Conversion"},
        "engagement_rate_pct": {"ok": 6.0, "warn": 3.0, "reverse": False, "label": "Engagement Rate"},
    },
    "instagram": {
        "cover_ctr_pct": {"ok": 5.0, "warn": 2.5, "reverse": False, "label": "Cover Tap Rate"},
        "exit_2s_pct": {"ok": 30.0, "warn": 42.0, "reverse": True, "label": "3s Drop-off"},
        "retention_5s_pct": {"ok": 60.0, "warn": 45.0, "reverse": False, "label": "Hook Hold Rate"},
        "save_rate_pct": {"ok": 2.5, "warn": 1.0, "reverse": False, "label": "Save Rate"},
        "comment_rate_pct": {"ok": 0.5, "warn": 0.2, "reverse": False, "label": "Comment Rate"},
        "share_rate_pct": {"ok": 1.0, "warn": 0.4, "reverse": False, "label": "Sends/Shares per Reach"},
        "follow_rate_pct": {"ok": 0.6, "warn": 0.25, "reverse": False, "label": "Follow Rate"},
        "engagement_rate_pct": {"ok": 7.0, "warn": 3.5, "reverse": False, "label": "Engagement Rate"},
    },
    "tiktok": {
        "cover_ctr_pct": {"ok": 5.0, "warn": 2.5, "reverse": False, "label": "Profile Tap Rate"},
        "exit_2s_pct": {"ok": 25.0, "warn": 38.0, "reverse": True, "label": "2s Swipe-Away"},
        "retention_5s_pct": {"ok": 55.0, "warn": 40.0, "reverse": False, "label": "5s Retention"},
        "save_rate_pct": {"ok": 3.0, "warn": 1.2, "reverse": False, "label": "Save Rate"},
        "comment_rate_pct": {"ok": 0.5, "warn": 0.2, "reverse": False, "label": "Comment Rate"},
        "share_rate_pct": {"ok": 1.0, "warn": 0.4, "reverse": False, "label": "Share Rate"},
        "follow_rate_pct": {"ok": 0.8, "warn": 0.3, "reverse": False, "label": "Follow Rate"},
        "engagement_rate_pct": {"ok": 8.0, "warn": 4.0, "reverse": False, "label": "Engagement Rate"},
    },
    "douyin": {
        "cover_ctr_pct": {"ok": 5.0, "warn": 2.5, "reverse": False, "label": "封面点击率(次要)"},
        "exit_2s_pct": {"ok": 25.0, "warn": 38.0, "reverse": True, "label": "前2秒划走率"},
        "retention_5s_pct": {"ok": 55.0, "warn": 40.0, "reverse": False, "label": "5秒完播率"},
        "save_rate_pct": {"ok": 3.0, "warn": 1.2, "reverse": False, "label": "收藏率"},
        "comment_rate_pct": {"ok": 0.5, "warn": 0.2, "reverse": False, "label": "评论率"},
        "share_rate_pct": {"ok": 1.0, "warn": 0.4, "reverse": False, "label": "转发率"},
        "follow_rate_pct": {"ok": 0.8, "warn": 0.3, "reverse": False, "label": "转粉率"},
        "engagement_rate_pct": {"ok": 8.0, "warn": 4.0, "reverse": False, "label": "总互动率"},
    },
    "bilibili": {
        "cover_ctr_pct": {"ok": 7.0, "warn": 4.0, "reverse": False, "label": "封面点击率"},
        "exit_2s_pct": {"ok": 28.0, "warn": 40.0, "reverse": True, "label": "开头流失率"},
        "retention_5s_pct": {"ok": 60.0, "warn": 45.0, "reverse": False, "label": "前5秒留存"},
        "save_rate_pct": {"ok": 5.0, "warn": 2.5, "reverse": False, "label": "收藏率"},
        "comment_rate_pct": {"ok": 0.6, "warn": 0.2, "reverse": False, "label": "评论率"},
        "share_rate_pct": {"ok": 0.8, "warn": 0.3, "reverse": False, "label": "分享率"},
        "follow_rate_pct": {"ok": 1.0, "warn": 0.4, "reverse": False, "label": "关注转化率"},
        "engagement_rate_pct": {"ok": 10.0, "warn": 5.0, "reverse": False, "label": "总互动率"},
    },
    "linkedin": {
        "cover_ctr_pct": {"ok": 4.0, "warn": 2.0, "reverse": False, "label": "Click/Expand Rate"},
        "exit_2s_pct": {"ok": 35.0, "warn": 50.0, "reverse": True, "label": "Early Scroll-Past"},
        "retention_5s_pct": {"ok": 45.0, "warn": 30.0, "reverse": False, "label": "5s Hold Rate"},
        "save_rate_pct": {"ok": 1.5, "warn": 0.6, "reverse": False, "label": "Save Rate"},
        "comment_rate_pct": {"ok": 0.5, "warn": 0.2, "reverse": False, "label": "Comment Rate"},
        "share_rate_pct": {"ok": 0.4, "warn": 0.15, "reverse": False, "label": "Repost Rate"},
        "follow_rate_pct": {"ok": 0.5, "warn": 0.2, "reverse": False, "label": "Follow Rate"},
        "engagement_rate_pct": {"ok": 3.5, "warn": 1.5, "reverse": False, "label": "Engagement Rate"},
    },
}

# Niche adjustments on top of platform defaults (Xiaohongshu & general)
NICHE_OVERRIDES = {
    "vlog_lifestyle": {"cover_ctr_pct": (7.0, 3.5), "save_rate_pct": (3.5, 1.5), "comment_rate_pct": (1.0, 0.4)},
    "product_review": {"cover_ctr_pct": (6.0, 3.0), "save_rate_pct": (4.5, 2.0)},
    "food_travel": {"cover_ctr_pct": (7.5, 4.0), "save_rate_pct": (6.0, 3.0), "share_rate_pct": (1.2, 0.5)},
    "knowledge_opinion": {"save_rate_pct": (4.0, 2.0), "comment_rate_pct": (1.0, 0.4), "share_rate_pct": (1.0, 0.4)},
    "story_interview": {"save_rate_pct": (3.0, 1.2), "comment_rate_pct": (1.0, 0.4), "share_rate_pct": (1.2, 0.5)},
}


def get_benchmarks(platform: str, niche: str):
    base = {k: dict(v) for k, v in PLATFORM_PRESETS.get(platform, PLATFORM_PRESETS["xiaohongshu"]).items()}
    canonical_niche = NICHE_ALIASES.get(niche, "tutorial_tool")
    if platform == "xiaohongshu" and canonical_niche in NICHE_OVERRIDES:
        for k, (ok_v, warn_v) in NICHE_OVERRIDES[canonical_niche].items():
            if k in base:
                base[k]["ok"] = ok_v
                base[k]["warn"] = warn_v
    return base, canonical_niche


def parse_number(raw, field, issues):
    if raw is None or str(raw).strip() == "":
        return None
    try:
        value = float(str(raw).replace(",", "").replace("%", "").strip())
    except ValueError:
        issues.append(f"{field}: 非数字({raw})")
        return None
    if value < 0 or (field in PCT_FIELDS and value > 100):
        issues.append(f"{field}: 超出有效范围({value})")
    return value


def grade_domain(value, key, rules):
    if value is None or key not in rules:
        return "na"
    rule = rules[key]
    if rule["reverse"]:
        if value <= rule["ok"]:
            return "ok"
        if value <= rule["warn"]:
            return "warn"
        return "bad"
    if value >= rule["ok"]:
        return "ok"
    if value >= rule["warn"]:
        return "warn"
    return "bad"


def grade_relative(value, med, reverse=False):
    if value is None or med is None:
        return "na"
    diff = (med - value) if reverse else (value - med)
    if diff > 0:
        return "above_median"
    if diff < 0:
        return "below_median"
    return "at_median"


def load_rows(path: Path):
    if path.suffix.lower() == ".json":
        payload = json.loads(path.read_text(encoding="utf-8"))
        return payload["posts"] if isinstance(payload, dict) and "posts" in payload else payload
    with path.open(encoding="utf-8-sig", newline="") as handle:
        return list(csv.DictReader(handle))


def audit_post(raw, seen):
    issues = []
    post_id = str(raw.get("post_id") or raw.get("id") or "").strip()
    if not post_id:
        issues.append("缺少 post_id")
    elif post_id in seen:
        issues.append("post_id 重复")
    seen.add(post_id)

    row = dict(raw)
    row["post_id"] = post_id
    for field in NUMBER_FIELDS:
        row[field] = parse_number(raw.get(field), field, issues)

    title = str(row.get("title") or "").strip()
    if not title or title.startswith("未命名") or title.startswith("待核对"):
        issues.append("标题缺失或待核对")

    if row["views"] is not None and row["impressions"] is not None and row["views"] > row["impressions"]:
        issues.append("异常口径：观看数大于曝光数，不计算曝光转化")

    avg_watch_valid = True
    if row["avg_watch_s"] is not None and row["duration_s"] is None:
        issues.append("缺少视频总时长：无法计算相对观看进度")
    if row["avg_watch_s"] is not None and row["duration_s"] and row["avg_watch_s"] > row["duration_s"]:
        issues.append("异常口径：平均观看时长大于视频总时长，已隔离不用于深度比较")
        avg_watch_valid = False

    sample_warnings = []
    if row["views"] is not None and row["views"] < 300:
        sample_warnings.append("观看<300小样本")
    if row["fan_view_pct"] is not None and row["fan_view_pct"] > 25.0:
        sample_warnings.append(f"老粉占比{row['fan_view_pct']}%偏高")
    row["small_sample_guard"] = " / ".join(sample_warnings) if sample_warnings else None

    views = row["views"]
    derived = {}
    for src, dst in (
        ("saves", "save_rate_pct"),
        ("comments", "comment_rate_pct"),
        ("shares", "share_rate_pct"),
        ("follows", "follow_rate_pct"),
    ):
        derived[dst] = round(row[src] / views * 100, 2) if views and row[src] is not None else None

    if views and all(row[k] is not None for k in ("likes", "saves", "comments", "shares")):
        total_eng = row["likes"] + row["saves"] + row["comments"] + row["shares"]
        derived["engagement_rate_pct"] = round(total_eng / views * 100, 2)
    else:
        derived["engagement_rate_pct"] = None

    if avg_watch_valid and row["avg_watch_s"] is not None and row["duration_s"]:
        derived["watch_progress_pct"] = round(row["avg_watch_s"] / row["duration_s"] * 100, 1)
    else:
        derived["watch_progress_pct"] = None

    row["derived"] = derived
    row["avg_watch_valid"] = avg_watch_valid

    traffic = row.get("traffic") or row.get("traffic_sources")
    if isinstance(traffic, str) and traffic.strip().startswith("{"):
        try:
            traffic = json.loads(traffic)
        except json.JSONDecodeError:
            traffic = None
    if isinstance(traffic, dict) and traffic:
        top_src = max(traffic.items(), key=lambda kv: kv[1])
        row["primary_traffic_source"] = {"name": top_src[0], "pct": top_src[1]}
    else:
        row["primary_traffic_source"] = None

    return {"post_id": post_id, "data": row, "issues": issues}


def locate_bottleneck(post_data, medians, rules):
    d = post_data["derived"]
    ctr = post_data.get("cover_ctr_pct")
    exit2 = post_data.get("exit_2s_pct")
    ret5 = post_data.get("retention_5s_pct")
    prog = d.get("watch_progress_pct")
    save_r = d.get("save_rate_pct")
    cmt_r = d.get("comment_rate_pct")

    if post_data.get("small_sample_guard"):
        return f"小样本/老粉偏高（{post_data['small_sample_guard']}），未破圈"
    if exit2 is not None and exit2 > rules["exit_2s_pct"]["warn"]:
        return f"前5秒开头（开头退出率{exit2}%，点击后迅速流失）"
    if ret5 is not None and ret5 < rules["retention_5s_pct"]["warn"]:
        return f"前5秒开头（前5秒留存{ret5}%，未及时兑现承诺）"
    if prog is not None and prog < 15.0:
        return f"中段观看深度（观看进度仅{prog}%，节奏拖沓或失焦）"
    if save_r is not None and save_r < rules["save_rate_pct"]["warn"]:
        return f"交付物与收藏钩子（收藏率仅{save_r}%，缺少可带走价值点）"
    if cmt_r is not None and cmt_r < rules["comment_rate_pct"]["warn"]:
        return f"评论互动缺口（评论率仅{cmt_r}%，补置顶低门槛提问可放大推流）"
    if ctr is not None and medians.get("cover_ctr_pct") and ctr < medians["cover_ctr_pct"] - 1.0:
        return "封面与标题（低于本号中位数，可升级视觉主体与标题钩子）"
    return "各项均衡优秀，可作为核心模板复制放大"


def compute_round_diff(prev_path: Optional[Path], current_baselines: dict, current_posts: list):
    if not prev_path or not prev_path.exists():
        return None
    prev = json.loads(prev_path.read_text(encoding="utf-8"))
    prev_b = prev.get("baselines") or {}
    prev_posts = prev.get("posts") or []

    def avg_views_of(posts_list):
        vals = [p["data"]["views"] for p in posts_list if p.get("data", {}).get("views") is not None]
        return round(sum(vals) / len(vals)) if vals else None

    prev_avg_v = avg_views_of(prev_posts)
    curr_avg_v = avg_views_of(current_posts)

    metrics = []
    specs = [
        ("avg_views", "篇均观看", "Avg Views", prev_avg_v, curr_avg_v, "", False),
        ("cover_ctr_pct", "封面 CTR 中位数", "Median Cover CTR", prev_b.get("cover_ctr_pct", {}).get("median"), current_baselines.get("cover_ctr_pct", {}).get("median"), "%", False),
        ("retention_5s_pct", "5 秒留存中位数", "Median 5s Retention", prev_b.get("retention_5s_pct", {}).get("median"), current_baselines.get("retention_5s_pct", {}).get("median"), "%", False),
        ("watch_progress_pct", "观看进度中位数", "Median Watch Depth", prev_b.get("watch_progress_pct", {}).get("median"), current_baselines.get("watch_progress_pct", {}).get("median"), "%", False),
        ("save_rate_pct", "收藏率中位数", "Median Save Rate", prev_b.get("save_rate_pct", {}).get("median"), current_baselines.get("save_rate_pct", {}).get("median"), "%", False),
        ("comment_rate_pct", "评论率中位数", "Median Comment Rate", prev_b.get("comment_rate_pct", {}).get("median"), current_baselines.get("comment_rate_pct", {}).get("median"), "%", False),
    ]
    improved = 0
    for key, zh, en, pv, cv, unit, rev in specs:
        delta = round(cv - pv, 2) if (pv is not None and cv is not None) else None
        better = None
        if delta is not None:
            better = (delta < 0) if rev else (delta > 0)
            if better:
                improved += 1
        metrics.append({
            "key": key,
            "label_zh": zh,
            "label_en": en,
            "prev": pv,
            "curr": cv,
            "delta": delta,
            "unit": unit,
            "improved": better,
        })

    return {
        "prev_post_count": prev.get("post_count"),
        "curr_post_count": len(current_posts),
        "improved_count": improved,
        "metrics": metrics,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input_path", type=Path, help="CSV or JSON file containing post records")
    parser.add_argument("--platform", default="xiaohongshu", choices=PLATFORMS)
    parser.add_argument("--niche", default="tutorial_tool", choices=NICHES)
    parser.add_argument("--previous", type=Path, help="Optional previous audit_result.json for v1 vs v2 round comparison")
    parser.add_argument("--output", type=Path, help="Optional JSON output path")
    args = parser.parse_args()

    rules, canonical_niche = get_benchmarks(args.platform, args.niche)
    raw_rows = load_rows(args.input_path)
    seen = set()
    audited = [audit_post(r, seen) for r in raw_rows]

    metric_pools = defaultdict(list)
    for item in audited:
        p = item["data"]
        for k in ("cover_ctr_pct", "exit_2s_pct", "retention_5s_pct", "completion_pct"):
            if p.get(k) is not None:
                metric_pools[k].append(p[k])
        for k, v in p["derived"].items():
            if v is not None:
                metric_pools[k].append(v)

    baselines = {}
    medians = {}
    for k, vals in metric_pools.items():
        med = round(median(vals), 2) if len(vals) >= 5 else None
        medians[k] = med
        baselines[k] = {
            "n": len(vals),
            "median": med,
            "min": min(vals) if vals else None,
            "max": max(vals) if vals else None,
            "domain_rule": rules.get(k),
            "account_grade_ready": len(vals) >= 5,
        }

    topic_groups = defaultdict(list)
    for item in audited:
        p = item["data"]
        grades = {}
        for k in rules:
            val = p.get(k) if k in p else p["derived"].get(k)
            rev = rules[k]["reverse"]
            grades[k] = {
                "value": val,
                "domain": grade_domain(val, k, rules),
                "vs_account_median": grade_relative(val, medians.get(k), reverse=rev),
            }
        item["grades"] = grades
        item["primary_bottleneck"] = locate_bottleneck(p, medians, rules)
        topic = p.get("topic_group") or p.get("topic") or "未分组"
        topic_groups[topic].append(p)

    topic_matrix = []
    for topic, group in topic_groups.items():
        views_list = [g["views"] for g in group if g["views"] is not None]
        ctr_list = [g["cover_ctr_pct"] for g in group if g["cover_ctr_pct"] is not None]
        ret5_list = [g["retention_5s_pct"] for g in group if g["retention_5s_pct"] is not None]
        save_list = [g["derived"]["save_rate_pct"] for g in group if g["derived"]["save_rate_pct"] is not None]
        topic_matrix.append({
            "topic_group": topic,
            "post_count": len(group),
            "avg_views": round(sum(views_list) / len(views_list)) if views_list else None,
            "total_views": int(sum(views_list)) if views_list else 0,
            "median_ctr_pct": round(median(ctr_list), 2) if ctr_list else None,
            "median_retention_5s_pct": round(median(ret5_list), 2) if ret5_list else None,
            "median_save_rate_pct": round(median(save_list), 2) if save_list else None,
            "post_ids": [g["post_id"] for g in group],
        })
    topic_matrix.sort(key=lambda x: x["avg_views"] or 0, reverse=True)

    round_diff = compute_round_diff(args.previous, baselines, audited)

    result = {
        "platform": args.platform,
        "niche": canonical_niche,
        "post_count": len(audited),
        "baselines": baselines,
        "round_diff": round_diff,
        "topic_matrix": topic_matrix,
        "posts": audited,
    }
    text = json.dumps(result, ensure_ascii=False, indent=2)
    if args.output:
        args.output.write_text(text + "\n", encoding="utf-8")
    else:
        print(text)


if __name__ == "__main__":
    main()
