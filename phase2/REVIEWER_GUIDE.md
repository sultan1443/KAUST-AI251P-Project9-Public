# Phase 2 reviewer quickstart

**Reviewer update (2 December 2026):** [Architecture](ARCHITECTURE.md) · [Reproduction boundaries](REPRODUCIBILITY.md) · [Measured feedback results](feedback_revision/RESULTS_2026-12-01.md) · [Public arithmetic CI](https://github.com/sultan1443/KAUST-AI251P-Project9-Public/actions/workflows/public-evidence-check.yml). Private weights/images are not hosted.

**Project 9 — Waste Recognition and Instance Segmentation on Conveyor Belts**  
**For instructor / teaching-assistant review** · Five-member team · M4 (12), M5 (12), M8 (11), extensions A/B (5+5): total 45 available points. This is **rubric information, not a self-assigned score**.

## Two-minute orientation

1. **Read [Phase 2 overview](README.md)** for the architecture and frozen Test metric table.
2. **M4/M5 source:** [sanitized notebook](m4_m5_source_review/Project9_Phase2_M4_M5_SAFE_SOURCE.ipynb), [preparation script](m4_m5_source_review/phase2_data_prep.py), [recorded configs](m4_m5_source_review/configs/), and [source-review validation notes](m4_m5_source_review/VALIDATION_NOTES.md).
3. **M8 service:** [manifest-driven service](m8_manifest_driven/service.py), [manifest validator](m8_manifest_driven/manifest_validation.py), [release manifest](m8_manifest_driven/release_manifest.json), and [environment](m8_manifest_driven/requirements.txt).
4. **Measured evidence:** [evidence map](PHASE2_EVIDENCE_STATUS.md) and [21 November HTTP/ONNX follow-up](M8_FOLLOWUP_2026-11-21.md).
5. **Report/figures/private raw evidence:** provided through the course's official private submission, **not** redistributed in this public repository.

## December feedback evidence (new)

The [December 1 follow-up](feedback_revision/RESULTS_2026-12-01.md) covers supplementary M4 Test operating-point/error analysis, M5 Validation confidence/NMS sweep and service-weight mask diagnostics, matching service-model PT/ONNX COCOeval, raw numerical parity and 200-distinct-Validation-image HTTP benchmarking.

- [Public numeric summary](feedback_revision/results_summary.json) and [arithmetic check script](feedback_revision/verify_public_aggregates.py): verify internal arithmetic only. **They do not rerun Test or recreate private measurements**.
- [Revision changelog](feedback_revision/CHANGELOG.md) identifies the December additions.
- The original frozen Test AP and original submitted report remain historically unchanged; M5 service/frozen-Test checkpoints are **not the same**.
- Final output differences remain after ONNX export, and ONNX was **not deployed in the original FastAPI service**.
- Only 9/20 targeted visual error frames received frame-level notes; no complete human adjudication or physical conveyor test is claimed.
- Detailed outputs, protected images, model binaries and the revised integrated academic PDF are distributed only via the approved **private** course channel.

## Direct W&B run navigation

- [M4 detection run — `epqdtowi`](https://forge.coreweave.com/wandb/sultan--almutairi/AI251P-Waste-Phase2/runs/epqdtowi?nw=nwusersultanalmutairi) — recorded detection run; completion state not independently established by this README.
- [M5 original run — `c6kv4slq`](https://forge.coreweave.com/wandb/sultan--almutairi/AI251P-Waste-Phase2/runs/c6kv4slq?nw=nwusersultanalmutairi) — shown as **Crashed**.
- [M5 resumed run — `pkty4rqs`](https://forge.coreweave.com/wandb/sultan--almutairi/AI251P-Waste-Phase2/runs/pkty4rqs?nw=nwusersultanalmutairi) — shown as **Finished**.

These are recorded training-run references; M5 initial **Crashed** and resumed **Finished**. They do not themselves verify Test metrics. The team also supplied a private evidence ZIP documenting validation and service checks; the protected dataset and checkpoints are not public.

## How to reproduce a bounded M8 demo

**Prerequisites:** Authorized access to exactly the detector `best_det.pt` and segmenter `best_seg.pt` from the team's *private* Drive/release, a compatible Python/PyTorch environment and an authorized non-Test demonstration image.

The server verifies both checkpoints against the fixed SHA256 digests in [release_manifest.json](m8_manifest_driven/release_manifest.json). Do **not** edit expected hashes to bypass a failure. Do not upload the checkpoints to public GitHub.

Suggested local sequence (from a clone's repository root):

```bash
cd phase2/m8_manifest_driven

# Set up an isolated compatible environment, then install requirements.
# The pinned torch/torchvision +cpu wheels may require the official CPU wheel index:
python -m pip install -r requirements.txt --extra-index-url https://download.pytorch.org/whl/cpu

# After placing the exact private weights next to service.py:
sha256sum best_det.pt best_seg.pt
python -m uvicorn service:app --host 127.0.0.1 --port 8000
```

From a second terminal:

```bash
curl http://127.0.0.1:8000/health
curl -F "file=@/absolute/path/to/authorized_validation_image.jpg" http://127.0.0.1:8000/predict
```

Expected behavior: `/health` returns `status=ok` and `model_verified=true`; `/predict` returns dimensions, detected material/score/box, optional associated polygon/centroid, a review flag and material counts. Outputs depend on the uploaded image; **no fixed count is guaranteed**. The service is **PyTorch CPU**, not ONNX.

**Recorded fresh-notebook smoke evidence (22 Nov):** One team member cloned GitHub at `08f4bc0107cf5f9122508c29e95e607f6a1156d1`, verified both original private weight hashes, and observed HTTP **200** `/health`, **200** `/predict` (3 detected objects, 2 masks) and **400** for invalid input on one saved Validation replay image. The private submission contains its JSON evidence. A dependency auto-update warning was observed; this was **not** a pinned clean-room rebuild, independent model training reproduction, or hosted deployment.

**Limitations:** This GitHub source alone lacks authorized image data and weights; a successful clean-room reinstall and full training reproduction are **not verified**. Hardware/package behavior may vary. The unauthenticated service is for localhost only.

## Results and scope: do not confuse these

| Evaluation | Partition / protocol | What the numbers mean |
| --- | --- | --- |
| M4/M5 frozen Test AP | 929 held-out ZeroWaste-f images, once-only evaluation | AP at confidence floor 0.001; **not** service-point P/R/F1 |
| M4 threshold, size recall, confusion | Validation, 451 images, varying recorded settings | Selection/diagnostic evidence, **not** Test performance |
| M5 mean IoU/Dice | 24 deliberately selected Validation images | 117 GT objects; **not** full-Test mask quality |
| M5 separate full-GT mask audit | 451 Validation images | Mean IoU **0.4078**, mean Dice **0.4398**, with separate class-aware 512×512 raster protocol; **not** Test IoU/Dice |
| M4 manual failure review | Four purposely chosen Validation frames | 5 TP / 9 FP / 13 FN for these four only; tentative visual factors, not population rates |
| M5 visual review | Three Validation batch montages | Qualitative GT-versus-prediction observations; **not** counted or corrected individual masks |
| Local API smoke | One Validation diagnostic image | Technical function only |
| 21 Nov HTTP benchmark | One repeated Validation image ×25 requests | Bounded latency and throughput, **not** all-input or line-rate proof |
| 21 Nov ONNX parity | One diagnostic image; matched boxes only | Cross-backend agreement, **not** ground-truth accuracy |
| Visual search + CLIP extensions | 200 known-class GT Test crops | Advisory cropped-object comparison; **not** unknown-class detection |

## Reviewer Q&A / limitations

- **Why are model weights and dataset images missing?** They remain private to follow dataset-license, security and course privacy requirements.
- **Why does the repository contain archival notebooks?** To show historical provenance without enabling automatic retraining or repeating the frozen Test. The public review notebook is *not* a complete end-to-end replay.
- **Does an ONNX export mean ONNX is deployed?** No. The HTTP endpoint currently runs PyTorch; ONNX is separately tested.
- **How were responsibilities divided?** All five members cooperated across the project, with a distinct primary coordination focus for each member. Names/IDs and their confirmed descriptions belong in the privately submitted report.
- **Is this industrial-ready?** No. Physical grasp reliability, sustained belt throughput, unknown materials and unattended sorting remain unvalidated.

## Safe review checklist

- [ ] Inspect the source and compare links against the **exact submitted Phase 2 commit**.
- [ ] Read the private PDF and supporting evidence ZIP.
- [ ] If authorized, restore the exact original weights and test `/health` and `/predict` on Validation images.
- [ ] Do not rerun the original frozen Test for additional tuning.
- [ ] Do not publish passwords, private dataset files, raw image crops or personal student IDs.
