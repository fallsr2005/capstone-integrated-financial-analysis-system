# Capstone recording preparation — not actual transcripts

Do not record final videos until the actual AI evidence, student experiment and final judgment are complete. Rehearse once with a timer; count silent navigation and pauses. Maximums are 6:00 / 10:00 / 8:00. These short drafts aim well below the caps, but the exported runtime must be checked. Speak only wording you understand and agree with. Replace bracketed evidence references with actual completed evidence, never invented results. Do not read a PENDING claim as completed.

All videos: clear microphone, legible screen and small face-on-camera view unless accommodated. Open with the two required statements. Separate descriptive YouTube links, Unlisted or Public, never Private. Correct captions against the final edited audio; scripts are not transcripts. Save the actual transcripts and use timestamps from the final cuts. Cuts must preserve faithful evidence.

## Before recording

Launch from the capstone folder:

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py
```

Type the printed Local URL directly into Chrome. Keep its terminal open. Use **Restore all base controls** before each relevant segment. A second terminal is needed only for Video 2's test demonstration. Never show environment secrets, key settings or private account details.

## Video 1 — How I built the integrated system with AI

Use the [detailed Video 1 recording guide](video-1-recording-guide.md) for the prepared tab links, exact clicks and short narration based on completed evidence. It supersedes the abbreviated cues below where more specific.

Target 3–4 minutes, maximum 6. Show the app, reuse provenance, one actual AI receipt and your own frozen experiment record. Do not repeat the detailed code tour.

1. **Opening, app visible:** “I used ChatGPT and Codex to help with code, tests, evidence review and presentation drafts. I also used GPT-OSS and Gemma through Purdue GenAI Studio to challenge the financial reasoning. The analysis and the decision are mine. This is education only, not investment advice.”
2. **Show provenance:** “I reused the Target operating and valuation engines and my investment project's portfolio engine. Their original files remain unchanged. The new interface passes dated, per-share corporate values into an investment position rule. The point is one decision, not two dashboards.”
3. **Show the corrected design boundary:** “An important design check was that adding Target does not make the core ETF performance a valid estimate for the expanded portfolio. Target returns and covariances were missing, so the system withholds those combined metrics. This qualified what I could claim.”
4. **Show actual model evidence:** Show `docs/ai-system-comparison.md` and the app's low-DCF warning. “Both models questioned a maximum-loss guarantee. I rejected that description because the app explicitly says its low-case scenario is not a maximum-loss guarantee. I accepted the narrower concern that competition language does not prove future margin improvement. Their agreement did not establish truth. Gemma also returned fenced JSON, which failed the strict format guard; I kept that failure rather than weakening the guard. These checks supported continued deferral.” The exact model IDs and original receipts remain linked in the comparison file.
5. **Show student record:** Show the locked prediction commit, then Section 4 of `docs/changed-input-results.md` and the linked before/after/restored screenshots. “I preserved my prediction before changing future operating margin by minus one percentage point. Base valuation fell from $120.79 to $93.96. Weights stayed unchanged, but the numerical screen unexpectedly changed to STOP. My first explanation gave the wrong cause. After I saved it, Codex checked the output and code; I then corrected my diagnosis: the low scenario failed its funding and minimum-cash check. That review assistance is disclosed separately. Restoration returned the original values.” Do not describe the assisted correction as the original AI-off diagnosis.
6. **End:** “The proposed action at the saved price is to defer Target. I also defer actual system use while the evidence boundaries remain unresolved. Integration made the failure conditions clearer; it did not turn conditional estimates into forecasts.” Revise this ending if your final judgment differs and update the memo consistently.

## Video 2 — Technical overview and cross-component validation

Use the [detailed Video 2 recording guide](video-2-recording-guide.md) for the prepared code links, separate test-window setup, exact clicks, approximately 600-word narration and live demonstration/reset. It supersedes these abbreviated cues where more specific.

Target 5–6 minutes, maximum 10. Open tabs in advance: README, `capstone_engine.py`, reused valuation engine, `ai_review.py`, tests, app. You may switch between prepared tabs; do not spend time locating every line.

1. **Opening disclosures**, then show repository: “The app displays the engines. The corporate engine produces cash flows and the enterprise-to-equity bridge. The capstone contract exports TGT, the cutoff, USD per share and the low/base/high values.”
2. **Show `validate_contract`:** “This checks issuer, currency, date, scale, price basis, scenario ordering and version. A different issuer or a million-dollar scale cannot silently enter position sizing.”
3. **Show `position_from_valuation`:** “The rule applies the price discount, concentration cap and low-scenario loss budget on a discrete grid. These limits are proposed assumptions. The low scenario is not a guaranteed maximum loss.”
4. **Show `run_case`:** “The ETF core funds the sleeve proportionally. Total weights and the SGOV reserve are checked again. A failed accounting case, source check or infeasible core stops reliance. ETF-only performance is not reported as expanded-portfolio performance.”
5. **Show `ai_review` and actual receipt:** “The model interprets filing text and challenges the reasoning. The guard checks copied metrics, source quotes and the snapshot; the gate withholds missing, blocking or unreviewed output. Syntactic validation cannot establish semantic truth.” Explain your actual challenge briefly.
6. **Run one meaningful existing developer test** in the second terminal:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -p test_capstone.py -k corporate_margin -v
```

