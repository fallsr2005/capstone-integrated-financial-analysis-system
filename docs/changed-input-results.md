# Changed-Input Results — original independent write-up

Reading note: Sections 1–3 preserve the initial supplied analysis, including its original mistaken explanation of STOP. Section 4 contains the adopted post-run correction and supersedes those causal claims. The locked pre-run prediction is unchanged.

Authorship and assistance: The comparison below was supplied as an AI-off comparison. Codex initially saved the supplied comparison, explanation and actual decision effect wording and formatted it as bullets without evaluating or correcting it. After the separate post-run review, the author requested correction of the accidental baseline typo `$120.70` to `$120.79`; Codex made only that numerical typo correction below. The remaining supplied analysis is preserved for comparison with the separate review. The original committed prediction remains unchanged.

Evidence sequence: The manual app test and base, changed, and restored screenshots preceded the recorder run. The recorder was a follow-up reproduction, saved at `outputs/student-experiment/20261210T215841019815Z.json`, and reported `Restoration matches: True`.

### Preserved evidence

- [Base valuation and controls](../outputs/student-experiment/screenshots/01-base-valuation.png)
- [Base candidate and combined weights](../outputs/student-experiment/screenshots/02-base-weights.png)
- [Changed valuation and controls](../outputs/student-experiment/screenshots/03-changed-valuation.png)
- [Changed candidate and combined weights](../outputs/student-experiment/screenshots/04-changed-weights.png)
- [Restored valuation and controls](../outputs/student-experiment/screenshots/05-restored-valuation.png)
- [Restored candidate and combined weights](../outputs/student-experiment/screenshots/06-restored-weights.png)
- [Follow-up recorder output](../outputs/student-experiment/20261210T215841019815Z.json)

Screenshots were supplied by me and copied without editing; Codex verified that each copied image's SHA-256 matches its supplied source file. The screenshots support the displayed states but do not independently establish capture times or AI-off authorship.

## 1. Comparison of Predicted vs. Actual Results (Base, Changed, and Restored)

- Low case valuation: Started at $86.04 (base), was predicted to decrease to $50.00–$62.00, and actually fell 29.87% to $60.34 before restoring to $86.04.

- Base case valuation: Started at $120.79 (base), was predicted to fall 22%–32% to $82.00–$94.00, and actually dropped 22.21% to $93.96 before restoring to $120.79.

- High case valuation: Started at $153.12 (base), was predicted to decrease to $112.00–$126.00, and actually declined 18.29% to $125.12 before restoring to $153.12.

- Price screen (20% margin of safety): Started at $96.63 (base), was predicted to decrease to $66.00–$75.00, and actually fell 22.21% to $75.17 before restoring to $96.63.

- Loss to low DCF case: Started at 43.87% (base), was predicted to widen, and actually increased by 16.77 percentage points to 60.64% before restoring to 43.87%.

- Candidate TGT weight & combined portfolio weights: Started at 0.0% TGT (0.00% TGT / 70.00% SGOV / 0.00% SCHR / 0.00% USIG / 30.00% ACWI), was predicted to remain unchanged, and actually stayed locked at 0.0% TGT (0.00% TGT / 70.00% SGOV / 0.00% SCHR / 0.00% USIG / 30.00% ACWI) across base, changed, and restored runs.

- Numerical finance screen & system investment decision: The system investment decision stayed DEFER across all three runs as predicted, while the numerical finance screen escalated from DEFER_TARGET at base to STOP under the -1.00 percentage point shift (rather than remaining DEFER_TARGET) before restoring to DEFER_TARGET.

## 2. Explanation of Differences (Predicted vs. Actual & Baseline vs. Changed)

- Why Valuation Fell by ~22% on a 1.00 pp Margin Shift: Reducing the future operating-margin shift from 0.00 to -1.00 percentage points increases Target's merchandise cost share across FY2027–FY2031 while holding WACC (8.09%), terminal growth (2.0%), cutoff net debt ($15,327.56M debt less $4,421.21M excess cash and -$306M other claims), and the FY2026 stub constant. Because Target operates on a mid-single digit operating margin and carries fixed debt claims between enterprise value and equity value, a 100 bps operating-margin compression creates operating and financial leverage cutting base case equity value per share by 22.21% ($120.79 to $93.96) and low case equity value per share by 29.87% ($86.04 to $60.34).

