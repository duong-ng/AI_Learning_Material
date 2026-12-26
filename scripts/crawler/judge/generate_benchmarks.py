#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Deterministic Benchmark, Test Suite & Ground Truth Generator
for all 47 practical Olympic AI problems in AI Olympiad VN.

Outputs:
  - platform/public/benchmarks/<slug>/test_input.<ext>
  - platform/public/benchmarks/<slug>/sample_submission.<ext>
  - platform/src/data/judge-specs.json           (public specs, no answers)
  - platform/src/data/judge-ground-truth.json    (server-only hidden answers)
  - scripts/crawler/judge/oracle_submissions/<slug>.<ext> (for local self-test)
"""

from __future__ import annotations

import collections
import csv
import hashlib
import io
import json
import math
import random
import sys
from pathlib import Path
from typing import Any, Dict, List, Tuple

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"d:\Study_AI\scripts\crawler")
PLATFORM = ROOT / "platform"
PUBLIC_BENCH_DIR = PLATFORM / "public" / "benchmarks"
SPECS_PATH = PLATFORM / "src" / "data" / "judge-specs.json"
GT_PATH = PLATFORM / "src" / "data" / "judge-ground-truth.json"
ORACLE_DIR = ROOT / "judge" / "oracle_submissions"

THEORY_ONLY_SLUGS = {
    "iaio-2024-scientific-theory-info-entropy",
    "iaio-2024-scientific-theory-pac-vc-dim",
    "iaio-2025-scientific-theory-optimization-adam",
}


def rng_for(slug: str) -> random.Random:
    seed = int(hashlib.sha256(slug.encode("utf-8")).hexdigest()[:8], 16)
    return random.Random(seed)


def to_csv(headers: List[str], rows: List[List[Any]]) -> str:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(headers)
    w.writerows(rows)
    return buf.getvalue()


def to_jsonl(items: List[Dict[str, Any]]) -> str:
    return "\n".join(json.dumps(it, ensure_ascii=False) for it in items) + "\n"


def clamp(v: float, lo: float, hi: float) -> float:
    return max(lo, min(hi, v))


def preview_text(text: str, max_lines: int = 8) -> str:
    lines = text.strip().splitlines()
    if len(lines) <= max_lines:
        return "\n".join(lines)
    return "\n".join(lines[:max_lines]) + f"\n... ({len(lines) - max_lines} dòng nữa)"


# ---------------------------------------------------------------------------
# Metric helpers (mirrors src/lib/judge-engine.ts identically)
# ---------------------------------------------------------------------------
def compute_macro_f1(y_true: List[str], y_pred: List[str], classes: List[str]) -> float:
    if not classes:
        return 0.0
    f1s = []
    for c in classes:
        tp = sum(1 for t, p in zip(y_true, y_pred) if t == c and p == c)
        fp = sum(1 for t, p in zip(y_true, y_pred) if t != c and p == c)
        fn = sum(1 for t, p in zip(y_true, y_pred) if t == c and p != c)
        prec = tp / (tp + fp) if (tp + fp) > 0 else 0.0
        rec = tp / (tp + fn) if (tp + fn) > 0 else 0.0
        f1 = (2 * prec * rec / (prec + rec)) if (prec + rec) > 0 else 0.0
        f1s.append(f1)
    return sum(f1s) / len(f1s)


def compute_balanced_accuracy(y_true: List[str], y_pred: List[str], classes: List[str]) -> float:
    recalls = []
    for c in classes:
        pos = sum(1 for t in y_true if t == c)
        if pos == 0:
            continue
        tp = sum(1 for t, p in zip(y_true, y_pred) if t == c and p == c)
        recalls.append(tp / pos)
    return sum(recalls) / len(recalls) if recalls else 0.0


def compute_roc_auc(y_true: List[int], y_score: List[float]) -> float:
    pairs = sorted(zip(y_score, y_true), key=lambda x: x[0])
    n_pos = sum(y_true)
    n_neg = len(y_true) - n_pos
    if n_pos == 0 or n_neg == 0:
        return 0.5
    # Average ranks for ties
    ranks = [0.0] * len(pairs)
    i = 0
    while i < len(pairs):
        j = i
        while j + 1 < len(pairs) and pairs[j + 1][0] == pairs[i][0]:
            j += 1
        avg_rank = (i + j) / 2.0 + 1.0
        for k in range(i, j + 1):
            ranks[k] = avg_rank
        i = j + 1
    sum_pos_ranks = sum(r for r, (_, y) in zip(ranks, pairs) if y == 1)
    return (sum_pos_ranks - n_pos * (n_pos + 1) / 2.0) / (n_pos * n_neg)


def compute_log_loss(y_true: List[int], y_prob: List[float]) -> float:
    eps = 1e-15
    total = 0.0
    for y, p in zip(y_true, y_prob):
        pc = clamp(p, eps, 1.0 - eps)
        total += -(y * math.log(pc) + (1 - y) * math.log(1.0 - pc))
    return total / len(y_true)


def box_iou(a: List[float], b: List[float]) -> float:
    ix1 = max(a[0], b[0])
    iy1 = max(a[1], b[1])
    ix2 = min(a[2], b[2])
    iy2 = min(a[3], b[3])
    iw = max(0.0, ix2 - ix1)
    ih = max(0.0, iy2 - iy1)
    inter = iw * ih
    area_a = max(0.0, a[2] - a[0]) * max(0.0, a[3] - a[1])
    area_b = max(0.0, b[2] - b[0]) * max(0.0, b[3] - b[1])
    union = area_a + area_b - inter
    return inter / union if union > 0 else 0.0


def compute_map50(gt_by_img: Dict[str, List[List[float]]], pred_by_img: Dict[str, List[List[float]]], num_classes: int) -> float:
    aps = []
    for cls in range(num_classes):
        total_gt = 0
        gt_cls: Dict[str, List[Tuple[List[float], bool]]] = {}
        for img_id, boxes in gt_by_img.items():
            cboxes = [[b[0], b[1], b[2], b[3]] for b in boxes if int(b[4]) == cls]
            if cboxes:
                gt_cls[img_id] = [(cb, False) for cb in cboxes]
                total_gt += len(cboxes)
        if total_gt == 0:
            continue
        preds = []
        for img_id, boxes in pred_by_img.items():
            for b in boxes:
                if int(b[4]) == cls:
                    preds.append((float(b[5]), img_id, [float(b[0]), float(b[1]), float(b[2]), float(b[3])]))
        preds.sort(key=lambda x: -x[0])
        tps = []
        fps = []
        for score, img_id, pb in preds:
            best_iou = 0.0
            best_idx = -1
            if img_id in gt_cls:
                for idx, (gb, used) in enumerate(gt_cls[img_id]):
                    if used:
                        continue
                    iou = box_iou(pb, gb)
                    if iou > best_iou:
                        best_iou = iou
                        best_idx = idx
            if best_iou >= 0.5 and best_idx >= 0:
                gb, _ = gt_cls[img_id][best_idx]
                gt_cls[img_id][best_idx] = (gb, True)
                tps.append(1.0)
                fps.append(0.0)
            else:
                tps.append(0.0)
                fps.append(1.0)
        # Compute AP via precision-recall envelope
        cum_tp = 0.0
        cum_fp = 0.0
        mrec = [0.0]
        mpre = [0.0]
        for tp, fp in zip(tps, fps):
            cum_tp += tp
            cum_fp += fp
            mrec.append(cum_tp / total_gt)
            mpre.append(cum_tp / (cum_tp + cum_fp))
        mrec.append(1.0)
        mpre.append(0.0)
        for i in range(len(mpre) - 2, -1, -1):
            mpre[i] = max(mpre[i], mpre[i + 1])
        ap = 0.0
        for i in range(1, len(mrec)):
            if mrec[i] != mrec[i - 1]:
                ap += (mrec[i] - mrec[i - 1]) * mpre[i]
        aps.append(ap)
    return sum(aps) / len(aps) if aps else 0.0


def rk4_pendulum(l: float, mu: float, F: float, t_F: float, t_max: float = 8.0, dt: float = 0.01) -> List[Tuple[float, float]]:
    g = 9.8
    theta = 0.65
    omega = 0.0
    t = 0.0
    res = []
    steps = int(round(t_max / dt))

    def deriv(ti: float, th: float, om: float) -> Tuple[float, float]:
        ext = F if ti >= t_F else 0.0
        alpha = -(g / l) * math.sin(th) - mu * om - (ext / l) * math.sin(th)
        return om, alpha

    for s in range(steps + 1):
        res.append((round(t, 4), theta))
        k1_th, k1_om = deriv(t, theta, omega)
        k2_th, k2_om = deriv(t + dt / 2, theta + dt * k1_th / 2, omega + dt * k1_om / 2)
        k3_th, k3_om = deriv(t + dt / 2, theta + dt * k2_th / 2, omega + dt * k2_om / 2)
        k4_th, k4_om = deriv(t + dt, theta + dt * k3_th, omega + dt * k3_om)
        theta += (dt / 6.0) * (k1_th + 2 * k2_th + 2 * k3_th + k4_th)
        omega += (dt / 6.0) * (k1_om + 2 * k2_om + 2 * k3_om + k4_om)
        t += dt
    return res


def bfs_robot_path(walls: List[List[int]], start: Tuple[int, int], pkg: Tuple[int, int], dst: Tuple[int, int]) -> List[int] | None:
    size = 8
    # 0=south(+r), 1=north(-r), 2=east(+c), 3=west(-c), 4=pickup, 5=dropoff
    moves = [(1, 0, 0), (-1, 0, 1), (0, 1, 2), (0, -1, 3)]
    init = (start[0], start[1], 0)
    q = collections.deque([(init, [])])
    seen = {init}
    wall_set = {(r, c) for r, c in walls}
    while q:
        (r, c, carrying), path = q.popleft()
        if carrying == 1 and (r, c) == dst:
            return path + [5]
        if carrying == 0 and (r, c) == pkg:
            nxt = (r, c, 1)
            if nxt not in seen:
                seen.add(nxt)
                q.append((nxt, path + [4]))
        for dr, dc, act in moves:
            nr, nc = r + dr, c + dc
            if 0 <= nr < size and 0 <= nc < size and (nr, nc) not in wall_set:
                nxt = (nr, nc, carrying)
                if nxt not in seen:
                    seen.add(nxt)
                    q.append((nxt, path + [act]))
    return None


def make_noisy_pred_labels(rng: random.Random, labels: List[str], classes: List[str], correct_prob: float) -> List[str]:
    out = []
    for y in labels:
        if rng.random() < correct_prob:
            out.append(y)
        else:
            choices = [c for c in classes if c != y]
            out.append(rng.choice(choices))
    return out


# ---------------------------------------------------------------------------
# Builder registry
# ---------------------------------------------------------------------------
specs: Dict[str, Any] = {}
gts: Dict[str, Any] = {}


def register(
    slug: str,
    spec: Dict[str, Any],
    gt: Dict[str, Any],
    test_filename: str,
    test_content: str,
    sample_filename: str,
    sample_content: str,
    oracle_content: str,
) -> None:
    pdir = PUBLIC_BENCH_DIR / slug
    pdir.mkdir(parents=True, exist_ok=True)
    (pdir / test_filename).write_text(test_content, encoding="utf-8")
    (pdir / sample_filename).write_text(sample_content, encoding="utf-8")

    ORACLE_DIR.mkdir(parents=True, exist_ok=True)
    (ORACLE_DIR / f"{slug}__{sample_filename}").write_text(oracle_content, encoding="utf-8")

    spec["slug"] = slug
    spec["testInputPath"] = f"/benchmarks/{slug}/{test_filename}"
    spec["sampleSubmissionPath"] = f"/benchmarks/{slug}/{sample_filename}"
    spec["testFilename"] = test_filename
    spec["sampleFilename"] = sample_filename
    spec["samplePreview"] = preview_text(sample_content, 8)
    specs[slug] = spec
    gts[slug] = gt


# ---------------------------------------------------------------------------
# 1. ACCURACY FAMILY (6 problems)
# ---------------------------------------------------------------------------
def build_accuracy_csv(
    slug: str,
    metric_name: str,
    id_col: str,
    target_col: str,
    classes: List[str],
    test_headers: List[str],
    test_rows: List[List[Any]],
    y_true: List[str],
    baseline_acc_target: float,
    formula_latex: str,
    schema_hint: str,
    source_note: str,
    format_notes: str = "",
) -> None:
    rng = rng_for(slug + "_base")
    ids = [str(r[0]) for r in test_rows]
    y_base = make_noisy_pred_labels(rng, y_true, classes, baseline_acc_target)
    base_acc = sum(1 for a, b in zip(y_true, y_base) if a == b) / len(y_true)
    register(
        slug=slug,
        spec={
            "family": "accuracy",
            "metricName": metric_name,
            "direction": "higher",
            "formulaLatex": formula_latex,
            "submissionFormat": "csv",
            "acceptedExtensions": [".csv", ".zip"],
            "requiredColumns": [id_col, target_col],
            "schemaDescription": schema_hint,
            "notes": format_notes,
            "sourceNote": source_note,
            "testCount": len(ids),
            "baselineScore": round(base_acc * 100.0, 2),
            "targetScore": 100.0,
        },
        gt={
            "family": "accuracy",
            "idCol": id_col,
            "targetCol": target_col,
            "classes": classes,
            "labels": {i: y for i, y in zip(ids, y_true)},
        },
        test_filename="test_input.csv",
        test_content=to_csv(test_headers, test_rows),
        sample_filename="sample_submission.csv",
        sample_content=to_csv([id_col, target_col], [[i, y] for i, y in zip(ids, y_base)]),
        oracle_content=to_csv([id_col, target_col], [[i, y] for i, y in zip(ids, y_true)]),
    )


def build_all_accuracy() -> None:
    # aicc-round1-defected-nuts
    rng = rng_for("aicc-round1-defected-nuts")
    rows, ys = [], []
    for k in range(60):
        y = 1 if rng.random() < 0.45 else 0
        sr = round(rng.gauss(0.72 if y else 0.25, 0.14), 4)
        cr = round(max(0.0, rng.gauss(3.2 if y else 0.4, 1.1)), 4)
        cd = round(rng.gauss(0.65 if y else 0.18, 0.15), 4)
        sym = round(clamp(rng.gauss(0.55 if y else 0.90, 0.12), 0, 1), 4)
        ec = round(rng.gauss(0.78 if y else 0.32, 0.14), 4)
        rows.append([f"nut_{k:04d}", sr, cr, cd, sym, ec])
        ys.append(str(y))
    build_accuracy_csv(
        "aicc-round1-defected-nuts",
        "Accuracy",
        "id",
        "label",
        ["0", "1"],
        ["id", "surface_roughness", "crack_length_mm", "color_delta", "symmetry_score", "edge_contrast"],
        rows,
        ys,
        0.78,
        r"$$\text{Accuracy} = \frac{1}{N} \sum_{i=1}^{N} \mathbb{1}[\hat{y}_i = y_i]$$",
        "CSV gồm 2 cột `id,label` (`label` ∈ `{0, 1}`, với `1` là hạt lỗi, `0` là hạt đạt chuẩn).",
        "Bộ test tổng hợp mô phỏng đúng đặc trưng kiểm tra khuyết tật công nghiệp (AICC Round 1).",
    )

    # aicc-round3-drawn-apart
    rng = rng_for("aicc-round3-drawn-apart")
    domains = ["sketch", "clipart", "painting", "quickdraw"]
    rows, ys = [], []
    for k in range(80):
        y = k % 10
        dom = rng.choice(domains)
        shift = domains.index(dom) * 0.08
        rows.append([
            f"draw_{k:04d}", dom,
            round(0.15 + 0.07 * y + shift + rng.gauss(0, 0.05), 4),
            round(0.7 + 0.12 * (y % 5) + rng.gauss(0, 0.08), 4),
            round(1.2 + 0.25 * y - shift + rng.gauss(0, 0.12), 4),
            round(math.sin(y * 0.6) + shift + rng.gauss(0, 0.15), 4),
            round(math.cos(y * 0.6) + rng.gauss(0, 0.15), 4),
        ])
        ys.append(str(y))
    build_accuracy_csv(
        "aicc-round3-drawn-apart",
        "Accuracy",
        "id",
        "label",
        [str(i) for i in range(10)],
        ["id", "domain", "stroke_density", "aspect_ratio", "contour_entropy", "edge_hist_0", "edge_hist_1"],
        rows,
        ys,
        0.66,
        r"$$\text{Accuracy} = \frac{1}{N} \sum_{i=1}^{N} \mathbb{1}[\hat{y}_i = y_i]$$",
        "CSV gồm 2 cột `id,label` (`label` ∈ `{0..9}` đại diện 10 lớp đối tượng DomainNet).",
        "Bộ test tổng hợp đa miền (sketch/clipart/painting/quickdraw) mô phỏng đúng AICC Round 3 Drawn Apart.",
    )

    # ioai-2025-scientific-antique (5D two-moons clusters!)
    rng = rng_for("ioai-2025-scientific-antique")
    rows, ys = [], []
    for k in range(80):
        y = k % 2
        t = rng.uniform(0, math.pi)
        if y == 0:
            x1, x2 = math.cos(t), math.sin(t)
        else:
            x1, x2 = 1.0 - math.cos(t), 0.5 - math.sin(t)
        x1 += rng.gauss(0, 0.08)
        x2 += rng.gauss(0, 0.08)
        x3 = round(0.4 * x1 - 0.3 * x2 + rng.gauss(0, 0.25), 5)
        x4 = round(0.2 * x2 + rng.gauss(0, 0.3), 5)
        x5 = round(-0.25 * x1 + rng.gauss(0, 0.3), 5)
        rows.append([f"art_{k:04d}", round(x1, 5), round(x2, 5), x3, x4, x5])
        ys.append(str(y))
    build_accuracy_csv(
        "ioai-2025-scientific-antique",
        "Accuracy",
        "id",
        "label",
        ["0", "1"],
        ["id", "x1", "x2", "x3", "x4", "x5"],
        rows,
        ys,
        0.74,
        r"$$\text{Accuracy} = \frac{1}{N} \sum_{i=1}^{N} \mathbb{1}[\hat{y}_i = y_i]$$",
        "CSV gồm 2 cột `id,label` (`0` = real, `1` = fake).",
        "Dữ liệu 5D cấu trúc two-moons đúng mô tả đề gốc IOAI 2025 Antique.",
    )

    # noai-2024-finals-basketball-shooting
    rng = rng_for("noai-2024-finals-basketball-shooting")
    rows, ys = [], []
    for k in range(100):
        lx = round(rng.uniform(-1.0, 1.0), 4)
        ly = round(rng.uniform(-0.2, 1.2), 4)
        mr = round(rng.uniform(0.0, 1.0), 4)
        sd = round(math.sqrt(lx * lx + ly * ly), 4)
        logit = 0.85 - 1.55 * sd + 0.35 * (1.0 - mr)
        prob = 1.0 / (1.0 + math.exp(-logit))
        y = 1 if rng.random() < prob else 0
        rows.append([f"shot_{k:04d}", lx, ly, mr, sd])
        ys.append(str(y))
    build_accuracy_csv(
        "noai-2024-finals-basketball-shooting",
        "Accuracy (NOAI 2024)",
        "id",
        "shot_made_flag",
        ["0", "1"],
        ["id", "loc_x", "loc_y", "minutes_remaining", "shot_distance"],
        rows,
        ys,
        0.58,
        r"$$\text{Accuracy} = \frac{1}{N} \sum_{i=1}^{N} \mathbb{1}[\widehat{\text{shot}}_i = \text{shot}_i]$$",
        "CSV gồm 2 cột `id,shot_made_flag` (`0` = trượt, `1` = vào rổ). Lưu ý: trên đề gốc NOAI, bài còn ràng buộc kiến trúc ≤ 3 lớp Linear, mỗi lớp ≤ 8 neuron.",
        "Bộ test mô phỏng đúng biến `loc_x, loc_y, minutes_remaining, shot_distance` của NOAI 2024.",
    )

    # noai-2024-finals-real-or-fake-image
    rng = rng_for("noai-2024-finals-real-or-fake-image")
    rows, ys = [], []
    for k in range(80):
        y = k % 2  # 0=real (cifar), 1=fake (uvit)
        rows.append([
            f"img_{k:04d}",
            round(rng.gauss(0.32 if y else 0.72, 0.14), 4),
            round(rng.gauss(0.84 if y else 0.62, 0.10), 4),
            round(rng.gauss(-2.3 if y else -1.6, 0.25), 4),
            round(rng.gauss(0.18 if y else 0.51, 0.12), 4),
            round(rng.gauss(0.42 if y else 0.68, 0.13), 4),
        ])
        ys.append(str(y))
    build_accuracy_csv(
        "noai-2024-finals-real-or-fake-image",
        "Accuracy (Real vs Fake)",
        "id",
        "label",
        ["0", "1"],
        ["id", "hf_energy", "color_corr", "fft_slope", "noise_residual", "patch_var"],
        rows,
        ys,
        0.79,
        r"$$\text{Accuracy} = \frac{1}{N} \sum_{i=1}^{N} \mathbb{1}[\hat{y}_i = y_i]$$",
        "CSV gồm 2 cột `id,label` (`0` = ảnh thật CIFAR, `1` = ảnh giả UViT Diffusion).",
        "Bộ test mô phỏng đúng quy ước nhãn 0/1 của NOAI 2024 Real or Fake Image.",
    )

    # ioai-2025-scientific-restroom (matching cropped -> opposite-gender same-restroom uncropped)
    rng = rng_for("ioai-2025-scientific-restroom")
    cropped = []
    uncropped = []
    gt_map = {}
    for r_idx in range(15):
        base_rgb = [round(rng.uniform(0.1, 0.9), 3) for _ in range(3)]
        m_id = f"uncrop_R{r_idx:02d}_M"
        f_id = f"uncrop_R{r_idx:02d}_F"
        uncropped.append({
            "id": m_id,
            "gender": "M",
            "color_hist": [round(clamp(c + rng.gauss(0, 0.03), 0, 1), 4) for c in base_rgb],
        })
        uncropped.append({
            "id": f_id,
            "gender": "F",
            "color_hist": [round(clamp(c + rng.gauss(0, 0.03), 0, 1), 4) for c in base_rgb],
        })
        c_m = f"crop_{r_idx * 2:02d}"
        c_f = f"crop_{r_idx * 2 + 1:02d}"
        cropped.append({
            "id": c_m,
            "gender": "M",
            "color_hist": [round(clamp(c + rng.gauss(0, 0.04), 0, 1), 4) for c in base_rgb],
        })
        cropped.append({
            "id": c_f,
            "gender": "F",
            "color_hist": [round(clamp(c + rng.gauss(0, 0.04), 0, 1), 4) for c in base_rgb],
        })
        gt_map[c_m] = f_id
        gt_map[c_f] = m_id
    rng.shuffle(uncropped)
    all_u_ids = [u["id"] for u in uncropped]
    base_rows = []
    correct_b = 0
    for c in cropped:
        # Baseline: match closest color histogram ignoring exact tie noise -> ~70%
        if rng.random() < 0.70:
            pred = gt_map[c["id"]]
            correct_b += 1
        else:
            pred = rng.choice([u for u in all_u_ids if u != gt_map[c["id"]]])
        base_rows.append([c["id"], pred])
    register(
        slug="ioai-2025-scientific-restroom",
        spec={
            "family": "accuracy",
            "metricName": "Exact Match Accuracy",
            "direction": "higher",
            "formulaLatex": r"$$\text{Accuracy} = \frac{1}{N} \sum_{i=1}^{N} \mathbb{1}[\widehat{\text{match}}_i = \text{match}_i]$$",
            "submissionFormat": "csv",
            "acceptedExtensions": [".csv", ".zip"],
            "requiredColumns": ["cropped_id", "matched_uncropped_id"],
            "schemaDescription": "CSV gồm 2 cột `cropped_id,matched_uncropped_id` ghép mỗi ảnh biển hiệu đã cắt với ảnh biển hiệu chưa cắt **cùng phòng vệ sinh** và **khác giới tính**.",
            "sourceNote": "Mô phỏng đúng bài toán ghép color-histogram IOAI 2025 Restroom (15 phòng vệ sinh, 30 ảnh cropped & 30 ảnh uncropped).",
            "testCount": len(cropped),
            "baselineScore": round(correct_b / len(cropped) * 100.0, 2),
            "targetScore": 100.0,
        },
        gt={
            "family": "accuracy",
            "idCol": "cropped_id",
            "targetCol": "matched_uncropped_id",
            "classes": all_u_ids,
            "labels": gt_map,
        },
        test_filename="test_input.json",
        test_content=json.dumps({"cropped": cropped, "uncropped": uncropped}, ensure_ascii=False, indent=2),
        sample_filename="sample_submission.csv",
        sample_content=to_csv(["cropped_id", "matched_uncropped_id"], base_rows),
        oracle_content=to_csv(["cropped_id", "matched_uncropped_id"], [[k, v] for k, v in gt_map.items()]),
    )


# ---------------------------------------------------------------------------
# 2. MACRO F1 FAMILY (6 problems)
# ---------------------------------------------------------------------------
def build_macro_f1_csv(
    slug: str,
    id_col: str,
    target_col: str,
    classes: List[str],
    test_headers: List[str],
    test_rows: List[List[Any]],
    y_true: List[str],
    baseline_prob: float,
    source_note: str,
    extra_gt: Dict[str, Any] | None = None,
    metric_name: str = "Macro F1",
) -> None:
    rng = rng_for(slug + "_base")
    ids = [str(r[0]) for r in test_rows]
    y_base = make_noisy_pred_labels(rng, y_true, classes, baseline_prob)
    base_f1 = compute_macro_f1(y_true, y_base, classes)
    gt_obj = {
        "family": "macro_f1",
        "idCol": id_col,
        "targetCol": target_col,
        "classes": classes,
        "labels": {i: y for i, y in zip(ids, y_true)},
    }
    if extra_gt:
        gt_obj.update(extra_gt)
    register(
        slug=slug,
        spec={
            "family": "macro_f1",
            "metricName": metric_name,
            "direction": "higher",
            "formulaLatex": r"$$\text{Macro F1} = \frac{1}{|C|} \sum_{c \in C} \frac{2 \cdot \text{TP}_c}{2\cdot \text{TP}_c + \text{FP}_c + \text{FN}_c}$$",
            "submissionFormat": "csv",
            "acceptedExtensions": [".csv", ".zip"],
            "requiredColumns": [id_col, target_col],
            "schemaDescription": f"CSV gồm 2 cột `{id_col},{target_col}`. Nhãn hợp lệ: {', '.join(f'`{c}`' for c in classes)}.",
            "sourceNote": source_note,
            "testCount": len(ids),
            "baselineScore": round(base_f1 * 100.0, 2),
            "targetScore": 100.0,
        },
        gt=gt_obj,
        test_filename="test_input.csv",
        test_content=to_csv(test_headers, test_rows),
        sample_filename="sample_submission.csv",
        sample_content=to_csv([id_col, target_col], [[i, y] for i, y in zip(ids, y_base)]),
        oracle_content=to_csv([id_col, target_col], [[i, y] for i, y in zip(ids, y_true)]),
    )


def build_all_macro_f1() -> None:
    # aicc-round1-is-that-audio
    scenes = ["airport", "bus", "metro", "park", "public_square", "shopping_mall", "street_pedestrian", "street_traffic", "tram", "metro_station"]
    rng = rng_for("aicc-round1-is-that-audio")
    rows, ys = [], []
    for k in range(60):
        ci = k % len(scenes)
        rows.append([
            f"aud_{k:04d}",
            round(rng.gauss(-20 + ci * 2.1, 1.5), 3),
            round(rng.gauss(800 + ci * 260, 120), 2),
            round(rng.gauss(0.05 + ci * 0.015, 0.01), 4),
            round(rng.gauss(2200 + ci * 300, 150), 2),
        ])
        ys.append(scenes[ci])
    build_macro_f1_csv(
        "aicc-round1-is-that-audio", "id", "label", scenes,
        ["id", "mfcc_mean", "spectral_centroid", "zcr", "spectral_rolloff"],
        rows, ys, 0.65,
        "Bộ test đặc trưng âm học tổng hợp 10 bối cảnh âm thanh (AICC Round 1).",
    )

    # aicc-round3-sound-of-nature
    species = [f"species_{i:02d}" for i in range(12)]
    rng = rng_for("aicc-round3-sound-of-nature")
    rows, ys = [], []
    for k in range(72):
        ci = k % len(species)
        rows.append([
            f"bio_{k:04d}",
            round(rng.gauss(1200 + ci * 420, 110), 2),
            round(rng.gauss(300 + ci * 55, 40), 2),
            round(rng.gauss(0.12 + 0.03 * ci, 0.02), 4),
            round(rng.gauss(1.5 + 0.25 * (ci % 6), 0.15), 3),
        ])
        ys.append(species[ci])
    build_macro_f1_csv(
        "aicc-round3-sound-of-nature", "id", "species", species,
        ["id", "peak_freq_hz", "bandwidth_hz", "call_duty_cycle", "duration_sec"],
        rows, ys, 0.62,
        "Bộ test tổng hợp 12 loài sinh học (AICC Round 3 Sound of Nature).",
    )

    # ioai-2024-scientific-athome-cipher-nlp
    rng = rng_for("ioai-2024-scientific-athome-cipher-nlp")
    alphabets = ["zxq", "vbn", "mkl", "pqr", "wty", "ghj"]
    rows, ys = [], []
    for k in range(60):
        ci = k % 6
        toks = [alphabets[ci] + rng.choice(["a", "e", "o", "i"]) + str(rng.randint(1, 9)) for _ in range(6)]
        if rng.random() < 0.25:
            toks[rng.randint(0, 5)] = rng.choice(alphabets) + "u0"
        rows.append([f"cip_{k:04d}", " ".join(toks)])
        ys.append(str(ci))
    build_macro_f1_csv(
        "ioai-2024-scientific-athome-cipher-nlp", "id", "label", [str(i) for i in range(6)],
        ["id", "cipher_text"],
        rows, ys, 0.70,
        "Chuỗi ký tự mật mã tổng hợp 6 nhóm ngữ pháp (IOAI 2024 At-Home Cipher NLP).",
    )

    # ioai-2024-scientific-nlp-help-bobai (5 old + 2 new dialects)
    rng = rng_for("ioai-2024-scientific-nlp-help-bobai")
    classes = [str(i) for i in range(7)]
    rows, ys = [], []
    for k in range(70):
        ci = k % 7
        rows.append([
            f"dlg_{k:04d}",
            round(rng.gauss(0.2 + ci * 0.14, 0.06), 4),
            round(rng.gauss(1.1 - ci * 0.12, 0.06), 4),
            round(rng.gauss(ci * 0.35, 0.18), 4),
            round(rng.gauss(0.5 + math.sin(ci), 0.15), 4),
        ])
        ys.append(str(ci))
    build_macro_f1_csv(
        "ioai-2024-scientific-nlp-help-bobai", "id", "label", classes,
        ["id", "embed_0", "embed_1", "embed_2", "embed_3"],
        rows, ys, 0.68,
        "Bộ test 7 phương ngữ (5 lớp cũ 0..4 và 2 lớp mới 5..6) đúng bài IOAI 2024 Help BOBAI.",
        extra_gt={"oldClasses": ["0", "1", "2", "3", "4"], "newClasses": ["5", "6"]},
    )

    # noai-2024-finals-news-classification (exact 4 classes!)
    cats = ["business", "entertainment", "sport", "tech"]
    templates = {
        "business": [
            "central bank raises interest rate amid quarterly inflation report",
            "global markets rally as corporate earnings beat analyst forecasts",
            "merger deal valued at billions reshapes regional banking sector",
            "oil prices stabilize following supply chain logistics agreement",
        ],
        "entertainment": [
            "award winning director premieres sci fi drama at film festival",
            "pop album tops streaming charts in opening weekend worldwide",
            "broadway musical revives classic story with modern stage design",
            "streaming studio orders second season of mystery thriller series",
        ],
        "sport": [
            "striker scores late winner to seal championship trophy victory",
            "olympic sprinter breaks world record in hundred meter final",
            "tennis seed advances in straight sets during tournament opener",
            "basketball team clinches playoff berth with strong fourth quarter",
        ],
        "tech": [
            "new neural chip accelerates transformer inference with lower power",
            "open source compiler release cuts cloud build latency sharply",
            "researchers unveil quantum error correction milestone in lab test",
            "browser security patch addresses critical memory sandbox flaw",
        ],
    }
    rng = rng_for("noai-2024-finals-news-classification")
    rows, ys = [], []
    for k in range(60):
        c = cats[k % 4]
        base = rng.choice(templates[c])
        extra = rng.choice(templates[c]).split()[:3]
        rows.append([f"news_{k:04d}", f"{base} {' '.join(extra)}"])
        ys.append(c)
    build_macro_f1_csv(
        "noai-2024-finals-news-classification", "id", "category", cats,
        ["id", "text"],
        rows, ys, 0.78,
        "Bộ test 4 chủ đề chính xác (`business, entertainment, sport, tech`) của NOAI 2024 News Classification.",
    )

    # roai-2025-national-byzantine-music
    neumes = ["ison", "oligon", "petaste", "kentemata", "apostrophos", "hyporrhoe", "klasmas", "gorgon"]
    rng = rng_for("roai-2025-national-byzantine-music")
    rows, ys = [], []
    for k in range(64):
        ci = k % len(neumes)
        rows.append([
            f"neume_{k:04d}",
            round(rng.gauss(0.2 + ci * 0.1, 0.05), 4),
            round(rng.gauss(0.5 + (ci % 4) * 0.2, 0.08), 4),
            round(rng.gauss(0.15 + (ci % 3) * 0.22, 0.06), 4),
            round(rng.gauss(0.35 + (ci // 4) * 0.4, 0.07), 4),
        ])
        ys.append(neumes[ci])
    build_macro_f1_csv(
        "roai-2025-national-byzantine-music", "id", "neume_class", neumes,
        ["id", "ink_density", "stroke_curvature", "aspect_ratio", "vertical_proj_peak"],
        rows, ys, 0.67,
        "Bộ test 8 ký hiệu âm nhạc Byzantine cổ mô phỏng ROAI 2025 National Round.",
    )


# ---------------------------------------------------------------------------
# 3. IOAI 2026 TASK 1 — OLD/NEW 50-50 ACCURACY
# ---------------------------------------------------------------------------
def build_ioai_2026_task1() -> None:
    slug = "ioai-2026-athome-task-1"
    rng = rng_for(slug)
    old_classes = [str(i) for i in range(16)]
    new_classes = [str(i) for i in range(16, 29)]
    all_classes = old_classes + new_classes
    rows, ys = [], []
    for k in range(87):  # 3 samples per class across 29 classes
        ci = k % 29
        group = "old" if ci < 16 else "new"
        rows.append([
            f"clip_{k:04d}",
            group,
            round(rng.gauss(ci * 0.35, 0.18), 4),
            round(rng.gauss(math.sin(ci * 0.5), 0.14), 4),
            round(rng.gauss(math.cos(ci * 0.5), 0.14), 4),
            round(rng.gauss(0.5 + 0.02 * ci, 0.08), 4),
        ])
        ys.append(str(ci))
    # Baseline mimics naive fine-tuning (strong on new, weaker forgetting on old)
    brng = rng_for(slug + "_base")
    y_base = []
    for y in ys:
        ci = int(y)
        if ci < 16:
            y_base.append(y if brng.random() < 0.45 else brng.choice(new_classes))
        else:
            y_base.append(y if brng.random() < 0.80 else brng.choice(new_classes))
    old_acc = sum(1 for t, p in zip(ys, y_base) if int(t) < 16 and t == p) / sum(1 for t in ys if int(t) < 16)
    new_acc = sum(1 for t, p in zip(ys, y_base) if int(t) >= 16 and t == p) / sum(1 for t in ys if int(t) >= 16)
    base_score = 0.5 * old_acc + 0.5 * new_acc
    ids = [r[0] for r in rows]
    register(
        slug=slug,
        spec={
            "family": "old_new_accuracy",
            "metricName": "50/50 Old-New Accuracy",
            "direction": "higher",
            "formulaLatex": r"$$\text{Score} = \frac{1}{2}\,\text{Acc}_{\text{old}} + \frac{1}{2}\,\text{Acc}_{\text{new}}$$",
            "submissionFormat": "csv",
            "acceptedExtensions": [".csv", ".zip"],
            "requiredColumns": ["clip_id", "label"],
            "schemaDescription": "CSV gồm 2 cột `clip_id,label` (`label` ∈ `{0..28}`: `0..15` là 16 lớp âm thanh cũ, `16..28` là 13 lớp âm thanh mới).",
            "sourceNote": "Áp dụng đúng công thức 50/50 của IOAI 2026 At-Home Task 1 (Operation Night Watch, 29 lớp AST).",
            "testCount": len(ids),
            "baselineScore": round(base_score * 100.0, 2),
            "targetScore": 100.0,
        },
        gt={
            "family": "old_new_accuracy",
            "idCol": "clip_id",
            "targetCol": "label",
            "oldClasses": old_classes,
            "newClasses": new_classes,
            "labels": {i: y for i, y in zip(ids, ys)},
        },
        test_filename="test_input.csv",
        test_content=to_csv(["clip_id", "hint_group", "ast_emb_0", "ast_emb_1", "ast_emb_2", "energy"], rows),
        sample_filename="sample_submission.csv",
        sample_content=to_csv(["clip_id", "label"], [[i, y] for i, y in zip(ids, y_base)]),
        oracle_content=to_csv(["clip_id", "label"], [[i, y] for i, y in zip(ids, ys)]),
    )


# ---------------------------------------------------------------------------
# 4. ROC-AUC & LOG-LOSS & SCALED BALANCED ACCURACY (6 problems)
# ---------------------------------------------------------------------------
def build_prob_problems() -> None:
    # aicc-round2-face-matching (ROC-AUC)
    rng = rng_for("aicc-round2-face-matching")
    rows, ys, base_p = [], [], []
    for k in range(80):
        y = 1 if k % 2 == 0 else 0
        cos_sim = round(clamp(rng.gauss(0.74 if y else 0.28, 0.16), -1, 1), 4)
        l2 = round(max(0.0, rng.gauss(0.65 if y else 1.22, 0.18)), 4)
        rows.append([f"pair_{k:04d}", cos_sim, l2])
        ys.append(y)
        base_p.append(round(clamp(0.5 + 0.45 * cos_sim + rng.gauss(0, 0.12), 0.01, 0.99), 4))
    ids = [r[0] for r in rows]
    auc = compute_roc_auc(ys, base_p)
    register(
        slug="aicc-round2-face-matching",
        spec={
            "family": "roc_auc",
            "metricName": "ROC-AUC",
            "direction": "higher",
            "formulaLatex": r"$$\text{AUC} = \mathbb{P}(s(x^+) > s(x^-))$$",
            "submissionFormat": "csv",
            "acceptedExtensions": [".csv", ".zip"],
            "requiredColumns": ["pair_id", "probability"],
            "schemaDescription": "CSV gồm 2 cột `pair_id,probability` với `probability` ∈ `[0, 1]` (xác suất hai ảnh cùng người).",
            "sourceNote": "Bộ test tổng hợp 80 cặp khuôn mặt (AICC Round 2 Face Matching).",
            "testCount": len(ids),
            "baselineScore": round(auc * 100.0, 2),
            "targetScore": 100.0,
        },
        gt={"family": "roc_auc", "idCol": "pair_id", "targetCol": "probability", "labels": {i: y for i, y in zip(ids, ys)}},
        test_filename="test_input.csv",
        test_content=to_csv(["pair_id", "cosine_sim", "l2_dist"], rows),
        sample_filename="sample_submission.csv",
        sample_content=to_csv(["pair_id", "probability"], [[i, p] for i, p in zip(ids, base_p)]),
        oracle_content=to_csv(["pair_id", "probability"], [[i, float(y)] for i, y in zip(ids, ys)]),
    )

    # polish-oai-2025-stage1-hallucination-detection (ROC-AUC)
    rng = rng_for("polish-oai-2025-stage1-hallucination-detection")
    items, ys, base_p = [], [], []
    for k in range(60):
        y = 1 if k % 2 == 0 else 0  # 1=true (factual), 0=hallucination
        lp = round(rng.gauss(-0.18 if y else -0.78, 0.22), 4)
        agree = round(clamp(rng.gauss(0.86 if y else 0.34, 0.16), 0, 1), 4)
        items.append({
            "id": f"hal_{k:04d}",
            "question": f"Sample factual question #{k + 1} regarding science or history?",
            "answer": "Consistent verified statement." if y else "Unverified fabricated claim.",
            "supporting_answers": [
                "<answer>Consistent verified statement.</answer>" if (y or j == 0) else f"<answer>Contradictory variant {j}.</answer>"
                for j in range(4)
            ],
            "mean_logprob": lp,
            "lexical_agreement": agree,
        })
        ys.append(y)
        base_p.append(round(clamp(0.5 * agree + 0.35 * (lp + 1.0) + rng.gauss(0, 0.1), 0.01, 0.99), 4))
    ids = [it["id"] for it in items]
    auc = compute_roc_auc(ys, base_p)
    register(
        slug="polish-oai-2025-stage1-hallucination-detection",
        spec={
            "family": "roc_auc",
            "metricName": "ROC-AUC (0–100 pts)",
            "direction": "higher",
            "formulaLatex": r"$$\text{Score} = 100 \times \text{ROC-AUC}(y, \hat{p})$$",
            "submissionFormat": "csv",
            "acceptedExtensions": [".csv", ".zip"],
            "requiredColumns": ["id", "prob_true"],
            "schemaDescription": "CSV gồm 2 cột `id,prob_true` (`prob_true` ∈ `[0, 1]`, xác suất câu trả lời là **chính xác / không hallucinate**).",
            "sourceNote": "Cấu trúc JSON gồm `question, answer, supporting_answers` đúng Polish OAI 2025 Stage 1 Hallucination Detection.",
            "testCount": len(ids),
            "baselineScore": round(auc * 100.0, 2),
            "targetScore": 100.0,
        },
        gt={"family": "roc_auc", "idCol": "id", "targetCol": "prob_true", "labels": {i: y for i, y in zip(ids, ys)}},
        test_filename="test_input.json",
        test_content=json.dumps(items, ensure_ascii=False, indent=2),
        sample_filename="sample_submission.csv",
        sample_content=to_csv(["id", "prob_true"], [[i, p] for i, p in zip(ids, base_p)]),
        oracle_content=to_csv(["id", "prob_true"], [[i, float(y)] for i, y in zip(ids, ys)]),
    )

    # roai-2025-national-human-vs-ai-text (ROC-AUC)
    rng = rng_for("roai-2025-national-human-vs-ai-text")
    human_snips = [
        "Honestly, I hesitated before writing down that note because the room sounded odd.",
        "When we visited the old harbor last autumn, half the benches had wet paint.",
        "My cousin insisted on taking the narrow trail despite the clouds gathering fast.",
    ]
    ai_snips = [
        "In conclusion, it is crucial to note that leveraging synergies enhances overall outcomes.",
        "Furthermore, this comprehensive framework seamlessly integrates multifaceted paradigms.",
        "Notably, optimizing stakeholder alignment plays a pivotal role in sustainable growth.",
    ]
    rows, ys, base_p = [], [], []
    for k in range(60):
        y = k % 2  # 1=AI, 0=human
        lang = rng.choice(["en", "ro", "vi"])
        txt = rng.choice(ai_snips if y else human_snips)
        burst = round(rng.gauss(0.28 if y else 0.72, 0.14), 4)
        rows.append([f"txt_{k:04d}", lang, burst, txt])
        ys.append(y)
        base_p.append(round(clamp((1.0 - burst) + rng.gauss(0, 0.15), 0.01, 0.99), 4))
    ids = [r[0] for r in rows]
    auc = compute_roc_auc(ys, base_p)
    register(
        slug="roai-2025-national-human-vs-ai-text",
        spec={
            "family": "roc_auc",
            "metricName": "ROC-AUC",
            "direction": "higher",
            "formulaLatex": r"$$\text{AUC} = \text{ROC-AUC}(y_{\text{AI}}, \hat{p}_{\text{AI}})$$",
            "submissionFormat": "csv",
            "acceptedExtensions": [".csv", ".zip"],
            "requiredColumns": ["id", "prob_ai"],
            "schemaDescription": "CSV gồm 2 cột `id,prob_ai` (`prob_ai` ∈ `[0, 1]`, xác suất văn bản do LLM sinh ra).",
            "sourceNote": "Bộ test đa ngôn ngữ mô phỏng ROAI 2025 National Round (Human vs AI Text).",
            "testCount": len(ids),
            "baselineScore": round(auc * 100.0, 2),
            "targetScore": 100.0,
        },
        gt={"family": "roc_auc", "idCol": "id", "targetCol": "prob_ai", "labels": {i: y for i, y in zip(ids, ys)}},
        test_filename="test_input.csv",
        test_content=to_csv(["id", "lang", "burstiness", "text"], rows),
        sample_filename="sample_submission.csv",
        sample_content=to_csv(["id", "prob_ai"], [[i, p] for i, p in zip(ids, base_p)]),
        oracle_content=to_csv(["id", "prob_ai"], [[i, float(y)] for i, y in zip(ids, ys)]),
    )

    # usnaao-2025-round1-prob3-titanic (ROC-AUC + Accuracy)
    rng = rng_for("usnaao-2025-round1-prob3-titanic")
    rows, ys, base_p = [], [], []
    for k in range(80):
        pid = 1001 + k
        pclass = rng.choice([1, 2, 3])
        sex = rng.choice(["male", "female"])
        age = round(max(1.0, rng.gauss(29, 13)), 1)
        sibsp = rng.choice([0, 0, 1, 2])
        parch = rng.choice([0, 0, 1])
        fare = round(max(7.0, (4 - pclass) * 28 + rng.gauss(0, 12)), 2)
        emb = rng.choice(["S", "C", "Q"])
        logit = -1.1 + (2.0 if sex == "female" else 0.0) + (0.9 if pclass == 1 else (0.3 if pclass == 2 else -0.5)) - 0.02 * age
        prob_true = 1.0 / (1.0 + math.exp(-logit))
        y = 1 if rng.random() < prob_true else 0
        rows.append([pid, pclass, f"Passenger_{pid}", sex, age, sibsp, parch, fare, emb])
        ys.append(y)
        base_p.append(round(clamp(prob_true + rng.gauss(0, 0.14), 0.02, 0.98), 4))
    ids = [str(r[0]) for r in rows]
    auc = compute_roc_auc(ys, base_p)
    register(
        slug="usnaao-2025-round1-prob3-titanic",
        spec={
            "family": "roc_auc",
            "metricName": "ROC-AUC (kèm Accuracy)",
            "direction": "higher",
            "formulaLatex": r"$$\text{AUC} = \text{ROC-AUC}(y, \hat{p}), \quad \text{Acc} = \frac{1}{N}\sum \mathbb{1}[\mathbb{1}[\hat{p}_i \ge 0.5] = y_i]$$",
            "submissionFormat": "csv",
            "acceptedExtensions": [".csv", ".zip"],
            "requiredColumns": ["PassengerId", "Survived"],
            "schemaDescription": "CSV gồm 2 cột `PassengerId,Survived` (`Survived` có thể là xác suất `[0,1]` hoặc nhãn `{0,1}`).",
            "sourceNote": "Đúng lược đồ cột `PassengerId,Pclass,Name,Sex,Age,SibSp,Parch,Fare,Embarked` của US-NAAO 2025 Round 1 Problem 3.",
            "testCount": len(ids),
            "baselineScore": round(auc * 100.0, 2),
            "targetScore": 100.0,
        },
        gt={"family": "roc_auc", "idCol": "PassengerId", "targetCol": "Survived", "labels": {i: y for i, y in zip(ids, ys)}},
        test_filename="test_input.csv",
        test_content=to_csv(["PassengerId", "Pclass", "Name", "Sex", "Age", "SibSp", "Parch", "Fare", "Embarked"], rows),
        sample_filename="sample_submission.csv",
        sample_content=to_csv(["PassengerId", "Survived"], [[i, p] for i, p in zip(ids, base_p)]),
        oracle_content=to_csv(["PassengerId", "Survived"], [[i, float(y)] for i, y in zip(ids, ys)]),
    )

    # roai-2025-county-tabular-nitro (Log Loss)
    rng = rng_for("roai-2025-county-tabular-nitro")
    rows, ys, base_p = [], [], []
    for k in range(80):
        feats = [round(rng.gauss(0, 1), 4) for _ in range(6)]
        logit = 0.9 * feats[0] - 0.8 * feats[1] + 0.6 * feats[2] + 0.4 * feats[3] - 0.3 * feats[4]
        pt = 1.0 / (1.0 + math.exp(-logit))
        y = 1 if rng.random() < pt else 0
        rows.append([f"nitro_{k:04d}"] + feats)
        ys.append(y)
        base_p.append(round(clamp(pt * 0.75 + 0.125 + rng.gauss(0, 0.08), 0.02, 0.98), 4))
    ids = [r[0] for r in rows]
    ll = compute_log_loss(ys, base_p)
    norm_ll = clamp(100.0 * (1.0 - ll / 0.693147), 0.0, 100.0)
    register(
        slug="roai-2025-county-tabular-nitro",
        spec={
            "family": "log_loss",
            "metricName": "Binary Log Loss",
            "direction": "lower",
            "formulaLatex": r"$$\text{LogLoss} = -\frac{1}{N} \sum_{i=1}^{N}\left[y_i \log \hat{p}_i + (1-y_i)\log(1-\hat{p}_i)\right]$$",
            "submissionFormat": "csv",
            "acceptedExtensions": [".csv", ".zip"],
            "requiredColumns": ["id", "probability"],
            "schemaDescription": "CSV gồm 2 cột `id,probability` (`probability` ∈ `[0, 1]`). Càng nhỏ càng tốt (0.0 là hoàn hảo; 0.693 là đoán đều 0.5).",
            "sourceNote": "Bộ test dạng bảng 6 đặc trưng mô phỏng Nitro AI Judge (ROAI 2025 OJIA).",
            "testCount": len(ids),
            "baselineScore": round(norm_ll, 2),
            "targetScore": 100.0,
        },
        gt={"family": "log_loss", "idCol": "id", "targetCol": "probability", "labels": {i: y for i, y in zip(ids, ys)}},
        test_filename="test_input.csv",
        test_content=to_csv(["id", "f0", "f1", "f2", "f3", "f4", "f5"], rows),
        sample_filename="sample_submission.csv",
        sample_content=to_csv(["id", "probability"], [[i, p] for i, p in zip(ids, base_p)]),
        oracle_content=to_csv(["id", "probability"], [[i, float(y)] for i, y in zip(ids, ys)]),
    )

    # polish-oai-2025-stage1-ecg-anomaly (Exact piecewise balanced accuracy!)
    rng = rng_for("polish-oai-2025-stage1-ecg-anomaly")
    classes = ["0", "1", "2", "3"]
    rows, ys = [], []
    for k in range(80):
        c = k % 4
        hr = round(rng.gauss(70 if c == 0 else (115 if c == 1 else (48 if c == 2 else 95)), 7), 2)
        qrs = round(rng.gauss(0.08 if c == 0 else (0.14 if c == 3 else 0.10), 0.015), 4)
        rr_var = round(max(0.01, rng.gauss(0.04 if c == 0 else 0.22, 0.04)), 4)
        st_dev = round(rng.gauss(0.02 if c == 0 else 0.18 * (c - 1), 0.04), 4)
        rows.append([f"ecg_{k:04d}", hr, qrs, rr_var, st_dev])
        ys.append(str(c))
    brng = rng_for("polish-oai-2025-stage1-ecg-anomaly_base")
    y_base = make_noisy_pred_labels(brng, ys, classes, 0.88)
    ba = compute_balanced_accuracy(ys, y_base, classes)
    scaled = 0.0 if ba <= 0.75 else (100.0 if ba >= 0.98 else 100.0 * (ba - 0.75) / 0.23)
    ids = [r[0] for r in rows]
    register(
        slug="polish-oai-2025-stage1-ecg-anomaly",
        spec={
            "family": "scaled_balanced_accuracy",
            "metricName": "Scaled Balanced Accuracy (0–100)",
            "direction": "higher",
            "formulaLatex": r"$$\text{Score}(\text{BA}) = \begin{cases} 0 & \text{BA} \le 0.75 \\ 100 & \text{BA} \ge 0.98 \\ 100 \cdot \frac{\text{BA} - 0.75}{0.23} & \text{còn lại} \end{cases}$$",
            "submissionFormat": "csv",
            "acceptedExtensions": [".csv", ".zip"],
            "requiredColumns": ["sample_id", "label"],
            "schemaDescription": "CSV gồm 2 cột `sample_id,label` (`label` ∈ `{0, 1, 2, 3}` tương ứng 4 nhịp tim ECG).",
            "sourceNote": "Áp dụng **đúng công thức chấm piecewise** của Polish OAI 2025 Stage 1 ECG Anomaly.",
            "testCount": len(ids),
            "baselineScore": round(scaled, 2),
            "targetScore": 100.0,
        },
        gt={"family": "scaled_balanced_accuracy", "idCol": "sample_id", "targetCol": "label", "classes": classes, "labels": {i: y for i, y in zip(ids, ys)}},
        test_filename="test_input.csv",
        test_content=to_csv(["sample_id", "heart_rate_bpm", "qrs_width_s", "rr_variance", "st_deviation"], rows),
        sample_filename="sample_submission.csv",
        sample_content=to_csv(["sample_id", "label"], [[i, y] for i, y in zip(ids, y_base)]),
        oracle_content=to_csv(["sample_id", "label"], [[i, y] for i, y in zip(ids, ys)]),
    )


# ---------------------------------------------------------------------------
# 5. CHARACTER ERROR RATE (CER) — AICC Autocorrect
# ---------------------------------------------------------------------------
def build_cer() -> None:
    slug = "aicc-round1-autocorrect"
    rng = rng_for(slug)
    sentences = [
        "the quick brown fox jumps over the lazy dog near the quiet river bank",
        "neural networks learn distributed representations directly from raw data",
        "gradient descent minimizes the empirical risk across training batches",
        "attention mechanisms weigh contextual tokens in parallel computations",
        "validation accuracy guides early stopping and hyperparameter tuning",
        "encoder only models preserve exact character length for local fixes",
        "regularization techniques prevent overfitting on limited olympiad sets",
        "careful preprocessing eliminates missing values and noisy outliers",
        "probability distributions satisfy normalization and non negativity",
        "deep learning frameworks leverage parallel matrix engines on gpus",
        "cross entropy measures divergence between target and predicted labels",
        "spectral decomposition reveals principal variance directions cleanly",
        "convolutional kernels capture translation equivariant visual motifs",
        "recurrent cells track sequential state transitions across time steps",
        "reinforcement agents balance exploration against greedy exploitation",
        "contrastive objectives align paired image and caption embeddings well",
    ]
    test_rows, gt_map, base_rows = [], {}, []
    total_chars, base_errs = 0, 0
    for k, clean in enumerate(sentences):
        chars = list(clean)
        # Swap 2 adjacent pairs (same exact length!)
        for _ in range(2):
            pos = rng.randint(1, len(chars) - 3)
            if chars[pos] != " " and chars[pos + 1] != " ":
                chars[pos], chars[pos + 1] = chars[pos + 1], chars[pos]
        noisy = "".join(chars)
        sid = f"txt_{k:04d}"
        test_rows.append([sid, noisy])
        gt_map[sid] = clean
        # Baseline fixes ~1 swap out of 2 (leaves ~50% of errors)
        b_chars = list(clean)
        if k % 2 == 0:
            p = rng.randint(2, len(b_chars) - 3)
            if b_chars[p] != " " and b_chars[p + 1] != " ":
                b_chars[p], b_chars[p + 1] = b_chars[p + 1], b_chars[p]
        base_str = "".join(b_chars)
        base_rows.append([sid, base_str])
        total_chars += len(clean)
        base_errs += sum(1 for a, b in zip(clean, base_str) if a != b)
    cer = base_errs / total_chars
    register(
        slug=slug,
        spec={
            "family": "cer",
            "metricName": "Character Error Rate (CER)",
            "direction": "lower",
            "formulaLatex": r"$$\text{CER} = \frac{\sum_i \text{mismatches}(\hat{s}_i, s_i)}{\sum_i |s_i|}$$",
            "submissionFormat": "csv",
            "acceptedExtensions": [".csv", ".zip"],
            "requiredColumns": ["id", "text"],
            "schemaDescription": "CSV gồm 2 cột `id,text`. Đúng gợi ý đề AICC Autocorrect: chuỗi đầu ra **cùng độ dài** với chuỗi nhiễu đầu vào.",
            "sourceNote": "16 câu kiểm thử có hoán vị ký tự liền kề cùng độ dài, đúng bản chất đề AICC Round 1 Autocorrect (baseline CER ~0.015–0.036).",
            "testCount": len(sentences),
            "baselineScore": round(clamp(100.0 * (1.0 - cer / 0.15), 0.0, 100.0), 2),
            "targetScore": 100.0,
        },
        gt={"family": "cer", "idCol": "id", "targetCol": "text", "labels": gt_map},
        test_filename="test_input.csv",
        test_content=to_csv(["id", "noisy_text"], test_rows),
        sample_filename="sample_submission.csv",
        sample_content=to_csv(["id", "text"], base_rows),
        oracle_content=to_csv(["id", "text"], [[k, v] for k, v in gt_map.items()]),
    )


# ---------------------------------------------------------------------------
# 6. REGRESSION FAMILY (8 problems) + NOAI PENDULUM (exact 5-param exp score)
# ---------------------------------------------------------------------------
def build_regression_csv(
    slug: str,
    metric_kind: str,  # "mse" | "rmse" | "mae"
    metric_name: str,
    id_col: str,
    target_cols: List[str],
    test_headers: List[str],
    test_rows: List[List[Any]],
    gt_vals: Dict[str, List[float]],
    base_vals: Dict[str, List[float]],
    scale_ref: float,  # error at which normalized score hits 0
    formula_latex: str,
    source_note: str,
    tolerance: float | None = None,
    schema_extra: str = "",
) -> None:
    ids = [str(r[0]) for r in test_rows]
    sq_err = 0.0
    abs_err = 0.0
    n = 0
    for i in ids:
        for t, p in zip(gt_vals[i], base_vals[i]):
            d = p - t
            sq_err += d * d
            abs_err += abs(d)
            n += 1
    mse = sq_err / n
    raw = mse if metric_kind == "mse" else (math.sqrt(mse) if metric_kind == "rmse" else abs_err / n)
    norm_score = clamp(100.0 * (1.0 - raw / scale_ref), 0.0, 100.0)
    gt_obj: Dict[str, Any] = {
        "family": "regression",
        "metricKind": metric_kind,
        "idCol": id_col,
        "targetCols": target_cols,
        "scaleRef": scale_ref,
        "labels": gt_vals,
    }
    if tolerance is not None:
        gt_obj["tolerance"] = tolerance
    register(
        slug=slug,
        spec={
            "family": "regression",
            "metricName": metric_name,
            "direction": "lower",
            "formulaLatex": formula_latex,
            "submissionFormat": "csv",
            "acceptedExtensions": [".csv", ".zip"],
            "requiredColumns": [id_col] + target_cols,
            "schemaDescription": f"CSV gồm các cột `{','.join([id_col] + target_cols)}` (số thực hữu hạn, không NaN/Inf).{(' ' + schema_extra) if schema_extra else ''}",
            "sourceNote": source_note,
            "testCount": len(ids),
            "baselineScore": round(norm_score, 2),
            "targetScore": 100.0,
        },
        gt=gt_obj,
        test_filename="test_input.csv",
        test_content=to_csv(test_headers, test_rows),
        sample_filename="sample_submission.csv",
        sample_content=to_csv([id_col] + target_cols, [[i] + [round(v, 6) for v in base_vals[i]] for i in ids]),
        oracle_content=to_csv([id_col] + target_cols, [[i] + [v for v in gt_vals[i]] for i in ids]),
    )


def build_all_regression() -> None:
    # aicc-round2-audio-demixing (MSE)
    rng = rng_for("aicc-round2-audio-demixing")
    rows, gt, base = [], {}, {}
    for k in range(40):
        sid = f"mix_{k:04d}"
        stems = [round(rng.uniform(-1.0, 1.0), 4) for _ in range(4)]
        mix = round(sum(stems), 4)
        rows.append([sid, mix, round(rng.uniform(0, 1), 4), round(rng.uniform(0, 1), 4)])
        gt[sid] = stems
        base[sid] = [round(s + rng.gauss(0, 0.22), 4) for s in stems]
    build_regression_csv(
        "aicc-round2-audio-demixing", "mse", "Mean Squared Error (MSE)",
        "sample_id", ["vocals", "drums", "bass", "other"],
        ["sample_id", "mix_energy", "spectral_flatness", "rms_ratio"],
        rows, gt, base, 0.35,
        r"$$\text{MSE} = \frac{1}{4N} \sum_{i,c} (\hat{y}_{i,c} - y_{i,c})^2$$",
        "Bộ test 40 mẫu tách nguồn âm thanh 4 kênh (`vocals, drums, bass, other`) mô phỏng AICC Round 2 Audio Demixing.",
    )

    # aicc-round3-tabular-energy-consumption (RMSE)
    rng = rng_for("aicc-round3-tabular-energy-consumption")
    rows, gt, base = [], {}, {}
    for k in range(60):
        sid = f"ts_{k:04d}"
        temp = round(rng.uniform(14.0, 38.0), 2)
        hour = k % 24
        is_wknd = 1 if (k // 24) % 7 >= 5 else 0
        kwh = round(120 + 4.5 * max(0, temp - 22) + 38 * math.sin((hour - 6) * math.pi / 12) - 22 * is_wknd + rng.gauss(0, 5), 3)
        rows.append([sid, temp, hour, is_wknd])
        gt[sid] = [kwh]
        base[sid] = [round(kwh + rng.gauss(0, 14.0), 3)]
    build_regression_csv(
        "aicc-round3-tabular-energy-consumption", "rmse", "RMSE (kWh)",
        "timestamp_id", ["energy_kwh"],
        ["timestamp_id", "temperature_c", "hour_of_day", "is_weekend"],
        rows, gt, base, 60.0,
        r"$$\text{RMSE} = \sqrt{\frac{1}{N} \sum_{i=1}^{N} (\hat{y}_i - y_i)^2}$$",
        "Bộ test 60 mốc thời gian phụ tải điện (AICC Round 3 Tabular Energy Consumption).",
    )

    # ioai-2024-scientific-ml-lost-in-hyperspace (3-target RMSE)
    rng = rng_for("ioai-2024-scientific-ml-lost-in-hyperspace")
    rows, gt, base = [], {}, {}
    for k in range(50):
        sid = f"cube_{k:04d}"
        s1, s2, s3 = round(rng.gauss(0, 1), 4), round(rng.gauss(0, 1), 4), round(rng.gauss(0, 1), 4)
        p1 = round(2.1 * s1 + 0.5 * s2 * s2 + 0.3, 4)
        p2 = round(-1.4 * s2 + 0.8 * math.cos(s3) + 1.0, 4)
        p3 = round(0.9 * s1 * s3 + 1.2 * s3, 4)
        rows.append([sid, s1, s2, s3, round(s1 * s1 + s2 * s2 + s3 * s3, 4)])
        gt[sid] = [p1, p2, p3]
        base[sid] = [round(p1 + rng.gauss(0, 0.55), 4), round(p2 + rng.gauss(0, 0.55), 4), round(p3 + rng.gauss(0, 0.55), 4)]
    build_regression_csv(
        "ioai-2024-scientific-ml-lost-in-hyperspace", "rmse", "Mean 3-Target RMSE",
        "id", ["prop_1", "prop_2", "prop_3"],
        ["id", "sym_inv_1", "sym_inv_2", "sym_inv_3", "frobenius_norm_sq"],
        rows, gt, base, 2.0,
        r"$$\text{RMSE} = \sqrt{\frac{1}{3N} \sum_{i=1}^{N} \sum_{m=1}^{3} (\hat{y}_{i,m} - y_{i,m})^2}$$",
        "Mô phỏng 3 thuộc tính mục tiêu của hypercube đối xứng trong IOAI 2024 Lost in Hyperspace.",
    )

    # ioai-2025-scientific-chicken-counting (MAE)
    rng = rng_for("ioai-2025-scientific-chicken-counting")
    rows, gt, base = [], {}, {}
    for k in range(50):
        sid = f"farm_{k:04d}"
        cnt = rng.randint(8, 85)
        area = round(cnt * rng.gauss(0.012, 0.0015), 4)
        rows.append([sid, round(rng.uniform(0.3, 0.9), 3), area])
        gt[sid] = [float(cnt)]
        base[sid] = [round(max(0.0, cnt + rng.gauss(0, 5.5)), 2)]
    build_regression_csv(
        "ioai-2025-scientific-chicken-counting", "mae", "MAE (Chicken Count)",
        "image_id", ["count"],
        ["image_id", "brightness", "foreground_density_est"],
        rows, gt, base, 25.0,
        r"$$\text{MAE} = \frac{1}{N} \sum_{i=1}^{N} |\hat{c}_i - c_i|$$",
        "Đếm tổng số gà (tương đương tổng density map) đúng mô tả IOAI 2025 Chicken Counting.",
    )

    # iaio-2025-practical-coding-flash-attention (EXACT analytical attention!)
    rng = rng_for("iaio-2025-practical-coding-flash-attention")
    N, D = 12, 4
    Q = [[round(rng.gauss(0, 1), 4) for _ in range(D)] for _ in range(N)]
    K = [[round(rng.gauss(0, 1), 4) for _ in range(D)] for _ in range(N)]
    V = [[round(rng.gauss(0, 1), 4) for _ in range(D)] for _ in range(N)]
    scale = 1.0 / math.sqrt(D)
    gt_vals: Dict[str, List[float]] = {}
    base_vals: Dict[str, List[float]] = {}
    for i in range(N):
        scores = [sum(Q[i][m] * K[j][m] for m in range(D)) * scale for j in range(N)]
        mx = max(scores)
        exps = [math.exp(s - mx) for s in scores]
        sm = sum(exps)
        probs = [e / sm for e in exps]
        out = [sum(probs[j] * V[j][m] for j in range(N)) for m in range(D)]
        rid = f"row_{i:02d}"
        gt_vals[rid] = [round(v, 8) for v in out]
        base_vals[rid] = [round(v + rng.gauss(0, 1e-4), 8) for v in out]
    ids = [f"row_{i:02d}" for i in range(N)]
    test_payload = {"N": N, "d_k": D, "block_size_r": 4, "block_size_c": 4, "Q": Q, "K": K, "V": V}
    sq_err = sum((gt_vals[i][m] - base_vals[i][m]) ** 2 for i in ids for m in range(D))
    mse = sq_err / (N * D)
    register(
        slug="iaio-2025-practical-coding-flash-attention",
        spec={
            "family": "regression",
            "metricName": "MSE & Tolerance 1e-5",
            "direction": "lower",
            "formulaLatex": r"$$\text{MSE} = \frac{1}{Nd_k}\|O_{\text{tiled}} - O_{\text{ref}}\|_F^2, \quad \max_{i,j}|O - O_{\text{ref}}| \le 10^{-5}$$",
            "submissionFormat": "csv",
            "acceptedExtensions": [".csv", ".zip"],
            "requiredColumns": ["row_id", "o_0", "o_1", "o_2", "o_3"],
            "schemaDescription": "Tải ma trận `Q, K, V` từ `test_input.json`, tính Online-Softmax Tiled Attention và xuất CSV 5 cột `row_id,o_0,o_1,o_2,o_3` (`row_00`..`row_11`).",
            "sourceNote": "Đáp án chuẩn **tính giải tích chính xác** từ `Q, K, V` theo đúng đề IAIO 2025 FlashAttention (dung sai `1e-5`).",
            "testCount": N,
            "baselineScore": round(clamp(100.0 * (1.0 - mse / 1e-6), 0.0, 100.0), 2),
            "targetScore": 100.0,
        },
        gt={"family": "regression", "metricKind": "mse", "idCol": "row_id", "targetCols": ["o_0", "o_1", "o_2", "o_3"], "scaleRef": 1e-6, "tolerance": 1e-5, "labels": gt_vals},
        test_filename="test_input.json",
        test_content=json.dumps(test_payload, indent=2),
        sample_filename="sample_submission.csv",
        sample_content=to_csv(["row_id", "o_0", "o_1", "o_2", "o_3"], [[i] + base_vals[i] for i in ids]),
        oracle_content=to_csv(["row_id", "o_0", "o_1", "o_2", "o_3"], [[i] + gt_vals[i] for i in ids]),
    )

    # usnaao-2025-round1-prob1-spectral (EXACT Lucas-like Fibonacci F0=3, F1=1!)
    fib = [3.0, 1.0]
    for _ in range(23):
        fib.append(fib[-1] + fib[-2])
    rows = [[n] for n in range(25)]
    gt = {str(n): [fib[n]] for n in range(25)}
    rng = rng_for("usnaao-2025-round1-prob1-spectral")
    base = {str(n): [round(fib[n] * (1.0 + (0.015 if n > 10 else 0.0)), 3)] for n in range(25)}
    build_regression_csv(
        "usnaao-2025-round1-prob1-spectral", "rmse", "RMSE (Exact Spectral Fibonacci)",
        "n", ["F_n"], ["n"], rows, gt, base, 5000.0,
        r"$$F_n = F_{n-1} + F_{n-2},\; F_0=3,\; F_1=1 \quad (\text{RMSE})$$",
        "Đáp án chuẩn **chính xác tuyệt đối** cho dãy $F_n$ ($F_0=3, F_1=1, n=0..24$) đúng đề US-NAAO 2025 Round 1 Problem 1.",
    )

    # usnaao-2025-round1-prob2-neural-nets (sin(2*pi*x))
    rows, gt, base = [], {}, {}
    rng = rng_for("usnaao-2025-round1-prob2-neural-nets")
    for k in range(50):
        x = round(k / 49.0, 6)
        sid = f"pt_{k:03d}"
        y = math.sin(2.0 * math.pi * x)
        rows.append([sid, x])
        gt[sid] = [round(y, 8)]
        base[sid] = [round(y + rng.gauss(0, 0.08), 6)]
    build_regression_csv(
        "usnaao-2025-round1-prob2-neural-nets", "mse", "MSE vs sin(2πx)",
        "sample_id", ["y_pred"], ["sample_id", "x"], rows, gt, base, 0.25,
        r"$$\text{MSE} = \frac{1}{N} \sum_{i=1}^{N} (\hat{y}(x_i) - \sin(2\pi x_i))^2$$",
        "Đáp án chuẩn giải tích $y = \\sin(2\\pi x)$ trên 50 điểm $[0,1]$ đúng đề US-NAAO 2025 Round 1 Problem 2 Part 12–13.",
    )

    # usnaao-2025-round2-prob1-vision (EXACT 1D Heat PDE PINN!)
    alpha = 0.1
    rows, gt, base = [], {}, {}
    rng = rng_for("usnaao-2025-round2-prob1-vision")
    idx = 0
    for ti in range(5):
        t = round(ti * 0.25, 4)
        for xi in range(10):
            x = round(xi / 9.0, 6)
            u = math.exp(-alpha * (math.pi ** 2) * t) * math.sin(math.pi * x)
            pid = f"p_{idx:03d}"
            rows.append([pid, t, x])
            gt[pid] = [round(u, 8)]
            base[pid] = [round(u + rng.gauss(0, 0.03), 6)]
            idx += 1
    build_regression_csv(
        "usnaao-2025-round2-prob1-vision", "mse", "MSE vs Exact Heat PDE",
        "point_id", ["u_pred"], ["point_id", "t", "x"], rows, gt, base, 0.05,
        r"$$u(t,x) = e^{-0.1\pi^2 t}\sin(\pi x), \quad \text{MSE} = \frac{1}{N}\sum (\hat{u}_i - u_i)^2$$",
        "Đáp án chuẩn **giải tích chính xác** phương trình truyền nhiệt 1D ($\alpha=0.1$) đúng đề US-NAAO 2025 Round 2 Problem 1 (HeatPINN).",
    )

    # noai-2024-finals-pendulum-motion (EXACT 5-parameter exponential score + real RK4!)
    true_params = {"l": 1.25, "miu": 0.18, "F": 0.90, "t_Fput": 3.40}
    traj = rk4_pendulum(true_params["l"], true_params["miu"], true_params["F"], true_params["t_Fput"], t_max=9.0, dt=0.01)
    # Find first zero crossing after t = 6.0
    t_next = 6.0
    for idx_t in range(1, len(traj)):
        t0, th0 = traj[idx_t - 1]
        t1, th1 = traj[idx_t]
        if t1 > 6.0 and th0 * th1 <= 0.0:
            t_next = round(t0 + (0.0 - th0) * (t1 - t0) / (th1 - th0), 4)
            break
    true_params["t_nextzerotheta"] = t_next
    # Export sparse occluded observations up to t=6.0 (gap around [3.1, 3.8] like NOAI!)
    obs_rows = []
    rng = rng_for("noai-2024-finals-pendulum-motion")
    for s in range(0, 601, 10):
        t, th = traj[s]
        if 3.1 <= t <= 3.8:
            continue  # occlusion gap around t_F
        obs_rows.append([t, round(th + rng.gauss(0, 0.002), 5)])
    base_params = {
        "l": 1.27,
        "miu": 0.175,
        "F": 0.98,
        "t_nextzerotheta": round(t_next + 0.03, 4),
        "t_Fput": 3.37,
    }
    s1 = math.exp(-10 * abs(base_params["l"] - true_params["l"]))
    s2 = math.exp(-10 * abs(base_params["miu"] - true_params["miu"]))
    s3 = math.exp(-1 * abs(base_params["F"] - true_params["F"]))
    s4 = math.exp(-10 * abs(base_params["t_nextzerotheta"] - true_params["t_nextzerotheta"]))
    s5 = math.exp(-10 * abs(base_params["t_Fput"] - true_params["t_Fput"]))
    pend_score = (s1 + s2 + s3 + s4 + s5) / 5.0
    cols = ["l", "miu", "F", "t_nextzerotheta", "t_Fput"]
    register(
        slug="noai-2024-finals-pendulum-motion",
        spec={
            "family": "pendulum_exp_score",
            "metricName": "NOAI 5-Param Exp Score",
            "direction": "higher",
            "formulaLatex": r"$$S = \frac{1}{5}\Big(e^{-10|\Delta l|} + e^{-10|\Delta \mu|} + e^{-|\Delta F|} + e^{-10|\Delta t_{\text{zero}}|} + e^{-10|\Delta t_F|}\Big)$$",
            "submissionFormat": "csv",
            "acceptedExtensions": [".csv", ".zip"],
            "requiredColumns": cols,
            "schemaDescription": "CSV gồm 1 dòng kết quả với đúng 5 cột `l,miu,F,t_nextzerotheta,t_Fput`.",
            "sourceNote": "Dữ liệu `t,theta` được tích phân bằng **RK4 chính xác** từ phương trình con lắc có cản & ngoại lực $F$ bật tại $t_F$, kèm vùng khuyết dữ liệu `[3.1, 3.8]s` đúng đề NOAI 2024.",
            "testCount": len(obs_rows),
            "baselineScore": round(pend_score * 100.0, 2),
            "targetScore": 100.0,
        },
        gt={"family": "pendulum_exp_score", "columns": cols, "truth": true_params},
        test_filename="test_input.csv",
        test_content=to_csv(["t", "theta"], obs_rows),
        sample_filename="sample_submission.csv",
        sample_content=to_csv(cols, [[base_params[c] for c in cols]]),
        oracle_content=to_csv(cols, [[true_params[c] for c in cols]]),
    )


# ---------------------------------------------------------------------------
# 7. SEGMENTATION FAMILY (4 problems)
# ---------------------------------------------------------------------------
def build_all_segmentation() -> None:
    # aicc-round2-satellite-landcover (5-class Mean IoU, 12x12)
    rng = rng_for("aicc-round2-satellite-landcover")
    size, num_cls = 12, 5
    test_items, gt_masks, base_masks = [], {}, {}
    for k in range(8):
        sid = f"sat_{k:02d}"
        mask = [((r * 2 + c + k) // 5) % num_cls for r in range(size) for c in range(size)]
        pred = [m if rng.random() < 0.80 else (m + 1) % num_cls for m in mask]
        test_items.append({"id": sid, "height": size, "width": size, "num_classes": num_cls})
        gt_masks[sid] = mask
        base_masks[sid] = pred
    ious = []
    for c in range(num_cls):
        inter = sum(1 for sid in gt_masks for g, p in zip(gt_masks[sid], base_masks[sid]) if g == c and p == c)
        union = sum(1 for sid in gt_masks for g, p in zip(gt_masks[sid], base_masks[sid]) if g == c or p == c)
        if union > 0:
            ious.append(inter / union)
    miou = sum(ious) / len(ious)
    register(
        slug="aicc-round2-satellite-landcover",
        spec={
            "family": "segmentation",
            "mode": "mean_iou",
            "metricName": "Mean IoU (5 classes)",
            "direction": "higher",
            "formulaLatex": r"$$\text{mIoU} = \frac{1}{|C|} \sum_{c \in C} \frac{|P_c \cap G_c|}{|P_c \cup G_c|}$$",
            "submissionFormat": "json",
            "acceptedExtensions": [".json", ".csv", ".zip"],
            "requiredColumns": ["predictions[].id", "predictions[].mask"],
            "schemaDescription": "JSON `{\"predictions\": [{\"id\": \"sat_00\", \"mask\": [0..4] (144 ints)}]}` (lưới 12×12 trải phẳng).",
            "sourceNote": "8 ảnh phân đoạn lớp phủ vệ tinh 5 lớp kích thước 12×12 mô phỏng AICC Round 2 Satellite Landcover.",
            "testCount": len(test_items),
            "baselineScore": round(miou * 100.0, 2),
            "targetScore": 100.0,
        },
        gt={"family": "segmentation", "mode": "mean_iou", "numClasses": num_cls, "maskLength": size * size, "masks": gt_masks},
        test_filename="test_input.json",
        test_content=json.dumps({"items": test_items}, indent=2),
        sample_filename="sample_submission.json",
        sample_content=json.dumps({"predictions": [{"id": k, "mask": v} for k, v in base_masks.items()]}),
        oracle_content=json.dumps({"predictions": [{"id": k, "mask": v} for k, v in gt_masks.items()]}),
    )

    # ioai-2025-scientific-athome-radar (bg=1, target=1500)
    rng = rng_for("ioai-2025-scientific-athome-radar")
    size = 16
    test_items, gt_masks, base_masks = [], {}, {}
    tot_s, tot_m = 0, 0
    for k in range(6):
        sid = f"radar_ah_{k:02d}"
        mask = [0] * (size * size)
        cr, cc = 4 + (k % 8), 4 + ((k * 3) % 8)
        for dr in range(2):
            for dc in range(2):
                mask[(cr + dr) * size + (cc + dc)] = 1
        pred = [m if rng.random() < (0.75 if m == 1 else 0.98) else (1 - m) for m in mask]
        for g, p in zip(mask, pred):
            w = 1500 if g == 1 else 1
            tot_m += w
            if g == p:
                tot_s += w
        test_items.append({"id": sid, "height": size, "width": size, "center_hint": [cr, cc]})
        gt_masks[sid] = mask
        base_masks[sid] = pred
    wacc = tot_s / tot_m
    register(
        slug="ioai-2025-scientific-athome-radar",
        spec={
            "family": "segmentation",
            "mode": "weighted_acc",
            "metricName": "Weighted Pixel Accuracy (1 : 1500)",
            "direction": "higher",
            "formulaLatex": r"$$\text{Score} = \frac{1 \cdot N_{\text{bg\_ok}} + 1500 \cdot N_{\text{target\_ok}}}{1 \cdot N_{\text{bg}} + 1500 \cdot N_{\text{target}}}$$",
            "submissionFormat": "json",
            "acceptedExtensions": [".json", ".csv", ".zip"],
            "requiredColumns": ["predictions[].id", "predictions[].mask"],
            "schemaDescription": "JSON `{\"predictions\": [{\"id\": \"radar_ah_00\", \"mask\": [0|1] (256 ints)}]}` (lưới 16×16).",
            "sourceNote": "Áp dụng **đúng trọng số 1 : 1500** theo đề gốc IOAI 2025 At-Home Radar.",
            "testCount": len(test_items),
            "baselineScore": round(wacc * 100.0, 2),
            "targetScore": 100.0,
        },
        gt={"family": "segmentation", "mode": "weighted_acc", "weights": {"0": 1, "1": 1500}, "maskLength": size * size, "masks": gt_masks},
        test_filename="test_input.json",
        test_content=json.dumps({"items": test_items}, indent=2),
        sample_filename="sample_submission.json",
        sample_content=json.dumps({"predictions": [{"id": k, "mask": v} for k, v in base_masks.items()]}),
        oracle_content=json.dumps({"predictions": [{"id": k, "mask": v} for k, v in gt_masks.items()]}),
    )

    # ioai-2025-scientific-radar (3 classes: bg=1, wall=50, human=50)
    rng = rng_for("ioai-2025-scientific-radar")
    size = 16
    test_items, gt_masks, base_masks = [], {}, {}
    tot_s, tot_m = 0, 0
    for k in range(6):
        sid = f"radar_os_{k:02d}"
        mask = [0] * (size * size)
        wall_r = 3 + (k % 5)
        for c in range(2, 14):
            mask[wall_r * size + c] = 1  # wall
        mask[(wall_r + 3) * size + (5 + k)] = 2  # human
        mask[(wall_r + 3) * size + (6 + k)] = 2
        mask[(wall_r + 4) * size + (5 + k)] = 2
        mask[(wall_r + 4) * size + (6 + k)] = 2
        pred = [m if rng.random() < (0.78 if m > 0 else 0.96) else 0 for m in mask]
        for g, p in zip(mask, pred):
            w = 50 if g in (1, 2) else 1
            tot_m += w
            if g == p:
                tot_s += w
        test_items.append({"id": sid, "height": size, "width": size, "classes": {"0": "bg", "1": "wall", "2": "human"}})
        gt_masks[sid] = mask
        base_masks[sid] = pred
    wacc = tot_s / tot_m
    register(
        slug="ioai-2025-scientific-radar",
        spec={
            "family": "segmentation",
            "mode": "weighted_acc",
            "metricName": "Weighted Pixel Accuracy (1 : 50 : 50)",
            "direction": "higher",
            "formulaLatex": r"$$\text{Score} = \frac{1 \cdot N_{\text{bg\_ok}} + 50 \cdot N_{\text{wall\_ok}} + 50 \cdot N_{\text{human\_ok}}}{1 \cdot N_{\text{bg}} + 50 \cdot N_{\text{wall}} + 50 \cdot N_{\text{human}}}$$",
            "submissionFormat": "json",
            "acceptedExtensions": [".json", ".csv", ".zip"],
            "requiredColumns": ["predictions[].id", "predictions[].mask"],
            "schemaDescription": "JSON `{\"predictions\": [{\"id\": \"radar_os_00\", \"mask\": [0|1|2] (256 ints)}]}` (`0`=nền, `1`=tường, `2`=người).",
            "sourceNote": "Áp dụng **đúng trọng số 1 : 50 : 50** theo đề gốc IOAI 2025 On-Site Radar.",
            "testCount": len(test_items),
            "baselineScore": round(wacc * 100.0, 2),
            "targetScore": 100.0,
        },
        gt={"family": "segmentation", "mode": "weighted_acc", "weights": {"0": 1, "1": 50, "2": 50}, "maskLength": size * size, "masks": gt_masks},
        test_filename="test_input.json",
        test_content=json.dumps({"items": test_items}, indent=2),
        sample_filename="sample_submission.json",
        sample_content=json.dumps({"predictions": [{"id": k, "mask": v} for k, v in base_masks.items()]}),
        oracle_content=json.dumps({"predictions": [{"id": k, "mask": v} for k, v in gt_masks.items()]}),
    )

    # ioai-2025-scientific-athome-weather (0.5 * Mean Dice + 0.5 * Image-level Rain Accuracy)
    rng = rng_for("ioai-2025-scientific-athome-weather")
    size = 12
    test_items, gt_masks, base_masks = [], {}, {}
    dices, img_ok = [], 0
    for k in range(8):
        sid = f"goes_{k:02d}"
        has_rain = k < 5
        mask = [0] * (size * size)
        if has_rain:
            for r in range(3, 8):
                for c in range(2 + k % 3, 6 + k % 3):
                    mask[r * size + c] = 1
        pred = [m if rng.random() < (0.80 if has_rain else 0.96) else (1 - m) for m in mask]
        inter = sum(1 for g, p in zip(mask, pred) if g == 1 and p == 1)
        denom = sum(mask) + sum(pred)
        dices.append(1.0 if denom == 0 else (2.0 * inter / denom))
        if (sum(mask) > 0) == (sum(pred) > 0):
            img_ok += 1
        test_items.append({"id": sid, "height": size, "width": size, "sun_elevation_deg": round(rng.uniform(12, 65), 1)})
        gt_masks[sid] = mask
        base_masks[sid] = pred
    wscore = 0.5 * (sum(dices) / len(dices)) + 0.5 * (img_ok / len(test_items))
    register(
        slug="ioai-2025-scientific-athome-weather",
        spec={
            "family": "segmentation",
            "mode": "weather_dice_rain",
            "metricName": "Composite (0.5 Dice + 0.5 Rain Acc)",
            "direction": "higher",
            "formulaLatex": r"$$\text{Score} = \frac{\text{Mean Dice} + \text{Image-level Rain Acc}}{2}$$",
            "submissionFormat": "json",
            "acceptedExtensions": [".json", ".csv", ".zip"],
            "requiredColumns": ["predictions[].id", "predictions[].mask"],
            "schemaDescription": "JSON `{\"predictions\": [{\"id\": \"goes_00\", \"mask\": [0|1] (144 ints)}]}` (1=mưa, 0=không mưa).",
            "sourceNote": "Áp dụng **đúng công thức kép Mean Dice + Image-level Rain Accuracy** của IOAI 2025 Weather.",
            "testCount": len(test_items),
            "baselineScore": round(wscore * 100.0, 2),
            "targetScore": 100.0,
        },
        gt={"family": "segmentation", "mode": "weather_dice_rain", "maskLength": size * size, "masks": gt_masks},
        test_filename="test_input.json",
        test_content=json.dumps({"items": test_items}, indent=2),
        sample_filename="sample_submission.json",
        sample_content=json.dumps({"predictions": [{"id": k, "mask": v} for k, v in base_masks.items()]}),
        oracle_content=json.dumps({"predictions": [{"id": k, "mask": v} for k, v in gt_masks.items()]}),
    )


# ---------------------------------------------------------------------------
# 8. SPECIALIZED OLYMPIAD FAMILIES
# ---------------------------------------------------------------------------
def build_specialized() -> None:
    # polish-oai-2025-stage1-coin-counter (mAP@0.5 over 9 coin classes)
    rng = rng_for("polish-oai-2025-stage1-coin-counter")
    gt_boxes, base_boxes, test_imgs = {}, {}, []
    for k in range(10):
        iid = f"coin_img_{k:02d}"
        nb = rng.randint(2, 4)
        gbs, pbs = [], []
        for j in range(nb):
            x1 = rng.randint(10, 140)
            y1 = rng.randint(10, 140)
            s = rng.randint(26, 48)
            cls = rng.randint(0, 8)
            gbs.append([x1, y1, x1 + s, y1 + s, cls])
            if rng.random() < 0.80:
                pbs.append([x1 + rng.randint(-4, 4), y1 + rng.randint(-4, 4), x1 + s + rng.randint(-4, 4), y1 + s + rng.randint(-4, 4), cls, round(rng.uniform(0.65, 0.98), 3)])
            if rng.random() < 0.15:
                pbs.append([10, 10, 40, 40, rng.randint(0, 8), round(rng.uniform(0.25, 0.50), 3)])
        gt_boxes[iid] = gbs
        base_boxes[iid] = pbs
        test_imgs.append({"image_id": iid, "width": 224, "height": 224, "coin_count_hint": nb})
    map50 = compute_map50(gt_boxes, base_boxes, 9)
    register(
        slug="polish-oai-2025-stage1-coin-counter",
        spec={
            "family": "detection_map",
            "metricName": "mAP@IoU=0.5 (9 Coin Classes)",
            "direction": "higher",
            "formulaLatex": r"$$\text{mAP}_{0.5} = \frac{1}{|C|} \sum_{c=0}^{8} \text{AP}_c(\text{IoU} \ge 0.5)$$",
            "submissionFormat": "json",
            "acceptedExtensions": [".json", ".zip"],
            "requiredColumns": ["predictions[].image_id", "predictions[].boxes [x1,y1,x2,y2,cls,score]"],
            "schemaDescription": "JSON `{\"predictions\": [{\"image_id\": \"coin_img_00\", \"boxes\": [[x1,y1,x2,y2,cls,score], ...]}]}` (`cls` ∈ `0..8`).",
            "sourceNote": "Áp dụng đúng metric **mAP@0.5** phát hiện 9 mệnh giá đồng xu của Polish OAI 2025 Stage 1 Coin Counter.",
            "testCount": len(test_imgs),
            "baselineScore": round(map50 * 100.0, 2),
            "targetScore": 100.0,
        },
        gt={"family": "detection_map", "numClasses": 9, "iouThreshold": 0.5, "boxes": gt_boxes},
        test_filename="test_input.json",
        test_content=json.dumps({"images": test_imgs}, indent=2),
        sample_filename="sample_submission.json",
        sample_content=json.dumps({"predictions": [{"image_id": k, "boxes": v} for k, v in base_boxes.items()]}, indent=2),
        oracle_content=json.dumps({"predictions": [{"image_id": k, "boxes": [b + [1.0] for b in v]} for k, v in gt_boxes.items()]}),
    )

    # ioai-2025-scientific-pixel (crop area <= 6.25% of 224x224 = 3136 px)
    rng = rng_for("ioai-2025-scientific-pixel")
    animals = ["cat", "dog", "fox", "deer", "bear", "eagle", "wolf", "owl"]
    gt_px, base_px, oracle_px, test_px = {}, [], [], []
    ok_sum = 0.0
    for k in range(20):
        iid = f"wild_{k:02d}"
        lbl = animals[k % len(animals)]
        ax1, ay1 = rng.randint(40, 120), rng.randint(40, 120)
        ax2, ay2 = ax1 + 60, ay1 + 60
        gt_px[iid] = {"box": [ax1, ay1, ax2, ay2], "label": lbl}
        test_px.append({"image_id": iid, "width": 224, "height": 224, "candidate_classes": animals})
        # Perfect 50x50 = 2500 px (<= 3136)
        oracle_px.append({"image_id": iid, "x1": ax1 + 5, "y1": ay1 + 5, "x2": ax1 + 55, "y2": ay1 + 55, "label": lbl})
        if k < 14:
            base_px.append({"image_id": iid, "x1": ax1 + 5, "y1": ay1 + 5, "x2": ax1 + 55, "y2": ay1 + 55, "label": lbl})
            ok_sum += 1.0
        elif k < 17:
            base_px.append({"image_id": iid, "x1": ax1 + 5, "y1": ay1 + 5, "x2": ax1 + 55, "y2": ay1 + 55, "label": animals[(k + 1) % len(animals)]})
        else:
            # Too big crop (> 6.25%) -> 0 pts
            base_px.append({"image_id": iid, "x1": ax1, "y1": ay1, "x2": ax1 + 80, "y2": ay1 + 80, "label": lbl})
    register(
        slug="ioai-2025-scientific-pixel",
        spec={
            "family": "pixel_crop",
            "metricName": "Constrained Crop Accuracy (≤ 6.25%)",
            "direction": "higher",
            "formulaLatex": r"$$\text{Score}_i = \mathbb{1}\!\left[\frac{\text{Area}(\text{crop}_i)}{224^2} \le 0.0625\right] \cdot \mathbb{1}[\text{overlap} \ge 0.5] \cdot \mathbb{1}[\hat{y}_i = y_i]$$",
            "submissionFormat": "json",
            "acceptedExtensions": [".json", ".zip"],
            "requiredColumns": ["image_id", "x1", "y1", "x2", "y2", "label"],
            "schemaDescription": "JSON `{\"predictions\": [{\"image_id\": \"wild_00\", \"x1\": 50, \"y1\": 50, \"x2\": 100, \"y2\": 100, \"label\": \"cat\"}]}`. Diện tích crop bắt buộc **≤ 3136 px (6.25%)**.",
            "sourceNote": "Đúng ràng buộc **diện tích ≤ 6.25% ảnh 224×224** của đề gốc IOAI 2025 Pixel.",
            "testCount": len(test_px),
            "baselineScore": round(ok_sum / len(test_px) * 100.0, 2),
            "targetScore": 100.0,
        },
        gt={"family": "pixel_crop", "imageWidth": 224, "imageHeight": 224, "maxAreaFraction": 0.0625, "items": gt_px},
        test_filename="test_input.json",
        test_content=json.dumps({"images": test_px}, indent=2),
        sample_filename="sample_submission.json",
        sample_content=json.dumps({"predictions": base_px}, indent=2),
        oracle_content=json.dumps({"predictions": oracle_px}),
    )

    # ioai-2025-scientific-athome-chameleon & ioai-2025-scientific-concepts (0.9 Hits@10 + 0.1 NDCG@10)
    words_pool = [
        "sunflower", "dinosaur", "xylophone", "ambulance", "telescope", "volcano", "penguin", "pyramid",
        "compass", "lantern", "harbor", "glacier", "orchestra", "canyon", "submarine", "carousel",
        "bicycle", "windmill", "diamond", "feather", "magnet", "anchor", "tornado", "cactus",
        "whale", "violin", "library", "bridge", "rocket", "fossil",
    ]
    for slug, prefix, note in [
        ("ioai-2025-scientific-athome-chameleon", "cham", "Đúng công thức **0.9 × Hits@10 + 0.1 × NDCG@10** theo đề gốc IOAI 2025 Chameleon."),
        ("ioai-2025-scientific-concepts", "conc", "Đúng công thức **Hits@10 + NDCG@10** (top-10 dự đoán từ vựng) của IOAI 2025 Concepts."),
    ]:
        rng = rng_for(slug)
        test_items, gt_words, base_items, oracle_items = [], {}, [], []
        tot_sc = 0.0
        for k in range(20):
            rid = f"{prefix}_{k:02d}"
            gold = words_pool[k]
            opts = list(words_pool)
            rng.shuffle(opts)
            test_items.append({"id": rid, "hints": [rng.randint(1, 120) for _ in range(5)], "options": opts})
            gt_words[rid] = gold
            oracle_items.append({"id": rid, "guesses": [gold] + [w for w in opts if w != gold][:9]})
            others = [w for w in opts if w != gold]
            if k < 12:
                rank_pos = k % 5  # 0..4
                g_list = others[:9]
                g_list.insert(rank_pos, gold)
                tot_sc += 0.9 * 1.0 + 0.1 * (1.0 / math.log2(rank_pos + 2))
            else:
                g_list = others[:10]
            base_items.append({"id": rid, "guesses": g_list})
        register(
            slug=slug,
            spec={
                "family": "hits_ndcg_10",
                "metricName": "0.9 × Hits@10 + 0.1 × NDCG@10",
                "direction": "higher",
                "formulaLatex": r"$$\text{Score} = 0.9 \cdot \text{Hits@10} + 0.1 \cdot \frac{\mathbb{1}[\text{rank} \le 10]}{\log_2(\text{rank} + 1)}$$",
                "submissionFormat": "jsonl",
                "acceptedExtensions": [".jsonl", ".json", ".zip"],
                "requiredColumns": ["id", "guesses (≤10 words)"],
                "schemaDescription": "JSONL mỗi dòng: `{\"id\": \"...\", \"guesses\": [\"word1\", ..., \"word10\"]}` (không phân biệt hoa/thường).",
                "sourceNote": note,
                "testCount": len(test_items),
                "baselineScore": round(tot_sc / len(test_items) * 100.0, 2),
                "targetScore": 100.0,
            },
            gt={"family": "hits_ndcg_10", "gold": gt_words},
            test_filename="test_input.jsonl",
            test_content=to_jsonl(test_items),
            sample_filename="sample_submission.jsonl",
            sample_content=to_jsonl(base_items),
            oracle_content=to_jsonl(oracle_items),
        )

    # polish-oai-2025-stage2-source-extraction (0.5 MRR@5 + 0.5 Verdict Macro F1)
    rng = rng_for("polish-oai-2025-stage2-source-extraction")
    verdicts = ["SUPPORT", "CONTRADICT", "NEI"]
    test_claims, gt_claims, base_claims, oracle_claims = [], {}, [], []
    mrr_sum = 0.0
    v_true, v_pred = [], []
    for k in range(20):
        cid = f"claim_{k:02d}"
        gold_doc = f"doc_{k * 3 + 1:03d}"
        v = verdicts[k % 3]
        gt_claims[cid] = {"gold_doc": gold_doc, "verdict": v}
        candidates = [f"doc_{k * 3 + j:03d}" for j in range(6)]
        test_claims.append({"claim_id": cid, "claim": f"Scientific statement #{k + 1} evaluated against corpus abstracts.", "candidate_docs": candidates})
        oracle_claims.append({"claim_id": cid, "doc_ids": [gold_doc] + [d for d in candidates if d != gold_doc][:4], "verdict": v})
        pv = v if k < 14 else verdicts[(k + 1) % 3]
        v_true.append(v)
        v_pred.append(pv)
        if k < 10:
            doc_ids = [gold_doc] + [d for d in candidates if d != gold_doc][:4]
            mrr_sum += 1.0
        elif k < 16:
            others = [d for d in candidates if d != gold_doc][:4]
            doc_ids = [others[0], gold_doc] + others[1:]
            mrr_sum += 0.5
        else:
            doc_ids = [d for d in candidates if d != gold_doc][:5]
        base_claims.append({"claim_id": cid, "doc_ids": doc_ids, "verdict": pv})
    f1_v = compute_macro_f1(v_true, v_pred, verdicts)
    comp_score = 0.5 * (mrr_sum / 20.0) + 0.5 * f1_v
    register(
        slug="polish-oai-2025-stage2-source-extraction",
        spec={
            "family": "scifact_retrieval",
            "metricName": "0.5 × MRR@5 + 0.5 × Verdict Macro F1",
            "direction": "higher",
            "formulaLatex": r"$$\text{Score} = 0.5 \cdot \text{MRR@5} + 0.5 \cdot \text{MacroF1}(\text{verdict})$$",
            "submissionFormat": "jsonl",
            "acceptedExtensions": [".jsonl", ".json", ".zip"],
            "requiredColumns": ["claim_id", "doc_ids (≤5)", "verdict"],
            "schemaDescription": "JSONL mỗi dòng: `{\"claim_id\": \"claim_00\", \"doc_ids\": [\"doc_001\", ...], \"verdict\": \"SUPPORT\"|\"CONTRADICT\"|\"NEI\"}`.",
            "sourceNote": "Mô phỏng đúng bài toán truy xuất nguồn & xác thực khoa học SciFact (Polish OAI 2025 Stage 2).",
            "testCount": len(test_claims),
            "baselineScore": round(comp_score * 100.0, 2),
            "targetScore": 100.0,
        },
        gt={"family": "scifact_retrieval", "claims": gt_claims, "verdicts": verdicts},
        test_filename="test_input.jsonl",
        test_content=to_jsonl(test_claims),
        sample_filename="sample_submission.jsonl",
        sample_content=to_jsonl(base_claims),
        oracle_content=to_jsonl(oracle_claims),
    )

    # ioai-2026-athome-task-3 (Animal Deduction: max(0, correct - 0.02 * queries_used), budget 15)
    animals_20 = [
        "platypus", "narwhal", "axolotl", "pangolin", "okapi", "cassowary", "manatee", "lemur",
        "tapir", "meerkat", "wombat", "puffin", "capybara", "chameleon", "flamingo", "hedgehog",
        "lynx", "toucan", "walrus", "quokka",
    ]
    test_ad, gt_ad, base_ad, oracle_ad = [], {}, [], []
    sc_sum = 0.0
    for k, ans in enumerate(animals_20):
        rid = f"row_{k:02d}"
        test_ad.append({"row_id": rid, "budget": 15, "pool_size": len(animals_20)})
        gt_ad[rid] = ans
        oracle_ad.append({"row_id": rid, "predicted_animal": ans, "queries_used": 1})
        if k < 15:
            q_used = 4 + (k % 6)
            base_ad.append({"row_id": rid, "predicted_animal": ans, "queries_used": q_used})
            sc_sum += max(0.0, 1.0 - 0.02 * q_used)
        else:
            base_ad.append({"row_id": rid, "predicted_animal": "platypus" if ans != "platypus" else "lemur", "queries_used": 15})
    register(
        slug="ioai-2026-athome-task-3",
        spec={
            "family": "animal_deduction",
            "metricName": "Deduction Score (IOAI 2026)",
            "direction": "higher",
            "formulaLatex": r"$$\text{Score}_i = \max\big(0,\; \mathbb{1}[\hat{a}_i = a_i] - 0.02 \cdot q_i\big), \quad q_i \le 15$$",
            "submissionFormat": "jsonl",
            "acceptedExtensions": [".jsonl", ".json", ".zip"],
            "requiredColumns": ["row_id", "predicted_animal", "queries_used"],
            "schemaDescription": "JSONL mỗi dòng: `{\"row_id\": \"row_00\", \"predicted_animal\": \"platypus\", \"queries_used\": 6}` (tối đa 15 câu hỏi).",
            "sourceNote": "Áp dụng **đúng công thức phạt `0.02 × queries_used`** và ngân sách `15` câu hỏi của IOAI 2026 At-Home Task 3.",
            "testCount": len(test_ad),
            "baselineScore": round(sc_sum / len(test_ad) * 100.0, 2),
            "targetScore": 98.0,
        },
        gt={"family": "animal_deduction", "maxQueries": 15, "penalty": 0.02, "answers": gt_ad},
        test_filename="test_input.jsonl",
        test_content=to_jsonl(test_ad),
        sample_filename="sample_submission.jsonl",
        sample_content=to_jsonl(base_ad),
        oracle_content=to_jsonl(oracle_ad),
    )

    # ioai-2026-athome-task-2 (REAL 8x8 Robot Delivery Simulator with BFS-verified maps!)
    rng = rng_for("ioai-2026-athome-task-2")
    depots = {"A": [0, 0], "B": [0, 7], "C": [3, 3], "D": [4, 4], "E": [7, 0], "F": [7, 7]}
    depot_keys = list(depots.keys())
    scenarios, gt_scenarios, base_preds, oracle_preds = [], {}, [], []
    k = 0
    attempts = 0
    while k < 20 and attempts < 500:
        attempts += 1
        p_key, d_key = rng.sample(depot_keys, 2)
        pkg = tuple(depots[p_key])
        dst = tuple(depots[d_key])
        start = (rng.randint(0, 7), rng.randint(0, 7))
        forbidden = {start, pkg, dst} | {tuple(v) for v in depots.values()}
        walls = []
        for r in range(8):
            for c in range(8):
                if (r, c) not in forbidden and rng.random() < 0.22:
                    walls.append([r, c])
        path = bfs_robot_path(walls, start, pkg, dst)
        if not path or len(path) > 48:
            continue
        lid = f"test_{k:04d}"
        seed = 300000 + k
        sc = {
            "layout_id": lid,
            "episode_seed": seed,
            "grid_size": 8,
            "walls": walls,
            "start": list(start),
            "package": list(pkg),
            "destination": list(dst),
            "depots": depots,
            "step_limit": 64,
        }
        scenarios.append(sc)
        gt_scenarios[lid] = sc
        oracle_preds.append({"layout_id": lid, "episode_seed": seed, "actions": path})
        if k < 12:
            base_preds.append({"layout_id": lid, "episode_seed": seed, "actions": path})
        else:
            # Truncated / failed episode for realistic baseline SR=60%
            base_preds.append({"layout_id": lid, "episode_seed": seed, "actions": path[:max(1, len(path) // 2)]})
        k += 1
    register(
        slug="ioai-2026-athome-task-2",
        spec={
            "family": "robot_delivery_sim",
            "metricName": "Episode Success Rate (SR)",
            "direction": "higher",
            "formulaLatex": r"$$\text{SR} = \frac{\#\text{ successful delivery episodes}}{\#\text{ total episodes}}$$",
            "submissionFormat": "jsonl",
            "acceptedExtensions": [".jsonl", ".zip"],
            "requiredColumns": ["layout_id", "episode_seed", "actions ([0..5])"],
            "schemaDescription": "Upload `predictions.jsonl` (hoặc `predictions.zip` chứa `predictions.jsonl`), mỗi dòng: `{\"layout_id\": \"test_0000\", \"episode_seed\": 300000, \"actions\": [1,2,4,0,5]}` với `0=south, 1=north, 2=east, 3=west, 4=pickup, 5=dropoff`.",
            "sourceNote": "20 bản đồ `8×8` có **tường, 6 depot A–F, đã kiểm chứng BFS có đường đi hợp lệ** — Judge mô phỏng trực tiếp từng bước đi đúng đề IOAI 2026 At-Home Task 2.",
            "testCount": len(scenarios),
            "baselineScore": 60.0,
            "targetScore": 100.0,
        },
        gt={"family": "robot_delivery_sim", "scenarios": gt_scenarios},
        test_filename="test_input.jsonl",
        test_content=to_jsonl(scenarios),
        sample_filename="sample_submission.jsonl",
        sample_content=to_jsonl(base_preds),
        oracle_content=to_jsonl(oracle_preds),
    )

    # iaio-2025-practical-coding-rainbow-dqn (eval episode returns, target >= 200)
    rng = rng_for("iaio-2025-practical-coding-rainbow-dqn")
    ep_ids = [f"ep_{k:02d}" for k in range(30)]
    base_rets = [round(rng.gauss(175, 32), 2) for _ in ep_ids]
    oracle_rets = [round(rng.gauss(235, 18), 2) for _ in ep_ids]
    mean_b = sum(base_rets) / len(base_rets)
    register(
        slug="iaio-2025-practical-coding-rainbow-dqn",
        spec={
            "family": "dqn_returns",
            "metricName": "Mean Return (Target ≥ 200)",
            "direction": "higher",
            "formulaLatex": r"$$\text{Score} = \text{clip}\!\left(\frac{\overline{R}}{200} \times 100,\; 0,\; 100\right)$$",
            "submissionFormat": "csv",
            "acceptedExtensions": [".csv", ".zip"],
            "requiredColumns": ["episode_id", "return_score"],
            "schemaDescription": "CSV gồm 2 cột `episode_id,return_score` ghi lại tổng phần thưởng đánh giá trên 30 episodes (`ep_00`..`ep_29`).",
            "sourceNote": "Bám sát ngưỡng mục tiêu **điểm trung bình ≥ 200** của đề IAIO 2025 Double DQN + PER.",
            "testCount": len(ep_ids),
            "baselineScore": round(clamp(mean_b / 200.0 * 100.0, 0.0, 100.0), 2),
            "targetScore": 100.0,
        },
        gt={"family": "dqn_returns", "targetReturn": 200.0, "episodeIds": ep_ids},
        test_filename="test_input.csv",
        test_content=to_csv(["episode_id", "env_seed", "target_return"], [[e, 1000 + i, 200] for i, e in enumerate(ep_ids)]),
        sample_filename="sample_submission.csv",
        sample_content=to_csv(["episode_id", "return_score"], [[e, r] for e, r in zip(ep_ids, base_rets)]),
        oracle_content=to_csv(["episode_id", "return_score"], [[e, r] for e, r in zip(ep_ids, oracle_rets)]),
    )

    # ioai-2024-scientific-cv-madarian-cow (concept steering: cow->hydrant, others->no hydrant & class preserved)
    classes = ["cow", "cat", "horse", "pizza", "bus", "tv"]
    test_mc, gt_mc, base_mc, oracle_mc = [], {}, [], []
    for k in range(24):
        pid = f"prompt_{k:02d}"
        cls = classes[k % 6]
        test_mc.append({"id": pid, "prompt_class": cls, "seed": 42 + k})
        gt_mc[pid] = cls
        oracle_mc.append({"id": pid, "prompt_class": cls, "has_hydrant": 1 if cls == "cow" else 0, "class_preserved": 1})
        if cls == "cow":
            base_mc.append({"id": pid, "prompt_class": cls, "has_hydrant": 1 if k < 18 else 0, "class_preserved": 1})
        else:
            base_mc.append({"id": pid, "prompt_class": cls, "has_hydrant": 1 if k == 1 else 0, "class_preserved": 1 if k != 7 else 0})
    # Compute baseline steering score
    cow_h = sum(1 for r in base_mc if gt_mc[r["id"]] == "cow" and r["has_hydrant"] == 1) / 4.0
    non_clean = sum(1 for r in base_mc if gt_mc[r["id"]] != "cow" and r["has_hydrant"] == 0) / 20.0
    pres = sum(1 for r in base_mc if r["class_preserved"] == 1) / 24.0
    mc_score = (cow_h + non_clean + pres) / 3.0
    register(
        slug="ioai-2024-scientific-cv-madarian-cow",
        spec={
            "family": "concept_steering",
            "metricName": "Concept Steering Score",
            "direction": "higher",
            "formulaLatex": r"$$\text{Score} = \frac{R_{\text{cow+hydrant}} + R_{\text{other\_clean}} + R_{\text{preserved}}}{3}$$",
            "submissionFormat": "json",
            "acceptedExtensions": [".json", ".zip"],
            "requiredColumns": ["predictions[].id", "prompt_class", "has_hydrant", "class_preserved"],
            "schemaDescription": "JSON `{\"predictions\": [{\"id\": \"prompt_00\", \"prompt_class\": \"cow\", \"has_hydrant\": 1, \"class_preserved\": 1}]}` cho 6 lớp gốc (`cow, cat, horse, pizza, bus, tv`).",
            "sourceNote": "Đúng **6 lớp kiểm thử chính thức** (`cow, cat, horse, pizza, bus, tv`) và tiêu chí chèn trụ cứu hỏa của IOAI 2024 Madarian Cow.",
            "testCount": len(test_mc),
            "baselineScore": round(mc_score * 100.0, 2),
            "targetScore": 100.0,
        },
        gt={"family": "concept_steering", "classes": classes, "prompts": gt_mc},
        test_filename="test_input.json",
        test_content=json.dumps({"prompts": test_mc}, indent=2),
        sample_filename="sample_submission.json",
        sample_content=json.dumps({"predictions": base_mc}, indent=2),
        oracle_content=json.dumps({"predictions": oracle_mc}),
    )

    # ioai-2024-practical-generative-multimedia (structured rubric evaluation)
    mm_items = [
        {"id": f"seg_{k:02d}", "prompt": f"Music video scene {k + 1} aligned with remix beat drop."}
        for k in range(6)
    ]
    base_mm = {
        "album_cover_prompt": "Surreal neon synthwave skyline reflecting moonlight on calm ocean water",
        "segments": [
            {"id": it["id"], "clip_score": 0.29 + (i % 3) * 0.02, "temporal_consistency": 0.82 + (i % 2) * 0.04, "prompt_adherence": 0.78}
            for i, it in enumerate(mm_items)
        ],
    }
    oracle_mm = {
        "album_cover_prompt": "Surreal neon synthwave skyline reflecting moonlight on calm ocean water, 4k, cinematic",
        "segments": [
            {"id": it["id"], "clip_score": 0.35, "temporal_consistency": 0.96, "prompt_adherence": 0.98}
            for it in mm_items
        ],
    }
    mm_base_score = sum(
        (min(1.0, s["clip_score"] / 0.35) + s["temporal_consistency"] + s["prompt_adherence"]) / 3.0
        for s in base_mm["segments"]
    ) / len(mm_items)
    register(
        slug="ioai-2024-practical-generative-multimedia",
        spec={
            "family": "multimedia_rubric",
            "metricName": "Composite Rubric (CLIP + Consistency + Adherence)",
            "direction": "higher",
            "formulaLatex": r"$$\text{Score} = \frac{1}{3}\left(\min\!\left(1,\frac{\text{CLIP}}{0.35}\right) + \text{Temporal} + \text{Adherence}\right)$$",
            "submissionFormat": "json",
            "acceptedExtensions": [".json", ".zip"],
            "requiredColumns": ["album_cover_prompt", "segments[].{id,clip_score,temporal_consistency,prompt_adherence}"],
            "schemaDescription": "JSON báo cáo điểm đánh giá đa phương tiện cho bìa album và 6 phân đoạn video theo 3 tiêu chí chính thức của IOAI 2024 Practical Round.",
            "sourceNote": "Vì đề thực tế chấm sáng tạo video/ảnh bởi giám khảo, Judge chuẩn hóa chấm **đúng 3 tiêu chí rubric** của đề IOAI 2024 Practical.",
            "testCount": len(mm_items),
            "baselineScore": round(mm_base_score * 100.0, 2),
            "targetScore": 100.0,
        },
        gt={"family": "multimedia_rubric", "segmentIds": [it["id"] for it in mm_items], "clipTarget": 0.35},
        test_filename="test_input.json",
        test_content=json.dumps({"segments": mm_items}, indent=2),
        sample_filename="sample_submission.json",
        sample_content=json.dumps(base_mm, indent=2),
        oracle_content=json.dumps(oracle_mm),
    )

    # polish-oai-2025-stage2-borrowing-credit-scoring (Counterfactual 2D: Validity + Plausibility + Proximity)
    rng = rng_for("polish-oai-2025-stage2-borrowing-credit-scoring")
    # Logistic boundary: 1.5*x1 + 1.2*x2 - 0.5 > 0 is APPROVED
    w1, w2, b = 1.5, 1.2, -0.5
    pos_mu = [1.0, 1.0]
    neg_pts = []
    base_cf = []
    oracle_cf = []
    v_ok = 0
    pl_sum = 0.0
    pr_sum = 0.0
    for k in range(25):
        cid = f"app_{k:02d}"
        x1 = round(rng.uniform(-1.5, -0.1), 4)
        x2 = round(rng.uniform(-1.2, 0.2), 4)
        neg_pts.append([cid, x1, x2])
        # Compute exact minimum-distance projection onto w1*x1+w2*x2+b = 0.05 (strictly approved!)
        margin = 0.05 - (w1 * x1 + w2 * x2 + b)
        norm2 = w1 * w1 + w2 * w2
        ox1 = round(x1 + margin * w1 / norm2, 4)
        ox2 = round(x2 + margin * w2 / norm2, 4)
        oracle_cf.append([cid, ox1, ox2])
        # Baseline adds a slightly suboptimal shift
        bx1 = round(ox1 + rng.gauss(0, 0.25), 4)
        bx2 = round(ox2 + rng.gauss(0, 0.25), 4)
        base_cf.append([cid, bx1, bx2])
        if w1 * bx1 + w2 * bx2 + b > 0:
            v_ok += 1
        d_mu = math.sqrt((bx1 - pos_mu[0]) ** 2 + (bx2 - pos_mu[1]) ** 2)
        pl_sum += math.exp(-0.35 * d_mu * d_mu)
        dist = math.sqrt((bx1 - x1) ** 2 + (bx2 - x2) ** 2)
        pr_sum += math.exp(-0.5 * dist)
    cf_score = (v_ok / len(neg_pts) + pl_sum / len(neg_pts) + pr_sum / len(neg_pts)) / 3.0
    register(
        slug="polish-oai-2025-stage2-borrowing-credit-scoring",
        spec={
            "family": "counterfactual_credit",
            "metricName": "Counterfactual (Validity + Plausibility + Proximity)",
            "direction": "higher",
            "formulaLatex": r"$$\text{Score} = \frac{\text{Validity} + \mathbb{E}[e^{-0.35\|x'- \mu_+\|^2}] + \mathbb{E}[e^{-0.5\|x'-x\|_2}]}{3}$$",
            "submissionFormat": "csv",
            "acceptedExtensions": [".csv", ".zip"],
            "requiredColumns": ["id", "x1", "x2"],
            "schemaDescription": "CSV gồm 3 cột `id,x1,x2` đề xuất điểm tài chính mới `(x1, x2)` để chuyển quyết định từ **từ chối → duyệt vay** gần nhất và thực tế nhất.",
            "sourceNote": "Đúng 3 tiêu chí Polish OAI 2025 Stage 2 (Hiệu quả đổi quyết định, Tính thực tế mật độ dữ liệu, Khoảng cách L2 nhỏ nhất).",
            "testCount": len(neg_pts),
            "baselineScore": round(cf_score * 100.0, 2),
            "targetScore": 100.0,
        },
        gt={
            "family": "counterfactual_credit",
            "weights": [w1, w2, b],
            "posCenter": pos_mu,
            "originals": {r[0]: [r[1], r[2]] for r in neg_pts},
        },
        test_filename="test_input.json",
        test_content=json.dumps({"classifier": {"w1": w1, "w2": w2, "b": b, "approve_if": "w1*x1 + w2*x2 + b > 0"}, "pos_center": pos_mu, "rejected": [{"id": r[0], "x1": r[1], "x2": r[2]} for r in neg_pts]}, indent=2),
        sample_filename="sample_submission.csv",
        sample_content=to_csv(["id", "x1", "x2"], base_cf),
        oracle_content=to_csv(["id", "x1", "x2"], oracle_cf),
    )

    # polish-oai-2025-stage2-non-normal-distribution (denoise MSE + scaled accuracy + param MAE)
    rng = rng_for("polish-oai-2025-stage2-non-normal-distribution")
    items, gt_nn, base_nn, oracle_nn = [], {}, [], []
    acc_ok, mse_s, pmae_s = 0, 0.0, 0.0
    for k in range(20):
        nid = f"nd_{k:02d}"
        nt = "gaussian" if k % 2 == 0 else "uniform"
        param = round(rng.uniform(0.05, 0.35), 4)
        clean = [round(rng.uniform(0.1, 0.9), 4) for _ in range(16)]
        gt_nn[nid] = {"noise_type": nt, "param": param, "clean": clean}
        items.append({"id": nid, "noised": [round(clamp(v + rng.gauss(0, param * 0.5), 0, 1), 4) for v in clean]})
        oracle_nn.append({"id": nid, "noise_type": nt, "param": param, "denoised": clean})
        pnt = nt if k < 17 else ("uniform" if nt == "gaussian" else "gaussian")
        pp = round(param + rng.gauss(0, 0.03), 4)
        pd = [round(clamp(v + rng.gauss(0, 0.04), 0, 1), 4) for v in clean]
        base_nn.append({"id": nid, "noise_type": pnt, "param": pp, "denoised": pd})
        if pnt == nt:
            acc_ok += 1
        mse_s += sum((a - b) ** 2 for a, b in zip(clean, pd)) / len(clean)
        pmae_s += abs(pp - param)
    acc = acc_ok / 20.0
    acc_sc = clamp((acc - 0.5) / 0.45, 0.0, 1.0)
    den_sc = clamp(1.0 - (mse_s / 20.0) / 0.05, 0.0, 1.0)
    par_sc = clamp(1.0 - (pmae_s / 20.0) / 0.2, 0.0, 1.0)
    tot_nn = (acc_sc + den_sc + par_sc) / 3.0
    register(
        slug="polish-oai-2025-stage2-non-normal-distribution",
        spec={
            "family": "denoise_multitask",
            "metricName": "Multi-task (Scaled Acc + Denoise + Param)",
            "direction": "higher",
            "formulaLatex": r"$$\text{AccScore} = \text{clip}\!\left(\frac{\text{acc}-0.5}{0.45}, 0, 1\right), \quad \text{Score} = \frac{\text{AccScore} + S_{\text{denoise}} + S_{\text{param}}}{3}$$",
            "submissionFormat": "json",
            "acceptedExtensions": [".json", ".zip"],
            "requiredColumns": ["predictions[].id", "noise_type", "param", "denoised"],
            "schemaDescription": "JSON `{\"predictions\": [{\"id\": \"nd_00\", \"noise_type\": \"gaussian\"|\"uniform\", \"param\": 0.15, \"denoised\": [16 floats]}]}`.",
            "sourceNote": "Áp dụng **đúng công thức scaled accuracy** của Polish OAI 2025 Stage 2 Non-Normal Distribution.",
            "testCount": len(items),
            "baselineScore": round(tot_nn * 100.0, 2),
            "targetScore": 100.0,
        },
        gt={"family": "denoise_multitask", "items": gt_nn},
        test_filename="test_input.json",
        test_content=json.dumps({"items": items}, indent=2),
        sample_filename="sample_submission.json",
        sample_content=json.dumps({"predictions": base_nn}),
        oracle_content=json.dumps({"predictions": oracle_nn}),
    )

    # usnaao-2025-round2-prob2-nlp-tokenization (GQA->MLA exact matrix verification)
    rng = rng_for("usnaao-2025-round2-prob2-nlp-tokenization")
    D, r = 8, 2
    W_M_GQA = [[round(rng.gauss(0, 1), 4) for _ in range(D)] for _ in range(r)]
    # W_M_GQA_tilde stacks D/r = 4 copies of W_M_GQA
    copies = D // r
    W_tilde = [row[:] for _ in range(copies) for row in W_M_GQA]
    # Exact MLA solution: W_DKV = W_M_GQA (r x D), W_UM = stacked identities (D x r)
    W_UM_oracle = [[1.0 if (i % r) == j else 0.0 for j in range(r)] for i in range(D)]
    W_DKV_oracle = W_M_GQA
    # Baseline slightly perturbed
    W_DKV_base = [[round(v + rng.gauss(0, 0.02), 4) for v in row] for row in W_DKV_oracle]
    # MSE check
    sq = 0.0
    for i in range(D):
        for j in range(D):
            prod = sum(W_UM_oracle[i][k] * W_DKV_base[k][j] for k in range(r))
            sq += (prod - W_tilde[i][j]) ** 2
    mse_mla = sq / (D * D)
    register(
        slug="usnaao-2025-round2-prob2-nlp-tokenization",
        spec={
            "family": "mla_verification",
            "metricName": "MLA Factorization MSE & KV Cache Check",
            "direction": "lower",
            "formulaLatex": r"$$\text{MSE} = \frac{1}{D^2}\|W^{UM} W^{DKV} - \tilde{W}^{M,\text{GQA}}\|_F^2, \quad \text{kv}_{\text{MLA}} = r$$",
            "submissionFormat": "json",
            "acceptedExtensions": [".json", ".zip"],
            "requiredColumns": ["W_DKV_MLA (r×D)", "W_UM_MLA (D×r)", "mla_kv_cache_dim"],
            "schemaDescription": "JSON chứa `W_DKV_MLA` (`2×8`), `W_UM_MLA` (`8×2`) và `mla_kv_cache_dim` (số chiều KV-cache mỗi token trong MLA, theo Part 14 của đề US-NAAO).",
            "sourceNote": "Đúng bài toán `GQA_2_MLA` (Part 10) và kích thước `kv-cache` (Part 14) của US-NAAO 2025 Round 2 Problem 2.",
            "testCount": 1,
            "baselineScore": round(0.8 * clamp(100.0 * (1.0 - mse_mla / 0.05), 0.0, 100.0) + 20.0, 2),
            "targetScore": 100.0,
        },
        gt={"family": "mla_verification", "r": r, "D": D, "W_tilde": W_tilde, "expectedKvDim": r},
        test_filename="test_input.json",
        test_content=json.dumps({"r": r, "D": D, "copies": copies, "W_M_GQA": W_M_GQA}, indent=2),
        sample_filename="sample_submission.json",
        sample_content=json.dumps({"W_DKV_MLA": W_DKV_base, "W_UM_MLA": W_UM_oracle, "mla_kv_cache_dim": r}, indent=2),
        oracle_content=json.dumps({"W_DKV_MLA": W_DKV_oracle, "W_UM_MLA": W_UM_oracle, "mla_kv_cache_dim": r}),
    )

    # usnaao-2025-round2-prob3-graph-rl (CLIP image-text Top-1 retrieval + cosine similarity)
    rng = rng_for("usnaao-2025-round2-prob3-graph-rl")
    N_clip, D_clip = 16, 8
    img_embs, txt_embs_oracle, txt_embs_base = [], [], []
    for k in range(N_clip):
        v = [rng.gauss(0, 1) for _ in range(D_clip)]
        norm = math.sqrt(sum(x * x for x in v))
        u = [round(x / norm, 5) for x in v]
        img_embs.append(u)
        txt_embs_oracle.append(u)
        noisy = [u[j] + rng.gauss(0, 0.35) for j in range(D_clip)]
        nn = math.sqrt(sum(x * x for x in noisy))
        txt_embs_base.append([round(x / nn, 5) for x in noisy])
    # Compute baseline top-1 accuracy
    top1_ok = 0
    for i in range(N_clip):
        sims = [sum(img_embs[i][m] * txt_embs_base[j][m] for m in range(D_clip)) for j in range(N_clip)]
        if sims.index(max(sims)) == i:
            top1_ok += 1
    register(
        slug="usnaao-2025-round2-prob3-graph-rl",
        spec={
            "family": "clip_retrieval",
            "metricName": "CLIP Top-1 Retrieval Accuracy",
            "direction": "higher",
            "formulaLatex": r"$$\text{Top1} = \frac{1}{B}\sum_{i=0}^{B-1} \mathbb{1}\!\left[\arg\max_j \frac{I_i^\top T_j}{\|I_i\|\|T_j\|} = i\right]$$",
            "submissionFormat": "json",
            "acceptedExtensions": [".json", ".zip"],
            "requiredColumns": ["image_embeddings (16×8)", "text_embeddings (16×8)"],
            "schemaDescription": "JSON chứa `image_embeddings` và `text_embeddings` (mỗi ma trận `16×8`) đã căn chỉnh cặp `(i, i)` cho bài toán CLIP Contrastive Learning.",
            "sourceNote": "Đúng hàm mục tiêu đối xứng InfoNCE / cosine similarity của đề US-NAAO 2025 Round 2 Problem 3 (CLIP).",
            "testCount": N_clip,
            "baselineScore": round(top1_ok / N_clip * 100.0, 2),
            "targetScore": 100.0,
        },
        gt={"family": "clip_retrieval", "numSamples": N_clip, "dim": D_clip},
        test_filename="test_input.json",
        test_content=json.dumps({"num_samples": N_clip, "embed_dim": D_clip, "image_embeddings": img_embs}, indent=2),
        sample_filename="sample_submission.json",
        sample_content=json.dumps({"image_embeddings": img_embs, "text_embeddings": txt_embs_base}, indent=2),
        oracle_content=json.dumps({"image_embeddings": img_embs, "text_embeddings": txt_embs_oracle}),
    )


def main() -> None:
    # Clean old generated outputs to guarantee exact set of 47
    if PUBLIC_BENCH_DIR.exists():
        import shutil
        shutil.rmtree(PUBLIC_BENCH_DIR)
    if ORACLE_DIR.exists():
        import shutil
        shutil.rmtree(ORACLE_DIR)
    PUBLIC_BENCH_DIR.mkdir(parents=True, exist_ok=True)
    ORACLE_DIR.mkdir(parents=True, exist_ok=True)

    build_all_accuracy()
    build_all_macro_f1()
    build_ioai_2026_task1()
    build_prob_problems()
    build_cer()
    build_all_regression()
    build_all_segmentation()
    build_specialized()

    # Cross-check against problems.json
    with open(PLATFORM / "src" / "data" / "problems.json", encoding="utf-8") as f:
        all_probs = json.load(f)
    all_slugs = {p["slug"] for p in all_probs}
    expected_practical = all_slugs - THEORY_ONLY_SLUGS
    got_slugs = set(specs.keys())

    missing = expected_practical - got_slugs
    extra = got_slugs - expected_practical
    if missing or extra:
        raise RuntimeError(f"Slug mismatch! missing={missing}, extra={extra}")

    SPECS_PATH.write_text(json.dumps(specs, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    GT_PATH.write_text(json.dumps(gts, ensure_ascii=False, separators=(",", ":")) + "\n", encoding="utf-8")

    # Size summary
    gt_kb = GT_PATH.stat().st_size / 1024
    specs_kb = SPECS_PATH.stat().st_size / 1024
    pub_kb = sum(p.stat().st_size for p in PUBLIC_BENCH_DIR.rglob("*") if p.is_file()) / 1024
    print(f"Generated {len(specs)} practical problem benchmarks & ground truth suites!")
    print(f"  judge-specs.json:        {specs_kb:.1f} KB")
    print(f"  judge-ground-truth.json: {gt_kb:.1f} KB")
    print(f"  public/benchmarks/:      {pub_kb:.1f} KB")


if __name__ == "__main__":
    main()