Say only after the output appears: “This test changes the operating assumption upstream, recomputes corporate value and checks that financing failure stops the Target position. The displayed result shows whether those specific assertions passed.” Do not say the full suite ran when one test ran.

7. **Show app**, price 95, unchanged margin; then margin −1.0 and the STOP/failure panel. This is the pre-existing developer demonstration, not a new student prediction. Restore controls and show the base again.
8. **Show README setup**, then the limitation: “A clean user installs the dependency, starts Streamlit, and can reproduce the numeric report without a market-data download. The actual AI route requires configured Purdue access. Frozen data, uncertain corporate assumptions and absent combined covariance limit investment use.”

## Video 3 — Committee recommendation

Use the [detailed Video 3 recording guide](video-3-recording-guide.md) for the live opening, short prepared narration, exact price/margin changes, funding failure, restoration and closing ask. It supersedes these abbreviated cues where more specific.

Target 3–4 minutes, maximum 8. **Begin with the app actually running live.** No source-code tour.

1. Give the opening AI/ownership and education disclosures.
2. “I recommend deferring Target at the saved reference price and deferring the system for actual investment use. I request only a bounded classroom process evaluation after independent review. The intended horizon is twelve to twenty-four months, with quarterly review.” Use this only if it is your reviewed final recommendation.
3. Show valuation: “The conditional range is about eighty-six to one hundred fifty-three dollars per share, base about one hundred twenty-one, compared with the saved one hundred fifty-three dollar reference price. The proposed twenty-percent price discount screen is about ninety-seven dollars. It is a review trigger, not a buy instruction.” Exact visible figures remain available in the app.
4. “A candidate issuer position ranges from zero to five percent, subject to the low-scenario contribution budget. The low DCF case is not a floor; total loss could consume the whole issuer weight, and other assets can also lose.” Show the rule/weights panel.
5. Demonstrate one short live case and restoration. Explain the financial consequence; do not repeat Video 2's code or full test. State that a numeric candidate is still subject to review.
6. Show limitations: “Debt cost, market-debt proxy, terminal economics and cutoff balances remain uncertain. The ETF core's historical estimates do not describe the expanded portfolio. Dates are frozen; current suitability and source permission are not established. AI findings require independent challenge.”
7. End with the ask and reversal: “Defer a real allocation and production use. Permit only classroom evaluation under these restrictions. Reassess on a price/valuation change, breached risk limit, failed funding or source check, or unresolved AI finding. No trades are requested.”

## After each recording

Check the final export runtime; upload to YouTube; enable and correct captions; verify screen/audio/face and logged-out playback; save the actual corrected transcript; provide the URL and displayed runtime. The final manifest indexes actual video timestamps, not this rehearsal plan. Final submission is Markdown documents, manifest, repository/video links and actual transcripts; MP4 uploads are not requested.