- Why DEFER_TARGET Escalated to STOP (Key Nuance vs. Prediction): The prediction anticipated that the numerical finance screen would remain failed (DEFER_TARGET), whereas the app escalated the label from DEFER_TARGET to STOP. At baseline (0.00 pp), the $153.29 comparison price was above the $120.79 base valuation ($96.63 price screen) but still essentially equal to the $153.12 high case, leaving Target as a conditional DEFER_TARGET candidate. Under the -1.00 percentage point margin shift, even the high case ($125.12) drops $28.17 below the $153.29 comparison price and the low-case scenario loss jumps from 43.87% to 60.64%, crossing the model's threshold from a conditional deferral into an outright STOP.

- Why Portfolio Weights Stayed Identical: Because TGT already failed the margin of safety price screen at baseline ($153.29 > $96.63) and had a 0.0% candidate weight, worsening operating margins further ($153.29 > $75.17) kept the TGT weight floored at 0.0% and left the 70.00% SGOV / 30.00% ACWI reference core completely untouched.

## 3. Actual Decision Effect

- Portfolio Allocation & System Recommendation (No Change): The actual portfolio allocation remained 0.00% TGT / 70.00% SGOV / 0.00% SCHR / 0.00% USIG / 30.00% ACWI, and the top-level system recommendation remained DEFER (defer actual investment use and keep the model in classroom testing).

- Numerical Screen Severity (DEFER_TARGET to STOP): For Target specifically, the numerical finance screen hardened from DEFER_TARGET (wait for a lower entry price below $96.63) to STOP (do not consider Target at $153.29 under compressed merchandise margins, as even the optimistic $125.12 scenario sits well below market price and the entry hurdle drops to $75.17).

- Takeaway for Model: The test confirms two design properties: (1) retail equity valuation in the model is highly sensitive to modest (100 bps) merchandise-margin assumptions, and (2) the 20% margin of safety price screen and 0.0% floor prevent fundamental deterioration in an overvalued single stock candidate from leaking into the core ETF portfolio weights.

## 4. Adopted post-run correction following AI-assisted review

Assistance disclosure: After preserving my initial analysis, Codex checked the saved output and decision code and identified the actual STOP trigger. I supplied the revised explanation and decision effect, then authorized Codex to clarify that STOP blocks a Target allocation while diagnostic calculations remain visible, and to distinguish the causes of unchanged weights from the separate system recommendation. These are post-run corrections, not my original AI-off diagnosis.

- Explanation: My original analysis attributed the shift from DEFER_TARGET to STOP to lower DCF valuations and wider scenario losses ($125.12 high case falling below the $153.29 comparison price and low-case scenario loss increasing from 43.87% to 60.64%). However, the recorded output shows that STOP was actually triggered by a low-scenario funding/minimum-cash check failure caused by the -1.00 percentage point operating-margin compression. The model operated as designed by blocking a Target allocation once compressed cash flows breached the downside minimum-cash/funding constraint. It continued to display diagnostic calculations; those displayed valuations do not establish funding feasibility.

- Actual Decision Effect: Because of the low-scenario funding failure, Target moves from a price-dependent deferral (DEFER_TARGET) to STOP. Within this model, Target cannot proceed as an investment candidate while that funding failure persists, regardless of the comparison share price. A lower entry price alone would not resolve the failure or authorize an investment. The combined weights remained 0.00% TGT / 70.00% SGOV / 0.00% SCHR / 0.00% USIG / 30.00% ACWI: TGT already had zero weight, the STOP gate also forces executable TGT weight to zero, and the ETF inputs were unchanged. The separate system recommendation remained DEFER for actual investment use because its evidence and validation limitations remained; classroom testing could continue.

- Prediction boundary: The changed price screen of $75.17 was $0.17 above my predicted $66–$75 range. The loss-to-low-DCF percentage increase is an additional observed result, not an explicit prediction in my locked record. The original prediction has not been adjusted to match the outcome.
