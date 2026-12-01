# Contributing and review policy

This repository documents a **five-member academic research project**. The current December feedback changes live on a **draft review branch**; do not merge them to the default branch without the team's review.

## Proposed change workflow

1. Open an issue or draft pull request describing the change and the evaluation partition it affects.
2. Keep measured results separate from proposals, illustrative examples and unverified claims.
3. Run the public arithmetic checker and tests locally:
   ```bash
   python phase2/feedback_revision/verify_public_aggregates.py
   python -m unittest discover -s phase2/feedback_revision -p 'test_*.py' -v
   ```
4. Review the diff for privacy and dataset licensing before requesting team approval.
5. Preserve the original frozen Test records. **Never use Test to tune model selection or hyperparameters.**

## Publication safeguards

**Do not commit** private model weights (`.pt`, `.onnx`), source ZeroWaste-f images, extracted crops, academic feedback or grading documents, access tokens, personal student identifiers, private Drive paths containing sensitive details, or raw experiment logs containing private information. Even if a file is not caught by `.gitignore`, review its content manually.

Use aggregate tables, sanitized scripts and source documentation when possible. Refer instructors and authorized collaborators to the **private course submission** for protected evidence. Do not publicize a deployable or industrial-safe robot controller: physical conveyor and grasp tests are missing.

## Quality standards

- Prefer small, reviewable commits and descriptive names.
- Include reproducibility steps, required versions and the exact Train/Validation/Test scope.
- Distinguish historical 22 November evidence from later 1 December follow-ups.
- Avoid overstating model accuracy, backend parity or novel-class detection.
- Keep original weights and frozen Test identities unchanged.

No open-source software license has been selected by the team in this repository; do **not** presume that dataset files or third-party content can be redistributed.
