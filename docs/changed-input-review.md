# Changed-input review after the original independent write-up

Assistance disclosure: Codex prepared this review only after the supplied comparison, explanation and actual decision effect had been saved in `docs/changed-input-results.md`. This review is AI-assisted verification, not the original independent reconciliation. Subsequently, the author requested and Codex applied the baseline typo correction from `$120.70` to `$120.79`, disclosed in the results file. The author then supplied a revised STOP explanation and decision effect and authorized the clarifications preserved in Section 4 of that file. The committed pre-run prediction remains unchanged. The review findings below are retained as the record of the post-run check.

## Evidence checked

- Locked prediction: commit `1e6567e286cd8778e6524bb5f981bb82cd98b579`.
- Follow-up numeric reproduction: `outputs/student-experiment/20261210T215841019815Z.json`, recorded at `2026-12-10T21:58:40.984155+00:00` after the manual app test.
- Decision logic: `capstone_engine.py`, especially the corporate-failure aggregation and STOP branch.
- Funding check: `reused/corporate/financial_engine.py`, the funding capacity and minimum cash check.

## Verified results

| Measure | Base | Changed | Restored |
|---|---:|---:|---:|
| Low value, USD/share | 86.04 | 60.34 | 86.04 |
| Base value, USD/share | 120.79 | 93.96 | 120.79 |
| High value, USD/share | 153.12 | 125.12 | 153.12 |
| Price screen, USD/share | 96.63 | 75.17 | 96.63 |
| Loss to low DCF case | 43.87% | 60.64% | 43.87% |
| TGT / SGOV / ACWI weights | 0% / 70% / 30% | 0% / 70% / 30% | 0% / 70% / 30% |
| ETF core estimated net annual return | 6.02% | 6.02% | 6.02% |
| Numerical finance screen | DEFER_TARGET | STOP | DEFER_TARGET |
| System recommendation | DEFER | DEFER | DEFER |

SCHR and USIG weights remain zero. The record reports exact restoration equality. Declines calculated from unrounded values are 29.8720% (low), 22.2114% (base), and 18.2860% (high), consistent with the supplied rounded percentages.

## Corrections and limits

1. **Actual STOP cause:** The changed record contains `low scenario feasibility` failure and a `FY2031 funding capacity and minimum cash` failure in the low scenario. Its cash-minus-minimum-cash difference is `-2505.2882993085345` USD millions. The code sets STOP when corporate failures exist. STOP was therefore triggered by the failed corporate funding/feasibility checks, not by the high-case value falling below the comparison price or by the scenario-loss fraction crossing a separate threshold. Those valuation and loss changes are observed deterioration, but they do not explain the STOP branch. The conditional low-case valuation remains displayed for diagnosis; it is not a financially feasible floor.

2. **Baseline typo:** The explanation says `$120.70 to $93.96`; the baseline is `$120.79` (unrounded `120.79298719273514`).

3. **Prediction miss:** The price screen of `$75.17050814677576` is slightly above the predicted `$66–$75` range. The numerical action also differed from the prediction. Preserve both misses rather than adjusting the locked prediction.

4. **Unpredicted measure:** The locked prediction anticipated a wider price-to-screen gap, but did not explicitly predict the loss-to-low-DCF percentage. Its increase from 43.87% to 60.64% is an additional observed result; do not label it an explicit pre-run prediction.

5. **Bridge wording:** Present the fixed equity bridge unambiguously as EV + excess cash − debt − other net claims, with the other adjustment equal to `−306` USD millions. Debt less excess cash is not the same as the full bridge including other claims.

6. **Scope of the takeaway:** Unchanged ETF weights were observed in this case, where TGT already had zero weight and ETF inputs were held fixed. The STOP gate also forces executable TGT weight to zero when corporate checks fail. One run does not prove that fundamental changes can never affect portfolio weights, or that a lower entry price alone authorizes investment. Funding checks, policy limits, evidence review and committee approval remain necessary.

## Next action

Review these findings and supply any adopted correction in the author's own words, with this post-run assistance disclosed. Preserve the original write-up and prediction as historical evidence. Capture the changed app's expanded failure-check section if a screenshot of the specific funding failure is desired; the numeric record already contains the failure.
