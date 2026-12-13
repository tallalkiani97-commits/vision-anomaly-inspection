import cv2
import numpy as np
from vision_inspection.compare import compare

def image(with_defect=False):
    x = np.full((120, 160, 3), 220, np.uint8)
    cv2.rectangle(x, (20, 20), (140, 100), (80, 140, 190), -1)
    if with_defect: cv2.line(x, (70, 35), (120, 85), (0, 0, 0), 5)
    return x

def test_identical_pair_is_low_anomaly():
    result = compare(image(), image())
    assert result.anomaly_score == 0
    assert result.boxes == []

def test_defect_creates_region():
    result = compare(image(), image(True))
    assert result.anomaly_score > 0
    assert result.boxes
