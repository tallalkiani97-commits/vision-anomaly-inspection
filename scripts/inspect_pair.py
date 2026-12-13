import argparse
from pathlib import Path
import cv2
from vision_inspection.compare import compare, annotate
p = argparse.ArgumentParser()
p.add_argument("reference"); p.add_argument("candidate"); p.add_argument("--out", default="outputs/inspection_overlay.png"); p.add_argument("--threshold", type=int, default=35)
a = p.parse_args()
ref = cv2.imread(a.reference); cand = cv2.imread(a.candidate)
result = compare(ref, cand, a.threshold)
Path(a.out).parent.mkdir(parents=True, exist_ok=True)
cv2.imwrite(a.out, annotate(cand, result))
print(f"anomaly_score={result.anomaly_score:.4f}")
print(f"regions={len(result.boxes)}")
print(f"overlay={a.out}")
