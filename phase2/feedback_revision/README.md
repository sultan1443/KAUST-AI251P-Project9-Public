# 1 December 2026 feedback revision — public review index

This folder contains **only sanitized, aggregate evidence and tools**. The source images, model weights, detailed test artifacts, visual panels and revised course PDF remain private.

| File | Purpose |
| --- | --- |
| [RESULTS_2026-12-01.md](RESULTS_2026-12-01.md) | Human-readable M4, M5 and M8 measured results and limits |
| [results_summary.json](results_summary.json) | Machine-readable *public aggregate* results |
| [verify_public_aggregates.py](verify_public_aggregates.py) | Validate consistency of published numbers (no inference) |
| [test_public_aggregates.py](test_public_aggregates.py) | Regression tests: ensure inconsistent records are rejected |
| [annotation_audit.py](annotation_audit.py) | Source-only converted-label review utility (requires authorized data) |
| [CHANGELOG.md](CHANGELOG.md) | Dated update history |

## Run the safe offline verification

```bash
python phase2/feedback_revision/verify_public_aggregates.py
python -m unittest discover -s phase2/feedback_revision -p 'test_*.py' -v
```

Passing these commands **does not** show that a model was retrained, that new private experiments were independently recreated, or that the instructor grade changed. The original frozen Test metrics remain unchanged.

See [Phase 2](../README.md), [system architecture](../ARCHITECTURE.md), [reproducibility protocol](../REPRODUCIBILITY.md) and [reviewer guide](../REVIEWER_GUIDE.md).
