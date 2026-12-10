# Video 1 — recording actions and prepared script

This is an AI-assisted presentation script, not the transcript of a recording. Say only statements you understand and agree with. After editing the video, correct captions against the actual audio and preserve that actual transcript separately.

Video purpose: how I built the integrated system with AI, what I checked, where AI was wrong, and what changed as a result. Target 4–5 minutes; maximum 6:00. The narration is approximately 465 words, with navigation time in addition; timing cues below are approximate, not deadlines for each section. Do not add a detailed code walkthrough or another live stress test to this video. Those belong in the later videos. Rehearse once with a timer; navigation and pauses count toward runtime.

## Prepare before pressing Record

1. Use the already-running app at `http://localhost:8501`. Keep its successful server terminal open. Click **Restore all base controls** and verify the base values. Do not restart the app during this recording.
2. Prepare the browser tabs listed below, in order. You may open every link before recording. You do not need to show yourself finding them.
3. Record the browser screen, microphone and a small visible webcam view of your face in Clipchamp. Close notifications and unrelated windows. Do not record credentials or API-key settings.
4. Start with Tab 1 at the top of the app. Read only the **Say** text; **Do** text is navigation, not narration. Do not read headings or target times aloud.

| Tab | Open before recording | Starting position |
|---|---|---|
| 1 | [Live app](http://localhost:8501) | Top: title, disclosures, decisions and valuation |
| 2 | [Reuse/source audit](https://github.com/fallsr2005/capstone-integrated-financial-analysis-system/blob/main/docs/source-and-repair-audit.md) | Top: Reuse, source boundaries and repairs |
| 3 | [Actual AI comparison](https://github.com/fallsr2005/capstone-integrated-financial-analysis-system/blob/main/docs/ai-system-comparison.md) | Top comparison table; original receipts are linked here |
| 4 | [Second tab of the same live app](http://localhost:8501) | Scroll to yellow warning beginning “This budgets only the TGT sleeve loss…”; leave all controls at base |
| 5 | [Original prediction at its immutable commit](https://github.com/fallsr2005/capstone-integrated-financial-analysis-system/blob/1e6567e286cd8778e6524bb5f981bb82cd98b579/docs/changed-input-prediction.md) | Top, showing pre-run record and preparation time |
| 6 | [Results and adopted post-run correction](https://github.com/fallsr2005/capstone-integrated-financial-analysis-system/blob/main/docs/changed-input-results.md#4-adopted-post-run-correction-following-ai-assisted-review) | Section 4: adopted post-run correction |
| 7 | [Cold-run review](https://github.com/fallsr2005/capstone-integrated-financial-analysis-system/blob/main/docs/cold-run-review.md#actual-review-record--complete-after-execution) | Actual review record |

If a GitHub heading link does not position the page correctly, scroll to that heading before recording. You can switch tabs by clicking their browser tabs. No VS Code or terminal demonstration is required in this video.

## 1. Opening — approximately 0:00–0:25

**Do:** Show Tab 1 at the top. Keep your face visible.

**Say:**

> I used ChatGPT and Codex to help with code, tests, source checks and this presentation draft. I also used GPT-OSS and Gemma through Purdue GenAI Studio to challenge the financial reasoning. The analysis and the decision are mine. This is education only, not investment advice.

## 2. What I built and reused — approximately 0:25–1:00

**Do:** Click Tab 2. Point to the opening paragraph and source table. You do not need to read the table or open each source.

**Say:**

> I joined my Target corporate-finance model with my investment-management portfolio engine. Codex helped build the interface and app while preserving the original projects and recording copied-file hashes and the import adjustment. Corporate values now feed the Target position screen, and funding failures can block an allocation.
>
> One design check prevented an unsupported claim: the ETF core's performance cannot represent a portfolio containing Target without Target return and covariance data. The app therefore withholds combined performance estimates.

## 3. Actual AI output and my challenge — approximately 1:00–1:55

**Do:** Click Tab 3. Point to the two model columns and the PASS/FAIL row.

**Say:**

> These are two actual model responses to the same prompt and snapshot. GPT-OSS passed the format guard. Gemma returned JSON inside Markdown fences and failed it. I preserved that failure instead of weakening the guard. A format pass does not prove correct reasoning, and two agreeing models are not independent confirmation of the facts.

**Do:** Click Tab 4. Point to the yellow no-guarantee warning.

**Say:**

> I rejected their description of the low DCF case as a guaranteed loss floor because the app explicitly warns that it is not a maximum-loss guarantee. I accepted the narrower concern that competition language alone does not prove future margin improvement. That supported keeping my defer recommendation.

## 4. Prediction, result and correction — approximately 1:55–2:50

**Do:** Click Tab 5 and briefly show the preserved prediction. Then click Tab 6, already positioned at Section 4.

**Say:**

> I supplied my AI-off prediction and had Codex mechanically save and push it before the experiment. I reduced future operating margin by one percentage point. Base valuation fell from 120 dollars and 79 cents to 93 dollars and 96 cents. Weights stayed unchanged, but the numerical screen unexpectedly changed to STOP.
>
> My original diagnosis gave the wrong cause. After I saved it, Codex checked the output and code. I then corrected my explanation: the low scenario failed its funding and minimum-cash check. That review assistance is disclosed separately. The price screen also slightly exceeded my predicted range. I kept the original prediction, recorded the misses, and verified restoration.

## 5. What worked and what needed repair — approximately 2:50–3:30

**Do:** Click Tab 7. Point to the first failure and the response/fix entries. Do not read the paths or commands aloud.

**Say:**

> Codex helped organize the research and build automated tests. I noticed the reset button did not restore the controls, reported it, and the repair was tested. The current developer suite passed 38 tests.
>
> A reviewer then tried a fresh copy on my computer. Setup needed clarification, and installation failed because of a long Windows path. A shorter environment path worked, and the reviewer reproduced the base, changed and reset states. I documented the assistance and improved the README instead of calling it an unaided success.

## 6. Decision and limits — approximately 3:30–4:00

**Do:** Return to Tab 1 at the top. Point to **DEFER_TARGET** and **DEFER**.

**Say:**

> I recommend deferring Target at the saved reference price and deferring the system for actual investment decisions while continuing classroom testing. Frozen sources, uncertain financial assumptions and unresolved data-rights questions limit its use. AI helped build and challenge the system, but passing tests or producing plausible explanations does not establish investment suitability.

**Do:** Stop recording. Do not continue into a code tour or Video 2.

## Check before uploading

- Rehearse and check actual runtime. Aim for 4–5 minutes; do not exceed 6:00. If rehearsal is long, remove dead time or shorten wording before the final take. Do not speed up until financial statements become unclear.
- Confirm your face, screen and voice are visible/audible, the opening disclosures are complete, and numbers match what you actually said.
- Cuts are acceptable only if they preserve faithful evidence; check the final exported runtime after cuts.
- Suggested title: **FIN 43900 Capstone — Video 1: Building and Checking the System with AI**.
- Upload as Unlisted or Public, enable and correct captions, check logged-out playback, and preserve the final actual transcript. This guide is not the submitted transcript.
- The script's existence is not proof that the recording meets requirements; the finished video, actual transcript and final manifest must be checked.
