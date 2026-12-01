# Phase 2 — evidence-to-claim map (review branch)

**Historical baseline: 22 November 2026** from the team's 21-page course report and saved Colab records. These are **reported measurements with private supporting artifacts**, **not** experiments rerun by GitHub. See [reviewer guide](REVIEWER_GUIDE.md) and [M8 follow-up](M8_FOLLOWUP_2026-11-21.md).

## Current supplementary evidence (1 December 2026)

The following privately executed studies were added after the original 21-page course submission. See the [full public aggregate summary](feedback_revision/RESULTS_2026-12-01.md), [structured metrics](feedback_revision/results_summary.json) and [arithmetic-only checker](feedback_revision/verify_public_aggregates.py).

| Area | New measured record | Caveat |
| --- | --- | --- |
| M4 annotation audit | 20 random images, 114 boxes | Some semantic labels ambiguous; visual inspection is not full annotation correctness |
| M4 Test point/errors | 929 images; TP 2799, FP 3102, FN 2256; size and geometric overlap/irregularity breakdowns | FP causes are heuristic; no Test tuning |
| M5 masks and thresholds | 95 source masks assessed; 9-setting confidence/NMS sweep over 451 Val images | Best validation macro F1 0.47354; different M5 service and frozen-Test checkpoints |
| M5 service Test masks | TP 2781, FP 3081, FN 2274 on 929 Test images | Separate **service** checkpoint and polygon-derived mask protocol, not official frozen M5 result |
| PT/ONNX Test accuracy | Same 929 Test frames, paired retrospective COCOeval at maxDets 1/10/100 | Different evaluator and annotation policy from frozen Ultralytics results |
| M8 latency/memory | 10 warmups + 200 different Val images per backend, 200/200 success each, P99 and peak process RSS | Sequential CPU tests; no real conveyor-speed validation |
| Raw/final parity | 20 raw-tensor Validation images and 451 postprocessed Validation images | Numeric raw agreement does **not** mean identical final predictions |
| Visual / extensions | 20 targeted review frames prepared; 9 frame-level notes; 5 detector-crop requests; 60 external CLIP samples | 11 images remain unreviewed individually; no robust open-set or physical-grasp proof |

**Original frozen Test AP was not changed.** Follow-up Test diagnostics were not used to choose models or thresholds.

## Historical evidence table (through 22 November 2026)

