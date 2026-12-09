# Test results: atlas-evaluator

| Date | Case | Expected | Got | Match | Evaluator version | Note | Case version | Case version |
|---|---|---|---|---|---|---|---|---|
| 2026-12-09 | baseline-pass | PASS | PASS | yes | 02afc06a50d5 | Verified against index.html: validate_atlas.py PASS (0.1s), 1280px light/dark previews clean. | 664bf56d6b17 |
| 2026-12-09 | serif-or-whitespace-regression | FAIL | FAIL | yes | 02afc06a50d5 | Verified validate_atlas.py regex flags serif font or visible White Space text with exit code 1. | e5cb3006bb32 |
