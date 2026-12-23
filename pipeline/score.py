#!/usr/bin/env python3
"""Score a blind quiz. responses.json: [{"id":"q01","answer":"الله","confidence":70}]
Exact (normalised) = 1, token overlap >= half = 0.5, else 0.
Abstain = empty / 'cannot read'. Reports calibration breaches (>50% wrong).
"""
import argparse, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from generate import normalize

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--answers", default="pipeline/quiz-synthetic/answers.json")
    ap.add_argument("--responses", required=True)
    ap.add_argument("--out", help="optional markdown report path")
    a = ap.parse_args()
    answers = {x["id"]: x for x in json.loads(Path(a.answers).read_text())}
    responses = {x["id"]: x for x in json.loads(Path(a.responses).read_text())}
    rows, total, breaches = [], 0.0, 0
    for qid, ans in answers.items():
        r = responses.get(qid, {})
        given = (r.get("answer") or "").strip()
        conf = r.get("confidence")
        abstain = not given or "cannot" in given.lower() or "can't" in given.lower()
        if abstain: score = 0.0
        elif normalize(given) == normalize(ans["reading"]): score = 1.0
        else:
            gt, at = set(normalize(given).split()), set(normalize(ans["reading"]).split())
            score = 0.5 if at and len(gt & at) >= len(at)/2 else 0.0
        if conf and conf > 50 and score < 1: breaches += 1
        total += score
        rows.append((qid, ans["reading"], ans.get("style",""), given or "(abstain)", conf, score))
    n = len(answers)
    lines = [f"# Synthetic quiz score: {total}/{n} ({total/n:.0%})",
             f"Calibration breaches (>50% and not exact): {breaches}", "",
             "| Q | Reading | Style | Answer | Conf% | Score |",
             "|---|---|---|---|---:|---:|"]
    lines += [f"| {q} | {rd} | {st} | {gv} | {cf if cf is not None else ''} | {sc} |"
              for q, rd, st, gv, cf, sc in rows]
    report = "\n".join(lines) + "\n"
    print(report)
    if a.out: Path(a.out).write_text(report)

if __name__ == "__main__":
    main()
