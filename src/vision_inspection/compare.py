"""Reference-image comparison for an explainable inspection baseline."""
from __future__ import annotations
from dataclasses import dataclass
import cv2
import numpy as np

@dataclass
class InspectionResult:
    anomaly_score: float
    mask: np.ndarray
    boxes: list[tuple[int, int, int, int]]

def compare(reference: np.ndarray, candidate: np.ndarray, threshold: int = 35) -> InspectionResult:
    if reference is None or candidate is None:
        raise ValueError("Both images are required")
    candidate = cv2.resize(candidate, (reference.shape[1], reference.shape[0]))
    ref_gray = cv2.GaussianBlur(cv2.cvtColor(reference, cv2.COLOR_BGR2GRAY), (5, 5), 0)
    cand_gray = cv2.GaussianBlur(cv2.cvtColor(candidate, cv2.COLOR_BGR2GRAY), (5, 5), 0)
    delta = cv2.absdiff(ref_gray, cand_gray)
    _, mask = cv2.threshold(delta, threshold, 255, cv2.THRESH_BINARY)
    kernel = np.ones((5, 5), np.uint8)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
    mask = cv2.dilate(mask, kernel, iterations=1)
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    boxes = [cv2.boundingRect(c) for c in contours if cv2.contourArea(c) >= 20]
    score = float(np.count_nonzero(mask)) / float(mask.size)
    return InspectionResult(score, mask, sorted(boxes, key=lambda b: b[2] * b[3], reverse=True))

def annotate(image: np.ndarray, result: InspectionResult) -> np.ndarray:
    out = image.copy()
    for x, y, w, h in result.boxes:
        cv2.rectangle(out, (x, y), (x + w, y + h), (0, 0, 255), 2)
        cv2.putText(out, "anomaly", (x, max(15, y - 5)), cv2.FONT_HERSHEY_SIMPLEX, .55, (0, 0, 255), 2, cv2.LINE_AA)
    return out
