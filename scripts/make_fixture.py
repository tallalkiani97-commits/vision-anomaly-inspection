from pathlib import Path
import cv2
import numpy as np
out = Path("outputs"); out.mkdir(exist_ok=True)
data = Path("data"); data.mkdir(exist_ok=True)
base = np.full((500, 800, 3), 220, np.uint8)
cv2.rectangle(base, (120, 100), (680, 400), (80, 140, 190), -1)
cv2.circle(base, (280, 230), 70, (40, 80, 130), -1)
cv2.imwrite(str(data / "reference.png"), base)
defect = base.copy()
cv2.line(defect, (430, 170), (590, 330), (10, 10, 10), 12)
cv2.imwrite(str(data / "candidate_with_defect.png"), defect)
print("generated", data)
