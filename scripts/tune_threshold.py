import json
from pathlib import Path

import numpy as np

from app.search import FaqSearch

ROOT = Path(__file__).resolve().parent.parent

FAQ = json.loads(
    (ROOT / "data" / "faq.json").read_text(encoding="utf-8")
)

PROBES = json.loads(
    (ROOT / "data" / "probes.json").read_text(encoding="utf-8")
)


engine = FaqSearch(FAQ, threshold=-1.0)

predictions = []

for probe in PROBES:
    results = engine.search(probe["query"], top_k=1)

    top_id = results[0]["id"]
    top_score = results[0]["score"]

    predictions.append(
        {
            "query": probe["query"],
            "expected_ids": probe["expected_ids"],
            "top_id": top_id,
            "top_score": top_score,
        }
    )


best = None

for threshold in np.arange(0.0, 1.001, 0.01):
    correct = 0
    refusals_ok = 0
    positive_hits = 0

    for p in predictions:
        accepted = p["top_score"] >= threshold
        predicted_id = p["top_id"] if accepted else None

        if p["expected_ids"] is None:
            ok = predicted_id is None

            if ok:
                refusals_ok += 1

        else:
            ok = (
                predicted_id is not None
                and predicted_id in p["expected_ids"]
            )

            if ok:
                positive_hits += 1

        correct += int(ok)

    print(
        f"threshold={threshold:.2f} "
        f"correct={correct}/12 "
        f"positive={positive_hits}/8 "
        f"refusals={refusals_ok}/4"
    )

    if refusals_ok < 3:
        continue

    candidate = (
        correct,
        refusals_ok,
        threshold,
    )

    if best is None or candidate > best[0]:
        best = (
            candidate,
            threshold,
            correct,
            positive_hits,
            refusals_ok,
        )


print("\nBEST")
print(
    f"threshold={best[1]:.2f}, "
    f"correct={best[2]}/{len(PROBES)}, "
    f"positive={best[3]}/8, "
    f"refusals={best[4]}/4"
)

REPORTS_DIR = ROOT / "reports"
REPORTS_DIR.mkdir(exist_ok=True)

report = {
    "best_threshold": best[1],
    "correct": best[2],
    "total": len(PROBES),
    "positive_hits": best[3],
    "refusals_ok": best[4],
    "predictions": predictions,
}

output_path = REPORTS_DIR / "threshold_tuning.json"

output_path.write_text(
    json.dumps(report, ensure_ascii=False, indent=2),
    encoding="utf-8",
)

print(f"Saved report to: {output_path}")