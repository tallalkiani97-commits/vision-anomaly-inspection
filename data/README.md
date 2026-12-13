# Dataset

This repository includes a tiny synthetic inspection pair: `data/reference.png` and `data/candidate_with_defect.png`. The candidate contains a deliberately drawn dark line so the expected anomaly region is known.

The pair is designed for smoke tests and demonstrations. It is not a manufacturing benchmark and must not be used to claim defect-detection accuracy. A real evaluation needs licensed images grouped by product batch and defect label.

## Files

- `reference.png`: synthetic good product image.
- `candidate_with_defect.png`: same fixture with one synthetic defect.
- `manifest.json`: provenance and expected region description.

## Recreate the sample

```bash
python scripts/make_fixture.py
python scripts/inspect_pair.py data/reference.png data/candidate_with_defect.png
```
