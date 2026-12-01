#!/usr/bin/env python3
"""Offline regression checks for the public aggregate summary only.

These tests do not load images, checkpoints, or inference libraries.
"""
import copy
import json
import sys
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from verify_public_aggregates import check  # noqa: E402


class PublicAggregateTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.record = json.loads((HERE / "results_summary.json").read_text(encoding="utf-8"))

    def test_recorded_summary_passes_arithmetic(self):
        self.assertIsNone(check(copy.deepcopy(self.record)))

    def test_incorrect_gt_total_is_rejected(self):
        broken = copy.deepcopy(self.record)
        broken["m4_test_conf025"]["gt"] += 1
        with self.assertRaises(AssertionError):
            check(broken)

    def test_incorrect_false_positive_sum_is_rejected(self):
        broken = copy.deepcopy(self.record)
        broken["m5_service_test_conf025"]["false_positive_heuristics"]["class_confusion"] += 1
        with self.assertRaises(AssertionError):
            check(broken)

    def test_invalid_coco_max_dets_is_rejected(self):
        broken = copy.deepcopy(self.record)
        broken["matched_pt_onnx_cocoeval_test"]["max_dets"] = [1, 10, 300]
        with self.assertRaises(AssertionError):
            check(broken)

    def test_invalid_http_tail_latency_is_rejected(self):
        broken = copy.deepcopy(self.record)
        broken["http_benchmark_validation"]["onnx"]["p99_ms"] = 1.0
        with self.assertRaises(AssertionError):
            check(broken)

    def test_incomplete_review_remains_explicit(self):
        review = self.record["visual_review"]
        self.assertEqual(review["selected"], 20)
        self.assertEqual(review["inspected_at_frame_level"], 9)
        self.assertEqual(review["not_inspected"], 11)
        self.assertFalse(review["per_object_confirmed"])

    def test_frozen_test_metrics_are_separate(self):
        frozen = self.record["official_frozen_test"]
        paired = self.record["matched_pt_onnx_cocoeval_test"]
        self.assertEqual(frozen["images"], 929)
        self.assertEqual(paired["images"], 929)
        self.assertNotEqual(frozen["M5_mask_map50"], paired["M5_service_mask"]["pt_ap50"])


if __name__ == "__main__":
    unittest.main()