| Area | Recorded evidence | Evaluation scope / caveat | Public source |
| --- | --- | --- | --- |
| Grouped ZeroWaste-f split | Train 1,851; Val 451; frozen Test 929; 1,272 excluded | Source-sequence groups separated; near-duplicate freedom not fully proved | [public split manifest](m4_m5_source_review/split_manifest_public.csv), [preparation script](m4_m5_source_review/phase2_data_prep.py) |
| M4 fine-tuning | YOLO11n, selected epoch 19; frozen Test box mAP50 **0.348695**, mAP50–95 **0.228974** | Test AP floor conf 0.001 and NMS 0.50; not service-threshold P/R/F1 | [configs, CSV](m4_m5_source_review/) |
| M4 confidence and NMS | Val macro P/R/F1 for conf 0.25 **0.4988 / 0.5262 / 0.5074**; NMS sweep | Interpolated class curves at IoU 0.50; not pooled Test or direct TP/FP/FN | Private PDF/evidence ZIP |
| M4 errors | Four selected Val frames: 5 TP / 9 FP / 13 FN; full-Val confusion plot also reported | The team inspected all four failure-gallery figures and recorded visual hypotheses; purposive sample, no causal proof or global error rates | Private PDF/evidence ZIP |
| M4 external TACO | 227 selected images; box mAP50 **6.99%**, mAP50–95 **3.96%** | Strict target mapping, incomplete source retrieval; separate external audit | Private PDF/evidence ZIP |
| M5 training and comparison | YOLO11n-seg, selected epoch 21; Val paired baseline mask AP50–95 **0.007526** vs **0.296548** | Baseline was reconstructed zero-step four-class head, not original epoch-zero checkpoint | [training CSV/configs](m4_m5_source_review/) |
| M5 original frozen Test | Mask mAP50 **0.340408**, mAP50–95 **0.210736** | 929 images; not a full-Test mask IoU/Dice | [recorded evidence status](README.md) |
| M5 mask and counting audits | 24 Val images, 117 GT, mean IoU **0.4011**, Dice **0.4357**; separately, 451-image full-GT mask audit IoU **0.4078**, Dice **0.4398**, and 451-image count MAE | Different Validation protocols; three batch montages received qualitative human review, not per-object manual verification; no physical pick-point success | Private PDF/evidence ZIP |
| M8 HTTP | Local checksum-checked FastAPI on PyTorch CPU | `/health` and `/predict`, not a permanently hosted service | [service](m8_manifest_driven/service.py), [manifest](m8_manifest_driven/release_manifest.json) |
| M8 original and stage benchmark | Original 25-request HTTP p95 **1284.87 ms**; separate stage profiling | Different Colab runtimes; cannot combine as controlled speed gain | Private PDF/evidence ZIP |
| M8 follow-up (21 Nov) | 25/25 HTTP; p50/p95/p99 **405.09/643.95/653.87 ms**, **2.09 images/s**, RSS snapshot **864.90 MiB** | One image repeated, CPU PyTorch, no sustained workload | [complete limitations](M8_FOLLOWUP_2026-11-21.md) |
| M8 ONNX | Exported M4/M5 ONNX files ran; one-image matched M4 boxes **2/3**, M5 **6/7 PT vs 8 ONNX**, mean mask IoU **0.991393** on 6 matched | ONNX not served by HTTP; unmatched predictions remain; conditional agreement, not GT accuracy | [M8 parity report](M8_FOLLOWUP_2026-11-21.md) |
| M8 team-member fresh-notebook smoke (22 Nov) | Verified GitHub code commit `08f4bc01`, two private weight hashes; `/health` 200, `/predict` 200, invalid upload 400, 3 detections, 2 masks | One Validation replay image; fresh Colab notebook, not independent training or a locked environment; evidence kept private | Private evidence ZIP |
| Ordered Validation replay | 30 sampled frames replayed through local HTTP; recorded loop about **1.82 images/s** | 3-fps MP4 was display rate, not actual capture/inference speed | Private video/evidence |
| Extension A: ResNet18 visual search | 200 balanced Test GT crops: top-1 **46.5%**, RGB histogram **37.5%** | Known-class crop retrieval, not end-to-end sorting | Private report and extension evidence |
| Extension B: CLIP suggestions | Same 200 Test GT crops: accuracy **38.0%**, histogram **37.5%**, macro F1 **0.3585** vs baseline **0.3714** | No overall superiority or unknown-class rejection proved | Private report and extension evidence |
| Team and course submission | Five members jointly contributed, with primary focus areas; report/source ZIP via Blackboard | Names and university IDs retained in private course documents | [reviewer guide](REVIEWER_GUIDE.md) |

## Remaining limitations after 1 December 2026

1. **M4:** New 929-image Test metrics and geometric FP categories exist, but individual root causes, deformation and missing labels were not independently established for each error. The historical served threshold choice cannot be reconstructed after the fact.
2. **M5:** A counted source-mask audit and Validation confidence/NMS sweep exist. Distinguish the original frozen-Test checkpoint from the service checkpoint and the respective mask-evaluation protocols. Error categories are algorithmic, not a fully verified human taxonomy.
3. **M8:** PT/ONNX raw tensor closeness is supported on 20 Validation images, but final predictions differ on the full 451-image Validation audit. The original HTTP service remains PyTorch; a safe-pick candidate was tested only in isolation. No physical belt speed, line-rate acceptance or robotic grasp success was measured.
4. **Extensions:** Detector-crop and external-material samples are small. No generalized open-world sorter, unknown-class rejection guarantee or operator productivity benefit is established.
5. **Human review and release:** Nine of 20 targeted Test frame visualizations have frame-level observations; not all boxes and masks received per-instance adjudication. The public GitHub branch/PR still requires privacy/source review and team approval. No private course PDF, images, weights or detailed evidence JSON were published.

The original frozen Test remains the official historical evaluation. All December Test work is retrospective and is not used to select a different checkpoint or threshold.

## Primary evidence not redistributed publicly

- M4: `evaluation/M4/confidence_sweep_corrected.csv`, `evaluation/M4/val_map/`, failure-gallery artifacts.
- M5: `evaluation/M5/mask_iou_dice_VAL_SUBSET24.csv`, `evaluation/M5/M5_count_MAE_VAL.csv`, masks/failure galleries.
- M8: `evaluation/M8/benchmark_requests.csv`, stage-timing and manifest evidence, plus `evaluation/M8_DEMO_EVIDENCE/` (seven JSON records, 21 November).
- Extensions: `evidence/Extensions_FINAL_TEST_ONCE/`, operator-replay evidence and external TACO audit.
- Full 21-page PDF and supporting bundle: official private course submission, not this public repository.
