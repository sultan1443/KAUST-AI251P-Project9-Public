#!/usr/bin/env python3
"""Check arithmetic of PUBLIC aggregate results; does not reproduce ML inference.

Run from repository root:
    python phase2/feedback_revision/verify_public_aggregates.py
Only Python standard library and the adjacent JSON file are needed.
"""
import json
import math
from pathlib import Path


def close(a, b, tolerance=0.0001):
    return math.isclose(float(a), float(b), abs_tol=tolerance, rel_tol=0)


def check(data):
    for section in ("m4_test_conf025", "m5_service_test_conf025"):
        record = data[section]
        tp, fp, fn = (record[key] for key in ("tp", "fp", "fn"))
        assert tp + fn == record["gt"], section + ": incorrect ground-truth total"
        assert sum(record["false_positive_heuristics"].values()) == fp, section + ": incorrect FP total"
        assert close(record["precision"], tp / (tp + fp)), section + ": incorrect precision"
        assert close(record["recall"], tp / (tp + fn)), section + ": incorrect recall"
        assert close(record["f1"], 2 * tp / (2 * tp + fp + fn)), section + ": incorrect F1"
        assert record["images"] == 929

    assert data["official_frozen_test"]["images"] == 929
    assert data["m5_validation_sweep"]["images"] == 451
    assert data["m5_validation_sweep"]["configurations"] == 9
    assert data["m5_validation_sweep"]["best"]["macro_f1"] >= data["m5_validation_sweep"]["historic_setting"]["macro_f1"]

    paired = data["matched_pt_onnx_cocoeval_test"]
    assert paired["images"] == 929 and paired["max_dets"] == [1, 10, 100]
    for model in ("M4_bbox", "M5_service_mask"):
        assert all(0 <= value <= 1 for value in paired[model].values())

    benchmark = data["http_benchmark_validation"]
    assert benchmark["images_per_backend"] == 200
    assert benchmark["warmups_per_backend"] == 10
    for backend in ("pytorch", "onnx"):
        assert benchmark[backend]["success"] == 200
        assert 0 < benchmark[backend]["p95_ms"] <= benchmark[backend]["p99_ms"]
        assert benchmark[backend]["peak_rss_mib"] > 0

    review = data["visual_review"]
    assert review["selected"] == review["inspected_at_frame_level"] + review["not_inspected"]
    assert review["per_object_confirmed"] is False


if __name__ == "__main__":
    path = Path(__file__).with_name("results_summary.json")
    check(json.loads(path.read_text(encoding="utf-8")))
    print("PASS: public aggregate arithmetic checks only (not an ML rerun)")
