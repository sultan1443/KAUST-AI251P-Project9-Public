# Reproducibility and evaluation boundaries

> This public branch is a **reviewable source and aggregate-evidence record**, not a ready-to-run ML benchmark. Data and exact model checkpoints are kept in the authorized private project archive.

## 1. Offline checks anyone can run

Requires **Python 3.11+ only**; no pip installation, image download, training or GPU:

```bash
git clone https://github.com/sultan1443/KAUST-AI251P-Project9-Public.git
cd KAUST-AI251P-Project9-Public
git checkout phase2-feedback-2026-12-01
python phase2/feedback_revision/verify_public_aggregates.py
python -m unittest discover -s phase2/feedback_revision -p 'test_*.py' -v
```

**Expected meaning of PASS:** The public numbers are arithmetically self-consistent; the test deliberately rejects corrupted sample records. It **does not** reproduce training, image inference, private evidence, or frozen Test accuracy.

The same offline checks are defined in [GitHub Actions](../.github/workflows/public-evidence-check.yml). No private data or credentials are needed.

## 2. Optional local M8 demonstration (authorized collaborators only)

Prerequisites: authorized Validation image, **exact private PyTorch weights**, a compatible environment, and the [manifest-driven M8 source](m8_manifest_driven/). Check recorded SHA-256 values against the manifest; do **not** change hashes to bypass verification.

```bash
cd phase2/m8_manifest_driven
# Create a compatible environment, then:
python -m pip install -r requirements.txt --extra-index-url https://download.pytorch.org/whl/cpu
# Restore authorized best_det.pt and best_seg.pt locally — never commit them.
python -m uvicorn service:app --host 127.0.0.1 --port 8000
```

From another terminal:

```bash
curl http://127.0.0.1:8000/health
curl -F "file=@/path/to/authorized_validation_image.jpg" http://127.0.0.1:8000/predict
```

**No public remote hosting:** The service lacks the authentication, hardware validation and field reliability testing required for unattended industrial use. Its original backend remains PyTorch; ONNX benchmarking was isolated.

## 3. Keep evaluation cohorts distinct

| Evidence source | Partition / cohort | What is supported |
| --- | --- | --- |
| Original frozen Test AP | 929 held-out ZeroWaste-f images | M4 box and original M5 mask Ultralytics AP only |
| M4 fixed-operating-point audit | Same 929 images, confidence 0.25 | Retrospective TP/FP/FN and geometry-based FP categories, no model tuning |
| M5 confidence/NMS sweep | 451 Validation images | Selection using the **original frozen-Test M5 checkpoint**, not the service weight |
| M5 service-mask error audit | 929 held-out images | Separate checkpoint, different mask protocol; not official frozen M5 AP |
| PT–ONNX matched COCOeval | 929 held-out images, same service-model pair | Relative backend AP under one supplemental evaluator; no original Test replacement |
| Raw/final parity | 20 and 451 Validation images | Numeric raw agreement; final objects not perfectly identical |
| HTTP benchmark | 200 distinct Validation requests **per** backend | Local CPU latency, throughput and process RSS; no physical belt-speed proof |
| Visual review | 20 selected examples, **9 inspected at frame level** | Qualitative examples, not population-wide object-level adjudication |

## 4. Reproduction checklist

- [ ] Confirm the frozen sequence-grouped split and authorized data source; avoid cross-split leakage.
- [ ] Confirm exact checkpoint identities. **The M5 service weight differs from the frozen-Test M5 weight.**
- [ ] Use the evaluation protocol specified for the requested claim (AP, box IoU, mask IoU, count MAE).
- [ ] Do not choose thresholds, models or prompts using held-out Test outcomes.
- [ ] Compare dates and environment records before comparing HTTP timing.
- [ ] Keep supplemental audits out of the original official Test artifacts.
- [ ] Do not publish raw images, crop panels, academic feedback, student identifiers, private logs, weights or credentials.

For measured aggregates and limitations see [December follow-up results](feedback_revision/RESULTS_2026-12-01.md) and [the evidence map](PHASE2_EVIDENCE_STATUS.md).
