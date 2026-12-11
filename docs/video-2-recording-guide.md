# Video 2 — technical overview: recording actions and script

Recording status: The author supplied [the recorded Video 2](https://youtu.be/081IeHPHwg8) and reported successful Incognito playback. Actual displayed runtime has not yet been supplied. The supplied captions are preserved unchanged in `captions-video-2.srt` and as readable text in `transcript-video-2.txt`, at the author's request. A material necessary/unnecessary wording question is noted for audio confirmation. The preparation script below is not the recording transcript.

This is an AI-assisted preparation script, not the actual video transcript. Say only statements you understand and agree with. Preserve the final recording's actual captions separately.

Target 5–7 minutes, maximum **10:00**. Rehearse with a timer and include navigation/typing time. You do not need to explain every line or read entire files. Read only the **Say** paragraphs; the **Do** instructions are actions, not narration.

## Prepare first

Keep the already-running browser app and its server PowerShell window open. Use the actual working Local URL; the reviewer instance was `http://localhost:8501`. Click **Restore all base controls**. This video does not require another API call or an API key on screen.

Open these browser tabs before recording:

| Tab | Link | What to show |
|---|---|---|
| 1 | [README](https://github.com/fallsr2005/capstone-integrated-financial-analysis-system/blob/main/README.md) | Windows setup section |
| 2 | [Corporate valuation code](https://github.com/fallsr2005/capstone-integrated-financial-analysis-system/blob/main/reused/corporate/valuation_engine.py#L8) | `fcff_from_operating`, `discount_cashflows`, `equity_from_enterprise` near the top |
| 3 | [Contract and position code](https://github.com/fallsr2005/capstone-integrated-financial-analysis-system/blob/main/capstone_engine.py#L45) | `validate_contract`, then `position_from_valuation` |
| 4 | [Integration and STOP gate](https://github.com/fallsr2005/capstone-integrated-financial-analysis-system/blob/main/capstone_engine.py#L89) | `run_case`, especially lines 102–132 |
| 5 | [AI code](https://github.com/fallsr2005/capstone-integrated-financial-analysis-system/blob/main/ai_review.py#L76) | Start at `validate_review`; later scroll to `run_genai_review` and `committee_gate` |
| 6 | [Meaningful test](https://github.com/fallsr2005/capstone-integrated-financial-analysis-system/blob/main/tests/test_capstone.py#L67) | `test_corporate_margin_changes_investment_end_to_end` |
| 7 | [Live app](http://localhost:8501) | Top of app at base controls |

The code line numbers are navigation aids, not words to read. If a link does not position correctly, find the named function before recording. Keep text large enough to read.

### Prepare one separate test PowerShell window

You need the server window to keep the app running, plus a separate window to execute the test. Open a new PowerShell window and enter:

```powershell
cd "C:\Users\rocco\OneDrive\Documents\FIN_43900\capstone-integrated-financial-analysis-system"
```

This is the original capstone working folder, with its already-tested `.venv`. Its application code matches the compared reviewer copy; the review log records the comparison. Do not use the failed `.venv` inside the deeply nested Downloads copy.

The test command is:

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s tests -p test_capstone.py -k corporate_margin -v
```

You may practice it before recording. Codex checked this exact command: it selects one test and passed. During the recording, execute it again so the video shows the actual run, not just old output. You can enter `Clear-Host` beforehand to make the new run easy to see. Keep this test window ready behind the browser and use **Alt+Tab** to switch. Do not stop the server terminal.

Record the browser, your microphone and your face in Clipchamp. Keep notifications and unrelated private windows out of the recording.

## 1. Opening and architecture — target 0:00–0:35

**Do:** Show Tab 1. Give the full opening disclosures.

**Say:**

> I used ChatGPT and Codex for code, tests, evidence review and this presentation draft, and GPT-OSS and Gemma through Purdue GenAI Studio for evidence challenges. The analysis and the decision are mine. This is education only, not investment advice.
>
> This technical overview follows the data from corporate cash flows into Target position sizing, the ETF funding rule and the AI review gate. The app is the interface; the financial engines perform the calculations.

## 2. Corporate cash flows and valuation — target 0:35–1:15

**Do:** Click Tab 2. Point to `fcff_from_operating` and its return formula. Then point to the discounting and equity functions just below it. You do not need to scroll through the whole file.

**Say:**

> Free cash flow equals after-tax operating profit plus depreciation, less capital expenditure and increased working capital. The model discounts future cash flows and terminal value. The equity bridge adds excess cash, subtracts debt and other claims, and divides by diluted shares. Upstream amounts and shares are in millions, producing dollars per share. These calculations depend on conditional operating and discount-rate assumptions; arithmetic consistency does not validate the assumptions.

## 3. Contract and position sizing — target 1:15–2:00

**Do:** Click Tab 3. Point to `expected` inside `validate_contract`, then scroll slightly to `trigger`, `downside`, `upper` and `weight` inside `position_from_valuation`.

**Say:**

> This contract checks Target's identity, currency, date, per-share units, price convention and model version. It also checks the order of the low, base and high values.
>
> Position sizing requires a twenty-percent discount to base value, caps Target at five percent, and limits its contribution to the conditional low-case loss to half a percent of portfolio value. It rounds down on a half-percentage-point grid. These are classroom policy limits. The low DCF case is not a guaranteed loss floor.

## 4. Integration and failure handling — target 2:00–2:40

**Do:** Click Tab 4. Point to the merchandise-cost adjustment, then `corporate_failures`, the STOP branch and the combined-weight calculation.

**Say:**

> A margin shift changes future merchandise-cost shares and reruns corporate valuation. The ETF engine separately searches its five-percentage-point allocation grid. A Target sleeve is funded proportionally from that core, and the total SGOV reserve is checked again.
>
> Corporate check failures, an infeasible core or failed signal evidence trigger STOP and zero executable Target weight. The core's return and volatility are not presented as the performance of a portfolio containing Target.

## 5. Actual AI route, guard and gate — target 2:40–3:30

**Do:** Click Tab 5. Point to `json.loads`, the snapshot comparison and metric check in `validate_review`. Scroll to `run_genai_review` and point to the request. Continue to `committee_gate` below it. Do not open API-key settings or run a new API call.

**Say:**

> The Purdue API call interprets filing evidence and challenges financial reasoning; it does not calculate the valuation. The guard requires structured JSON, the correct snapshot, unchanged metrics and matching evidence quotations. The packet gate withholds missing, invalid, blocking or unreviewed responses.
>
> Both actual model receipts are preserved. I rejected the guarantee description against the app warning and accepted the narrower margin-evidence concern. A response can pass structural checks and still reason incorrectly, so human challenge remains necessary. The original BLOCK and Gemma format failure remain intact.

## 6. Show and run one meaningful test — target 3:30–4:25

**Do:** Click Tab 6. Point to `price=95.`, `operating_margin_shift_pp=-1.`, and the assertions for failures, STOP and zero Target weight.

**Say:**

> This existing developer test uses a hypothetical ninety-five-dollar price and lowers future operating margin by one percentage point. It checks that valuation falls, corporate checks fail, the financial action becomes STOP and executable Target weight becomes zero. This tests a consequential failure across the two components.

**Do:** Press **Alt+Tab** to the prepared test PowerShell window. Enter the test command above and press Enter. Wait for the result. Point to the named test, `Ran 1 test` and `OK` only if those actually appear.

**Say, only after successful output:**

> The one selected test passed. That confirms its specific assertions, not the model's economic accuracy or the results of an unrun test suite.

If it fails, stop and investigate before presenting a final successful recording. Do not say OK over failed output.

## 7. Short live demonstration and reset — target 4:25–5:35

**Do:** Return to the browser, Tab 7. Start with restored base controls. Change only the TGT comparison price to **95.00**, keeping the margin shift at **0.00**. Show the candidate/combined-weight panel.

**Say:**

> With unchanged operating assumptions, the hypothetical ninety-five-dollar price permits a five-percent candidate Target sleeve. That is conditional sizing, not authorization to trade.

**Do:** Change operating-margin shift to **−1.00**. Show **STOP**, then expand **Valuation bridge, assumptions and actual failure checks**. Point to the failure table, especially the low-scenario FY2031 funding/minimum-cash failure. Do not read the full JSON bridge.

**Say:**

> Under the margin stress, the low scenario fails its funding and minimum-cash check. STOP blocks the Target allocation even at the lower comparison price. Diagnostic valuations remain visible, but they do not establish feasibility.

**Do:** Click **Restore all base controls**. Confirm comparison price **153.29**, margin **0.00**, numerical **DEFER_TARGET**, base valuation **120.79** and price screen **96.63**.

**Say:**

> Reset returns the original controls and results. This is a demonstration of the existing developer test case, separate from my preserved independent experiment.

## 8. Reproduction and limitations — target 5:35–6:15

**Do:** Click Tab 1 and show the Windows setup instructions.

**Say:**

> The README explains extraction, opening PowerShell in the project folder, using a short environment path and launching the app. A reviewer encountered the Windows path-length problem; assisted recovery worked and the instructions were repaired. No key is needed for the numeric replay, while a new Purdue request needs locally configured access.
>
> Frozen data, uncertain financial assumptions and missing combined covariance limit the result. My recommendation remains to defer actual investment use while continuing classroom testing.

**Do:** Stop recording. Do not continue into the committee presentation.

## Finish

Check the actual final export is at most **10:00**, with readable code/test output, visible face and clear audio. Target 5–7 minutes; quiet navigation and command waits count. Do not lengthen the script with a line-by-line explanation of every function.

Suggested title: **FIN 43900 Capstone — Video 2: Technical Overview and Validation**.

Export 1080p MP4, upload Unlisted or Public, correct captions against the actual edited audio, check Incognito playback, and supply the link, actual displayed runtime and caption file. The finished recording and actual transcript—not this script—are the submission evidence.
