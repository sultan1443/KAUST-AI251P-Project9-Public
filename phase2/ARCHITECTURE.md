# System architecture — Project 9 (Phase 2)

**Status:** supervised academic research prototype, not industrial-ready automation.

```mermaid
flowchart TB
  I["Authorized conveyor / image input"] --> D["M4 · YOLO11n detector"]
  I --> S["M5 · YOLO11n-seg instance masks"]
  D --> J["Same-class IoU association"]
  S --> J
  J --> O["Output: material, confidence, bbox, mask, candidate pixel point, review flag"]
  D --> C["Per-class detector counts"]
  O --> API["Local FastAPI: GET /health, POST /predict"]
  C --> API
  I -. "separate experiments" .-> A["ResNet18 retrieval and CLIP advisory"]
  D -. "offline export" .-> X["ONNX Runtime parity checks"]
  S -. "offline export" .-> X
```

## Components and responsibilities

| Layer | Implementation | Contract / caveat |
| --- | --- | --- |
| Data | ZeroWaste-f with sequence-grouped Train (1,851), Validation (451), frozen Test (929) | Source images and checkpoint weights are not public |
| M4 detection | YOLO11n, four waste classes | Box, class and detector confidence; counts derived from M4 |
| M5 segmentation | YOLO11n-seg | Class-associated polygons can be missing or imperfect |
| Association | Same-class box IoU matching | Returns a review flag when association is unavailable |
| Pixel-point estimate | Polygon centroid candidate | **Not** a validated robotic grasp point; one unsafe historical point was diagnosed |
| Serving | Local FastAPI, PyTorch CPU | `/health` and `/predict`, no hosted/authenticated deployment |
| ONNX | Separately exported M4/M5 artifacts | Tested by independent/instrumented evaluation; **not** the original deployed HTTP backend |
| Operator extensions | ResNet18 retrieval, CLIP label suggestion | Advisory only; no label override or proven open-set rejection |

**Materials:** `cardboard`, `metal`, `rigid_plastic`, `soft_plastic`.

## Example response fields

A successful `POST /predict` response has image dimensions, an `objects` array, `counts` keyed by material and `pick_point_units` (original-image pixels). Each object may carry `material`, `confidence`, `bbox_xyxy`, `mask_polygon_xy`, `pick_point_xy` and `requires_review`. The exact output depends on the image; masks and points may be null.

## Reliability and limits

- A local HTTP service can reject malformed inputs and oversized payloads but is not exposed as a public service.
- PyTorch and ONNX produced closely matching raw tensors in a small Validation audit; their final postprocessed objects can still differ.
- Independent CPU timing on 200 distinct Validation requests per backend measures local throughput, not real conveyor speed.
- No industrial belt-speed acceptance rule, physical actuator success, autonomous pick reliability or novel-class rejection has been validated.

**Explore:** [Phase 2 overview](README.md) · [Evidence map](PHASE2_EVIDENCE_STATUS.md) · [Reproducibility guide](REPRODUCIBILITY.md).
