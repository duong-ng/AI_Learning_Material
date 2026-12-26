#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
Standalone Python CLI Judge for all 47 practical AI Olympiad VN problems.
Mirrors src/lib/judge-engine.ts identically with zero external dependencies.

Usage:
  python local_judge.py --self-test
  python local_judge.py --problem <slug> --submission <path>
"""

from __future__ import annotations

import argparse
import csv
import io
import json
import math
import sys
import zipfile
from pathlib import Path
from typing import Any, Dict, List

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
PLATFORM = ROOT / "platform"
SPECS_PATH = PLATFORM / "src" / "data" / "judge-specs.json"
GT_PATH = PLATFORM / "src" / "data" / "judge-ground-truth.json"
PUBLIC_BENCH = PLATFORM / "public" / "benchmarks"
ORACLE_DIR = Path(__file__).resolve().parent / "oracle_submissions"


def clamp(v: float, lo: float, hi: float) -> float:
    return max(lo, min(hi, v))


def parse_csv(raw: str) -> tuple[List[str], List[Dict[str, str]]]:
    text = raw.lstrip("\ufeff")
    reader = csv.DictReader(io.StringIO(text))
    if not reader.fieldnames:
        raise ValueError("Empty CSV")
    headers = [h.strip() for h in reader.fieldnames]
    rows = [{k.strip(): (v or "").strip() for k, v in r.items() if k is not None} for r in reader]
    return headers, rows


def parse_json_or_jsonl(raw: str) -> List[Any]:
    t = raw.lstrip("\ufeff").strip()
    if not t:
        raise ValueError("Empty JSON/JSONL")
    if t.startswith("["):
        return json.loads(t)
    if t.startswith("{"):
        lines = [l for l in t.splitlines() if l.strip()]
        if len(lines) > 1:
            try:
                return [json.loads(l) for l in lines]
            except json.JSONDecodeError:
                pass
        obj = json.loads(t)
        return obj["predictions"] if isinstance(obj, dict) and isinstance(obj.get("predictions"), list) else [obj]
    raise ValueError("Invalid JSON/JSONL")


def compute_macro_f1(y_true: List[str], y_pred: List[str], classes: List[str]) -> float:
    f1s = []
    for c in classes:
        tp = sum(1 for a, b in zip(y_true, y_pred) if a == c and b == c)
        fp = sum(1 for a, b in zip(y_true, y_pred) if a != c and b == c)
        fn = sum(1 for a, b in zip(y_true, y_pred) if a == c and b != c)
        prec = tp / (tp + fp) if (tp + fp) else 0.0
        rec = tp / (tp + fn) if (tp + fn) else 0.0
        f1s.append(2 * prec * rec / (prec + rec) if (prec + rec) else 0.0)
    return sum(f1s) / len(f1s) if f1s else 0.0


def compute_balanced_acc(y_true: List[str], y_pred: List[str], classes: List[str]) -> float:
    recs = []
    for c in classes:
        pos = sum(1 for a in y_true if a == c)
        if pos:
            recs.append(sum(1 for a, b in zip(y_true, y_pred) if a == c and b == c) / pos)
    return sum(recs) / len(recs) if recs else 0.0


def compute_roc_auc(y_true: List[int], y_score: List[float]) -> float:
    pairs = sorted(zip(y_score, y_true), key=lambda x: x[0])
    n_pos = sum(y_true)
    n_neg = len(y_true) - n_pos
    if n_pos == 0 or n_neg == 0:
        return 0.5
    ranks = [0.0] * len(pairs)
    i = 0
    while i < len(pairs):
        j = i
        while j + 1 < len(pairs) and pairs[j + 1][0] == pairs[i][0]:
            j += 1
        avg = (i + j) / 2.0 + 1.0
        for k in range(i, j + 1):
            ranks[k] = avg
        i = j + 1
    pos_r = sum(r for r, (_, y) in zip(ranks, pairs) if y == 1)
    return (pos_r - n_pos * (n_pos + 1) / 2.0) / (n_pos * n_neg)


def compute_log_loss(y_true: List[int], y_prob: List[float]) -> float:
    eps = 1e-15
    return sum(-(y * math.log(clamp(p, eps, 1 - eps)) + (1 - y) * math.log(1 - clamp(p, eps, 1 - eps))) for y, p in zip(y_true, y_prob)) / len(y_true)


def box_iou(a: List[float], b: List[float]) -> float:
    inter = max(0.0, min(a[2], b[2]) - max(a[0], b[0])) * max(0.0, min(a[3], b[3]) - max(a[1], b[1]))
    aa = max(0.0, a[2] - a[0]) * max(0.0, a[3] - a[1])
    ab = max(0.0, b[2] - b[0]) * max(0.0, b[3] - b[1])
    u = aa + ab - inter
    return inter / u if u > 0 else 0.0


def compute_map50(gt_by_img: Dict[str, Any], pred_by_img: Dict[str, Any], num_classes: int, thr: float = 0.5) -> float:
    aps = []
    for cls in range(num_classes):
        total_gt = 0
        gt_cls: Dict[str, List[Any]] = {}
        for img_id, boxes in gt_by_img.items():
            cb = [[[b[0], b[1], b[2], b[3]], False] for b in boxes if round(b[4]) == cls]
            if cb:
                gt_cls[img_id] = cb
                total_gt += len(cb)
        if not total_gt:
            continue
        preds = [(float(b[5] if len(b) > 5 else 1.0), iid, [float(b[0]), float(b[1]), float(b[2]), float(b[3])])
                 for iid, boxes in pred_by_img.items() for b in boxes if round(b[4]) == cls]
        preds.sort(key=lambda x: -x[0])
        tps, fps = [], []
        for _, iid, pb in preds:
            best_iou, best_idx = 0.0, -1
            for idx, (gb, used) in enumerate(gt_cls.get(iid, [])):
                if used:
                    continue
                iou = box_iou(pb, gb)
                if iou > best_iou:
                    best_iou, best_idx = iou, idx
            if best_iou >= thr and best_idx >= 0:
                gt_cls[iid][best_idx][1] = True
                tps.append(1.0)
                fps.append(0.0)
            else:
                tps.append(0.0)
                fps.append(1.0)
        ctp, cfp = 0.0, 0.0
        mrec, mpre = [0.0], [0.0]
        for tp, fp in zip(tps, fps):
            ctp += tp
            cfp += fp
            mrec.append(ctp / total_gt)
            mpre.append(ctp / (ctp + cfp))
        mrec.append(1.0)
        mpre.append(0.0)
        for i in range(len(mpre) - 2, -1, -1):
            mpre[i] = max(mpre[i], mpre[i + 1])
        aps.append(sum((mrec[i] - mrec[i - 1]) * mpre[i] for i in range(1, len(mrec)) if mrec[i] != mrec[i - 1]))
    return sum(aps) / len(aps) if aps else 0.0


def evaluate(slug: str, raw: str, specs: Dict[str, Any], gts: Dict[str, Any]) -> Dict[str, Any]:
    spec = specs[slug]
    gt = gts[slug]
    fam = gt["family"]
    try:
        if fam in ("accuracy", "macro_f1", "old_new_accuracy", "scaled_balanced_accuracy"):
            headers, rows = parse_csv(raw)
            id_col, t_col = gt["idCol"], gt["targetCol"]
            if id_col not in headers or t_col not in headers or not rows:
                return {"verdict": "FORMAT_ERROR", "score": 0.0, "msg": "Missing required columns"}
            labels = gt["labels"]
            exp_ids = list(labels.keys())
            pmap = {r[id_col]: r[t_col] for r in rows if r.get(id_col)}
            y_true = [str(labels[i]) for i in exp_ids]
            y_pred = [pmap.get(i, "__MISSING__") for i in exp_ids]
            if not any(i in pmap for i in exp_ids):
                return {"verdict": "FORMAT_ERROR", "score": 0.0, "msg": "No matching IDs"}
            if fam == "accuracy":
                sc = sum(1 for a, b in zip(y_true, y_pred) if a == b) / len(y_true) * 100
            elif fam == "macro_f1":
                sc = compute_macro_f1(y_true, y_pred, gt["classes"]) * 100
            elif fam == "old_new_accuracy":
                oset, nset = set(gt["oldClasses"]), set(gt["newClasses"])
                oa = sum(1 for a, b in zip(y_true, y_pred) if a in oset and a == b) / sum(1 for a in y_true if a in oset)
                na = sum(1 for a, b in zip(y_true, y_pred) if a in nset and a == b) / sum(1 for a in y_true if a in nset)
                sc = (0.5 * oa + 0.5 * na) * 100
            else:
                ba = compute_balanced_acc(y_true, y_pred, gt["classes"])
                sc = 0.0 if ba <= 0.75 else (100.0 if ba >= 0.98 else 100.0 * (ba - 0.75) / 0.23)
            return {"verdict": "OK", "score": round(sc, 2)}

        if fam in ("roc_auc", "log_loss"):
            headers, rows = parse_csv(raw)
            id_col, t_col = gt["idCol"], gt["targetCol"]
            if id_col not in headers or t_col not in headers or not rows:
                return {"verdict": "FORMAT_ERROR", "score": 0.0, "msg": "Missing columns"}
            labels = gt["labels"]
            exp_ids = list(labels.keys())
            pmap = {r[id_col]: float(r[t_col]) for r in rows if r.get(id_col) and r.get(t_col) != ""}
            y_true = [int(labels[i]) for i in exp_ids]
            y_score = [pmap.get(i, 0.5) for i in exp_ids]
            if fam == "roc_auc":
                sc = compute_roc_auc(y_true, y_score) * 100
            else:
                sc = clamp(100 * (1 - compute_log_loss(y_true, y_score) / math.log(2)), 0, 100)
            return {"verdict": "OK", "score": round(sc, 2)}

        if fam == "cer":
            headers, rows = parse_csv(raw)
            id_col, t_col = gt["idCol"], gt["targetCol"]
            if id_col not in headers or t_col not in headers:
                return {"verdict": "FORMAT_ERROR", "score": 0.0}
            pmap = {r[id_col]: r[t_col] for r in rows if r.get(id_col)}
            tot_c = errs = 0
            for i, t in gt["labels"].items():
                p = pmap.get(i, "")
                tot_c += len(t)
                errs += sum(1 for a, b in zip(t, p) if a != b) + abs(len(t) - len(p))
            cer = errs / tot_c
            return {"verdict": "OK", "score": round(clamp(100 * (1 - cer / 0.15), 0, 100), 2)}

        if fam == "regression":
            headers, rows = parse_csv(raw)
            id_col, tcols = gt["idCol"], gt["targetCols"]
            if any(c not in headers for c in [id_col] + tcols):
                return {"verdict": "FORMAT_ERROR", "score": 0.0}
            pmap = {r[id_col]: [float(r[c]) for c in tcols] for r in rows if r.get(id_col)}
            sq = ab = 0.0
            n = 0
            for i, tv in gt["labels"].items():
                pv = pmap[i]
                for a, b in zip(tv, pv):
                    sq += (b - a) ** 2
                    ab += abs(b - a)
                    n += 1
            raw_m = sq / n if gt["metricKind"] == "mse" else (math.sqrt(sq / n) if gt["metricKind"] == "rmse" else ab / n)
            return {"verdict": "OK", "score": round(clamp(100 * (1 - raw_m / gt["scaleRef"]), 0, 100), 2)}

        if fam == "pendulum_exp_score":
            headers, rows = parse_csv(raw)
            cols = gt["columns"]
            if any(c not in headers for c in cols) or not rows:
                return {"verdict": "FORMAT_ERROR", "score": 0.0}
            r = rows[0]
            tr = gt["truth"]
            s = [
                math.exp(-10 * abs(float(r["l"]) - tr["l"])),
                math.exp(-10 * abs(float(r["miu"]) - tr["miu"])),
                math.exp(-1 * abs(float(r["F"]) - tr["F"])),
                math.exp(-10 * abs(float(r["t_nextzerotheta"]) - tr["t_nextzerotheta"])),
                math.exp(-10 * abs(float(r["t_Fput"]) - tr["t_Fput"])),
            ]
            return {"verdict": "OK", "score": round(sum(s) / 5.0 * 100.0, 2)}

        if fam == "segmentation":
            arr = parse_json_or_jsonl(raw)
            pmap = {str(it["id"]): [round(float(x)) for x in it["mask"]] for it in arr}
            masks, ml = gt["masks"], gt["maskLength"]
            if gt["mode"] == "mean_iou":
                ious = []
                for c in range(gt["numClasses"]):
                    inter = sum(1 for i, g in masks.items() for a, b in zip(g, pmap.get(i, [-1]*ml)) if a == c and b == c)
                    union = sum(1 for i, g in masks.items() for a, b in zip(g, pmap.get(i, [-1]*ml)) if a == c or b == c)
                    if union:
                        ious.append(inter / union)
                sc = sum(ious) / len(ious) * 100
            elif gt["mode"] == "weighted_acc":
                ws = gt["weights"]
                ts = tm = 0
                for i, g in masks.items():
                    for a, b in zip(g, pmap.get(i, [-1]*ml)):
                        w = ws[str(a)]
                        tm += w
                        if a == b:
                            ts += w
                sc = ts / tm * 100
            else:
                ds, ok = [], 0
                for i, g in masks.items():
                    p = pmap.get(i, [0]*ml)
                    inter = sum(1 for a, b in zip(g, p) if a > 0 and b > 0)
                    den = sum(1 for a in g if a > 0) + sum(1 for b in p if b > 0)
                    ds.append(1.0 if den == 0 else 2.0 * inter / den)
                    if (sum(1 for a in g if a > 0) > 0) == (sum(1 for b in p if b > 0) > 0):
                        ok += 1
                sc = (0.5 * sum(ds) / len(ds) + 0.5 * ok / len(masks)) * 100
            return {"verdict": "OK", "score": round(sc, 2)}

        if fam == "detection_map":
            arr = parse_json_or_jsonl(raw)
            pb = {str(it["image_id"]): it["boxes"] for it in arr}
            return {"verdict": "OK", "score": round(compute_map50(gt["boxes"], pb, gt["numClasses"], gt["iouThreshold"]) * 100, 2)}

        if fam == "pixel_crop":
            arr = parse_json_or_jsonl(raw)
            pmap = {str(it["image_id"]): it for it in arr}
            img_a = gt["imageWidth"] * gt["imageHeight"]
            ok = 0
            for iid, g in gt["items"].items():
                p = pmap.get(iid)
                if not p:
                    continue
                w, h = max(0, p["x2"] - p["x1"]), max(0, p["y2"] - p["y1"])
                if w * h <= 0 or (w * h) / img_a > gt["maxAreaFraction"] + 1e-9:
                    continue
                if str(p["label"]).lower().strip() != g["label"].lower():
                    continue
                gx1, gy1, gx2, gy2 = g["box"]
                inter = max(0, min(p["x2"], gx2) - max(p["x1"], gx1)) * max(0, min(p["y2"], gy2) - max(p["y1"], gy1))
                if inter / min(w * h, (gx2 - gx1) * (gy2 - gy1)) >= 0.5:
                    ok += 1
            return {"verdict": "OK", "score": round(ok / len(gt["items"]) * 100, 2)}

        if fam == "hits_ndcg_10":
            arr = parse_json_or_jsonl(raw)
            pmap = {str(it["id"]): [str(g).lower().strip() for g in it["guesses"][:10]] for it in arr}
            s = 0.0
            for i, gold in gt["gold"].items():
                gl = pmap.get(i, [])
                if gold.lower() in gl:
                    r = gl.index(gold.lower())
                    s += 0.9 + 0.1 / math.log2(r + 2)
            return {"verdict": "OK", "score": round(s / len(gt["gold"]) * 100, 2)}

        if fam == "scifact_retrieval":
            arr = parse_json_or_jsonl(raw)
            pmap = {str(it["claim_id"]): it for it in arr}
            mrr = 0.0
            vt, vp = [], []
            for cid, g in gt["claims"].items():
                p = pmap.get(cid)
                vt.append(g["verdict"])
                vp.append(str(p["verdict"]).upper() if p else "__MISSING__")
                if p and g["gold_doc"] in p["doc_ids"][:5]:
                    mrr += 1.0 / (p["doc_ids"][:5].index(g["gold_doc"]) + 1)
            sc = (0.5 * mrr / len(gt["claims"]) + 0.5 * compute_macro_f1(vt, vp, gt["verdicts"])) * 100
            return {"verdict": "OK", "score": round(sc, 2)}

        if fam == "animal_deduction":
            arr = parse_json_or_jsonl(raw)
            pmap = {str(it["row_id"]): it for it in arr}
            s = 0.0
            for rid, ans in gt["answers"].items():
                p = pmap.get(rid)
                if p and p["queries_used"] <= gt["maxQueries"] and str(p["predicted_animal"]).lower() == ans.lower():
                    s += max(0.0, 1.0 - gt["penalty"] * float(p["queries_used"]))
            return {"verdict": "OK", "score": round(s / len(gt["answers"]) * 100, 2)}

        if fam == "robot_delivery_sim":
            arr = parse_json_or_jsonl(raw)
            pmap = {str(it["layout_id"]): it["actions"] for it in arr}
            ok = 0
            for lid, sc_obj in gt["scenarios"].items():
                acts = pmap.get(lid, [])
                walls = {(w[0], w[1]) for w in sc_obj["walls"]}
                r, c = sc_obj["start"]
                pr, pc = sc_obj["package"]
                dr, dc = sc_obj["destination"]
                carrying = False
                for a in acts[:sc_obj["step_limit"]]:
                    if a == 0 and r + 1 < 8 and (r + 1, c) not in walls: r += 1
                    elif a == 1 and r - 1 >= 0 and (r - 1, c) not in walls: r -= 1
                    elif a == 2 and c + 1 < 8 and (r, c + 1) not in walls: c += 1
                    elif a == 3 and c - 1 >= 0 and (r, c - 1) not in walls: c -= 1
                    elif a == 4 and not carrying and (r, c) == (pr, pc): carrying = True
                    elif a == 5 and carrying and (r, c) == (dr, dc):
                        ok += 1
                        break
            return {"verdict": "OK", "score": round(ok / len(gt["scenarios"]) * 100, 2)}

        if fam == "dqn_returns":
            _, rows = parse_csv(raw)
            vals = [float(r["return_score"]) for r in rows]
            return {"verdict": "OK", "score": round(clamp(sum(vals) / len(vals) / gt["targetReturn"] * 100, 0, 100), 2)}

        if fam == "concept_steering":
            arr = parse_json_or_jsonl(raw)
            pmap = {str(it["id"]): it for it in arr}
            ch = ct = oc = ot = pr = 0
            for pid, cls in gt["prompts"].items():
                p = pmap.get(pid)
                if cls == "cow":
                    ct += 1
                    if p and int(p["has_hydrant"]) == 1: ch += 1
                else:
                    ot += 1
                    if p and int(p["has_hydrant"]) == 0: oc += 1
                if p and int(p["class_preserved"]) == 1: pr += 1
            return {"verdict": "OK", "score": round((ch/ct + oc/ot + pr/len(gt["prompts"])) / 3 * 100, 2)}

        if fam == "multimedia_rubric":
            obj = json.loads(raw)
            segs = obj["segments"]
            sc = sum((min(1, s["clip_score"]/gt["clipTarget"]) + s["temporal_consistency"] + s["prompt_adherence"]) / 3 for s in segs) / len(segs) * 100
            return {"verdict": "OK", "score": round(sc, 2)}

        if fam == "counterfactual_credit":
            _, rows = parse_csv(raw)
            w1, w2, b = gt["weights"]
            mx, my = gt["posCenter"]
            pmap = {r["id"]: (float(r["x1"]), float(r["x2"])) for r in rows}
            v = pl = pr = 0.0
            for oid, (ox, oy) in gt["originals"].items():
                px, py = pmap[oid]
                if w1 * px + w2 * py + b > 0: v += 1
                pl += math.exp(-0.35 * ((px - mx)**2 + (py - my)**2))
                pr += math.exp(-0.5 * math.hypot(px - ox, py - oy))
            n = len(gt["originals"])
            return {"verdict": "OK", "score": round((v + pl + pr) / (3 * n) * 100, 2)}

        if fam == "denoise_multitask":
            arr = parse_json_or_jsonl(raw)
            pmap = {str(it["id"]): it for it in arr}
            ok = ms = pm = 0.0
            for nid, g in gt["items"].items():
                p = pmap[nid]
                if p["noise_type"] == g["noise_type"]: ok += 1
                pm += abs(float(p["param"]) - g["param"])
                ms += sum((a - b) ** 2 for a, b in zip(g["clean"], p["denoised"])) / len(g["clean"])
            n = len(gt["items"])
            sc = (clamp((ok/n - 0.5)/0.45, 0, 1) + clamp(1 - ms/n/0.05, 0, 1) + clamp(1 - pm/n/0.2, 0, 1)) / 3 * 100
            return {"verdict": "OK", "score": round(sc, 2)}

        if fam == "mla_verification":
            obj = json.loads(raw)
            W_DKV, W_UM, kv = obj["W_DKV_MLA"], obj["W_UM_MLA"], int(obj["mla_kv_cache_dim"])
            r, D, Wt = gt["r"], gt["D"], gt["W_tilde"]
            sq = sum((sum(W_UM[i][k]*W_DKV[k][j] for k in range(r)) - Wt[i][j])**2 for i in range(D) for j in range(D))
            mse = sq / (D * D)
            sc = 0.8 * clamp(100 * (1 - mse / 0.05), 0, 100) + (20 if kv == gt["expectedKvDim"] else 0)
            return {"verdict": "OK", "score": round(sc, 2)}

        if fam == "clip_retrieval":
            obj = json.loads(raw)
            I, T = obj["image_embeddings"], obj["text_embeddings"]
            N, D = gt["numSamples"], gt["dim"]
            def nrm(v): return math.sqrt(sum(x*x for x in v)) or 1e-12
            ok = 0
            for i in range(N):
                sims = [sum(I[i][m]*T[j][m] for m in range(D))/(nrm(I[i])*nrm(T[j])) for j in range(N)]
                if sims.index(max(sims)) == i: ok += 1
            return {"verdict": "OK", "score": round(ok / N * 100, 2)}

        return {"verdict": "FORMAT_ERROR", "score": 0.0, "msg": f"Unknown family {fam}"}
    except Exception as e:
        return {"verdict": "FORMAT_ERROR", "score": 0.0, "msg": str(e)}


def read_submission(path: Path) -> str:
    if path.suffix.lower() == ".zip":
        with zipfile.ZipFile(path) as zf:
            names = [n for n in zf.namelist() if not n.startswith("__MACOSX/") and n.lower().endswith((".jsonl", ".json", ".csv"))]
            return zf.read(names[0]).decode("utf-8")
    return path.read_text(encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--problem", type=str)
    parser.add_argument("--submission", type=str)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()

    specs = json.loads(SPECS_PATH.read_text(encoding="utf-8"))
    gts = json.loads(GT_PATH.read_text(encoding="utf-8"))

    if args.self_test:
        failures = []
        for slug, spec in sorted(specs.items()):
            sample_raw = (PUBLIC_BENCH / slug / spec["sampleFilename"]).read_text(encoding="utf-8")
            oracle_raw = (ORACLE_DIR / f"{slug}__{spec['sampleFilename']}").read_text(encoding="utf-8")
            rs = evaluate(slug, sample_raw, specs, gts)
            ro = evaluate(slug, oracle_raw, specs, gts)
            rb = evaluate(slug, "bad,invalid\n1,2\n", specs, gts)
            oracle_min = 70.0 if spec["family"] == "counterfactual_credit" else 80.0
            ok = (
                rs["verdict"] == "OK"
                and abs(rs["score"] - spec["baselineScore"]) <= 0.1
                and ro["verdict"] == "OK"
                and ro["score"] >= oracle_min
                and ro["score"] > rs["score"]
                and rb["verdict"] == "FORMAT_ERROR"
            )
            if not ok:
                failures.append((slug, rs, ro, rb))
        if failures:
            for f in failures:
                print("FAIL:", f)
            sys.exit(1)
        print(f"SELF-TEST PASSED: {len(specs)}/{len(specs)} practical problems verified (baseline match, oracle valid, malformed rejected)!")
        return

    if not args.problem or not args.submission:
        parser.error("Provide --problem and --submission, or --self-test")
    res = evaluate(args.problem, read_submission(Path(args.submission)), specs, gts)
    print(json.dumps(res, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
