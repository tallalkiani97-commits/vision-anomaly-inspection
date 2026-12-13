# Vision Anomaly Inspection

An explainable visual-inspection baseline that compares a reference product image with a candidate image, creates an anomaly mask, and returns reviewable defect regions.

## Why this project

Manufacturing and quality teams need more than a binary prediction. They need to know where a possible defect is and to inspect the evidence. This project focuses on that evidence path before adding a learned detector.

## Case study

**Problem:** Small scratches, cracks, or placement changes can be missed when inspection is performed only by manual visual comparison.

**Approach:** The pipeline aligns image dimensions, converts both images to blurred grayscale, computes an absolute difference, thresholds the change, removes small noise, and extracts connected regions as bounding boxes.

**Result:** The CLI outputs an anomaly ratio, region count, and annotated image. The synthetic fixture makes the pipeline runnable without a private manufacturing dataset.

## Run it locally

Run these commands in a terminal after cloning the repository. You need Python 3.10+, Git, and `pip`.

```bash
git clone https://github.com/tallalkiani97-commits/vision-anomaly-inspection.git
cd vision-anomaly-inspection
```

### Windows PowerShell

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -e ".[dev]"
python scripts/make_fixture.py
python scripts/inspect_pair.py data/reference.png data/candidate_with_defect.png
pytest -q
```

### macOS/Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
python scripts/make_fixture.py
python scripts/inspect_pair.py data/reference.png data/candidate_with_defect.png
pytest -q
```

## Included dataset

A small synthetic fixture is committed under [`data/`](data/). See [`data/README.md`](data/README.md) and [`data/manifest.json`](data/manifest.json) for provenance and reproduction instructions. It is included for reproducible smoke tests, not for accuracy claims.

## Architecture

```text
reference + candidate → alignment → blur/grayscale → absolute diff → mask cleanup → regions → review overlay
```

## Engineering decisions

- **Explainable baseline:** every region comes from an image difference that can be visualized.
- **Noise control:** blur, morphology, and minimum contour area reduce isolated pixel noise.
- **Synthetic fixture:** the project can be tested without exposing sensitive factory data.

## Evaluation plan

A real deployment should use labelled good/defect images split by product batch. Report image-level precision/recall, region-level IoU, false rejects, missed defects, and performance under lighting and camera changes.

## Limitations

The reference method is sensitive to camera alignment, lighting, and product variation. It is not a production safety or quality-control system. A learned detector or segmentation model would need domain data, annotation, calibration, monitoring, and human review.

## Sources

See [RESEARCH.md](RESEARCH.md) for the research record and links.

## Stack

Python · OpenCV · NumPy · pytest
