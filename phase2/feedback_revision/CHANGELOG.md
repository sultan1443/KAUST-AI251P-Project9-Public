# Phase 2 feedback revision changelog

## 2 December 2026 — repository presentation and public checks

- Added [architecture](../ARCHITECTURE.md) and [reproducibility boundaries](../REPRODUCIBILITY.md) for reviewers.
- Added standard-library regression tests for public aggregate arithmetic and a minimal [GitHub Actions workflow](../../.github/workflows/public-evidence-check.yml). CI only checks recorded public data; it does **not** rerun private model evaluations.
- Improved repository landing-page navigation and added [contribution/privacy policy](../../CONTRIBUTING.md).
- Kept the review pull request in draft; no merge to the repository default branch.

## 1 December 2026

The team recorded additional private evaluations after receiving detailed course feedback. The following **public-source documentation** was added without distributing private checkpoints, images, grades or raw evaluation files:

- [Measured feedback results](RESULTS_2026-12-01.md): M4 Test operating-point analysis and heuristic error categories; M5 mask review and Validation confidence/NMS sweep; M8 raw and postprocessed backend comparison, retrospective paired Test COCOeval and CPU HTTP benchmark; limited visual-error and extension follow-up.
- [Machine-readable public aggregates](results_summary.json).
- [Offline aggregate checker](verify_public_aggregates.py): checks arithmetic and declared record consistency. **It does not re-run the models or validate private evidence**.
- Phase 2 overview and evidence map updated to distinguish **November baseline** from **December follow-up**.

## Explicit exclusions

The service remains PyTorch CPU. ONNX is not deployed into the original service; the isolated safe-pick-point candidate is not deployed either. The M5 service checkpoint differs from the original frozen-Test M5 model. No Test data were used to tune models. No conveyor-speed or physical-grasp requirement was validated.

**GitHub branch is still a review candidate.** The existing pull request should remain draft until the course team performs manual privacy/source review. The original frozen metrics and academic score are unchanged.
