AI used: ChatGPT/Codex assisted with implementation, source review, developer tests and documentation drafts. The exact underlying model/version was not exposed in this session. My actual Purdue GenAI call and dispositions are preserved separately. The analysis and the decision are mine.

Education only — not investment advice.

# Capstone validation and AI-use record

## Status and decision boundary

Prepared submission record; no Brightspace submission or receipt is claimed. Numeric engines and the guarded AI route are implemented. Both actual Purdue generations, my checked dispositions, policy/horizon review, locked prediction, reported manual experiment, follow-up numeric reproduction, initial reconciliation and disclosed post-run correction are preserved. Another person's cold-run attempt, setup failure, assisted recovery and successful reported base/change/reset observations are recorded; it was not wholly unaided. All three video links, supplied captions, transcripts, reported runtimes and reported Incognito checks are recorded. The repository is public. I support continued deferral of Target and explicitly recommend deferring actual investment system use while continuing classroom testing. Developer tests do not establish student ownership or sound economic assumptions.

## My policy review

I supplied and approved this wording after the AI-assisted explanation of each limit's purpose:

> I agree with the proposed limits (20% valuation discount, 5% Target cap, 0.5% scenario-loss budget, and 10% minimum SGOV) because it covers the price cushion, company concentration, modeled downside, and reserve.

Recorded approval is for classroom testing under my system-use deferral. The purposes are a valuation cushion, issuer concentration control, sizing against a conditional downside scenario, and a Treasury-bill ETF reserve. These exact percentages are policy choices, not empirically established optimal settings, a maximum-loss guarantee, or approval of an actual investment. Codex explained the concepts and suggested the purpose categories; I then supplied the agreement above. This is AI-assisted policy review, not the protected AI-off exercise. My horizon and monitoring-plan agreement is recorded below.

## My horizon and monitoring-plan review

I supplied this agreement, preserved exactly:

> Yes, I agree with the proposed 12-24 month horizon and review plan because pairing quarterly earnings updates with event driven stop/reassesment triggers keeps decisions grounded in fresh evidence while preventing stale data or price moves from forcing premature trades. Keeping the reccomendation at classroom testing rather than actual investment use is the best choice until the model and controls are fully validated.

I accept a prospective 12–24-month investment horizon, quarterly review using updated earnings evidence, and earlier reassessment/stop conditions for a changed price/valuation screen, a breached risk/reserve limit or failed source/accounting/funding/AI checks. These are a future review policy, not a claim that quarterly updates or source refreshes have already occurred. Crossing a screen is not an automatic trade. My recommendation remains to defer actual investment use and continue classroom testing. Validation must support a specified decision use; it cannot eliminate all uncertainty or guarantee future results.

Codex explained the proposed plan and its triggers; I supplied the agreement above. This is disclosed AI-assisted review, not the protected AI-off prediction. My wording is unchanged, including its spelling.

## Research/reuse boundary

The capstone joins existing Project 1 Target engines and Project 2 investment code. `data/reuse-provenance.json` records byte hashes, available source commit and the package-relative import change. Neither original project is edited. Original input status strings and earlier student approvals do not certify the capstone. Editions A/B are not submitted under the current capstone instructions. The actual earlier Project 1 grade is not used as evidence of capstone correctness.

## Evidence graph

| Claim / decision use | Component and source/as-of | Convention / output | Test and result | Owner / reversal trigger |
|---|---|---|---|---|
| Target price screen fails at saved close | Corporate model; October 19 inputs; SEC filing HTML and historical ledger | USD/share, low/base/high about 86.04/120.79/153.12; saved close 153.29; 20% policy discount screen about 96.63 | Prior memo known-answer reproduction and signed bridge tests passed | I, the committee analyst; update price/valuation or withdraw on source failure |
| Hypothetical low-price sleeve must be bounded | Position rule consumes the corporate contract | Loss to conditional low DCF case times TGT weight ≤0.5% NAV; cap 5%, issuer grid 0.5 points | Budget-tightening, total-weight and total-reserve checks passed | I accepted classroom limits; breach budget/cap stops reliance |
| Margin deterioration can invalidate allocation | Future merchandise-cost share → FCFF → DCF → contract → investment | −1pp margin at hypothetical 95 reduces base value and triggers financing/accounting failures | Actual developer end-to-end test produces STOP; Target funded weight zero | Student; do not finance a sleeve on failed corporate outputs |
| Reference ETF core is reproducible, not an expanded-portfolio forecast | Project 2 saved September-ending price series; 59 returns | Annual arithmetic mean and sample covariance; constrained 70/30; estimated 6.02% net and 4.56% volatility | Prior output known answers, cost and window sensitivities passed | Student; infeasible mandate or failed source check stops allocation |
| Component agreement is not independent confirmation | Shared assumptions and dates in the interface | Corporate model date differs from ETF history and November monitoring capture; no historical backtest claim | Entity/date/currency/unit/price-basis/version contradiction tests passed | Student; mismatches block use rather than silently convert |
| AI review is attributable and cannot approve a trade | `ai_review.py`, exact per-snapshot prompt and actual response required | Copied metrics and exact quote guard; missing/unreviewed/invalid output withholds release | Synthetic adversarial fixtures passed; actual Purdue response preserved with a BLOCK finding; student DCF rejection and unchanged-deferral effect recorded; remaining finding open | I check meaning independently; BLOCK finding requires resolution |

## Interface audit

| Interface | Expected contract | Failure consequence and response |
|---|---|---|
| Issuer | TGT | AJG/other ticker rejected |
| Date | Exact October 19 corporate cutoff across corporate fields | Different date rejected; later evidence not substituted into this replay |
| Currency/scale | USD financial millions and million shares upstream; USD/share downstream | EUR or USD-millions downstream rejected; no silent scale inference |
| Price basis | Unadjusted provider close or explicitly hypothetical comparison price | Adjusted-return-price basis rejected |
| Frequency | Annual DCF inputs; monthly ETF returns annualized consistently | No Treasury yield treated as ETF return; no TGT expected return inferred from price/value gap |
| Scenario | Future margin shifts affect FY2027–FY2031 cost shares; cutoff/stub unchanged | Accounting/funding failures stop the sleeve even if another numeric screen passes |
| Weight | Total NAV, issuer 0.5-point grid, ETF core five-point grid | Recheck total SGOV reserve after funding TGT; no rounding into a false pass |
| Model version | `valuation-position-v1`; full snapshot hash for AI | Mismatched contract/review rejected |
| Ownership | Student prediction, actual model output and independent review are separate | No AI-generated student attestation or synthetic actual-response claim |

## Executed developer validation

`outputs/reproduced-results.json` contains actual execution timestamps, inputs, contract, accounting failures, allocation and snapshot IDs for reference, hypothetical price, adverse/favorable margin, cost, shorter window and reserve cases. It is **not** a precommitted AI-off exercise. Unit tests reproduce prior published answers, check known FCFF and EV/equity calculations, invalid inputs, changed financial behavior, wrong interface data and missing/corrupt evidence. UI tests cover launch, scenario failure, restoration, missing manual attribution and stress-table rendering. Actual counts and environment are preserved in `outputs/developer-verification.json` after execution; do not treat this paragraph as proof of an unexecuted check.

The adverse margin case demonstrates a meaningful failure condition rather than merely showing that code runs. WACC/growth sensitivity does not validate the assumed debt cost, market-value proxy or terminal economics. The reuse hash checks source preservation, not original vendor authenticity or permission.

Current developer check: 38 tests passed; `outputs/current-test-verification.json` records the time, code commit, Python version and log. The first attempt was blocked by Windows sandbox permissions on temporary files; the same suite passed after approved execution outside the sandbox, without code or financial-assumption changes. Earlier isolated and Git-exported checks each passed 32 tests; later reset checks passed 35. Their original evidence remains historical, not a claim about a later final bundle. The earlier `pip check` found no broken requirements and the local server previously returned `ok`. UI tests use an in-process Streamlit runner, not a human visual review. No new source-data download or actual Purdue generation occurred in the current test run.

## AI output challenge

I executed a second actual Purdue request with `gemma4:26b-a4b`, captured at `2026-12-10T20:01:31.881954+00:00`. It received exactly the same prompt and case as `gpt-oss:120b`, without the first output. Its original guard failed because it returned a Markdown-fenced JSON object rather than raw JSON. Codex verified equal prompt hashes, snapshot IDs and copied metrics and preserved both original responses. Removing only the outer fences in memory passed the same guard for diagnostic inspection, but the application guard and original FAIL are unchanged. Both models raised similar DCF concerns; agreement alone does not establish truth. The factual comparison, independence limitations and my supplied interpretation are in `ai-system-comparison.md`.

The required generative component performs qualitative cross-component reasoning; arithmetic remains deterministic. A missing, malformed, stale-snapshot, altered-metric or blocking review cannot release the packet. A synthetic negative test deliberately shows false semantic prose passing a syntactic guard, so independent human review remains required. No synthetic fixture is described as actual generated content. See `docs/ai-component.md` for the actual Purdue route, evidence receipt and permitted manual fallback.

Actual receipt: `outputs/ai-review/first-review.json`, Purdue `gpt-oss:120b`, captured 2026-12-09T03:41:25.269436+00:00. Exact prompt, raw response, content hashes and guard outcome are preserved. The guard passed, but the response includes a BLOCK claim. The app reloads this evidence only for its matching snapshot and keeps the packet withheld. I inspected the actual app warning, rejected the DCF guarantee claim, and stated that evidence supporting deferral remains unchanged. The original response and automatic BLOCK gate remain intact; source/financial validation and final artifact reconciliation remain open. See `ai-output-check.md`. Code implementation and ChatGPT preparation alone do not satisfy the actual in-system call requirement.

Additional actual student AI review: I agree that the competition passage does not by itself prove future margin improvement, explaining that quantified operating strategies/evidence are needed. Their exact wording and assistance disclosure are in `ai-output-check.md`. This does not claim achieved cost reductions, validate the assumed margin path, or adopt the AI's additional unsupported attribution to differentiation. I stated that this concern supports keeping the financial defer recommendation and separately adopted deferral of actual system use while continuing classroom testing; exact wording is preserved in the review record.

My project-specific reflection on useful AI assistance, the reset defect and my own observations is preserved in [ai-key-prompts.md](ai-key-prompts.md). Together with my two-model comparison and actual warning check, it records useful AI work, a consequential model error, my check and the unchanged defer decision. The requested accuracy/spelling edits and Codex execution are disclosed; this is not an AI-off exercise.

## Locked Changed-Input Record

I reported completing my prediction with AI off on December 10, 2026, at 4:25 PM Eastern. Codex mechanically saved my supplied text, added my reported preparation time and authorship confirmation, and committed/pushed it before my reported manual experiment. The immutable prediction is [commit 1e6567e](https://github.com/fallsr2005/capstone-integrated-financial-analysis-system/blob/1e6567e286cd8778e6524bb5f981bb82cd98b579/docs/changed-input-prediction.md), committed at 4:39:50 PM Eastern. The change was future operating-margin shift from 0.00 to −1.00 percentage points, with every other control at base. My preparation-time/authorship statement is reported evidence; Git does not independently establish AI-off authorship.

I supplied screenshots of my manual base, changed and restored app states. A subsequent mechanical reproduction is saved in [the numeric record](../outputs/student-experiment/20261210T215841019815Z.json), at 21:58:40 UTC; it is explicitly a follow-up run, not a claim about the manual run's exact execution time. It verifies unchanged committed prediction content and reports exact base/restoration equality. No API generation was part of this recorder.

My initial comparison, explanation and decision effect are preserved in [changed-input-results.md](changed-input-results.md). I reported my comparison as AI-off; mechanical saving and subsequent assistance are disclosed. I correctly observed reduced valuations, unchanged weights/system DEFER and an unexpected numerical STOP. My original diagnosis incorrectly attributed STOP to valuation/loss thresholds. After that text was saved, Codex checked the actual record/code and identified the low-scenario FY2031 funding/minimum-cash failure. I supplied a revised explanation and authorized two precision edits, preserved separately in Section 4. The original mistaken diagnosis remains visible, with Section 4 explicitly superseding it. The price screen also slightly missed my predicted range ($75.17 versus $66–$75); my prediction was not changed to fit results. This is not a claim of a wholly unassisted correct diagnosis.

## Exactly three failure-budget priorities

| Priority | Failure mode / uncertainty | Decision effect | Decisive check / response |
|---:|---|---|---|
| 1 | Stale/incorrect issuer data, unit/date mismatch, assumed debt cost or distorted terminal economics | Valuation and position can agree for the wrong reason | Contract/hash checks; source-to-claim trace; independent refreshed corporate evidence before real use; defer meanwhile |
| 2 | Low DCF case mistaken for worst loss; absent TGT/core covariance | Oversized risk or fabricated combined performance | Budget/total-loss comparison, margin-to-STOP test, reserve check; withhold combined risk metrics and any loss guarantee |
| 3 | AI generates plausible false reasoning, stale evidence or untraceable figures | Committee relies on unsupported narrative | Snapshot/metric/quote guard plus actual human challenge; withhold invalid/blocking/unreviewed response |

## Cold-run and consistency evidence

Developer isolated-environment setup and automated UI runs are recorded separately from the human review. The earlier developer setup failed at sandboxed `ensurepip`, then succeeded with approved execution permissions. No changed financial assumption cleared that failure. The later [cold-run review](cold-run-review.md) records another person's attempt on my computer using a fresh extracted ZIP. Initial folder/extraction confusion required clarification; installing inside the long project path failed on Streamlit assets. A fresh shorter-path environment installed successfully, and I reported that the reviewer saw the expected base values, changed-margin STOP and successful reset. The environment was Python 3.13.14; Codex compared 19 application/requirements/ledger files with the preserved revision, matching after line-ending normalization. The log distinguishes report timestamps from exact execution times and records assistance rather than claiming unaided setup success. The README now includes the successful shorter-path commands and explicit folder-opening instructions; the reviewer did not independently repeat that newly rewritten README from scratch.

Memo, launch draft and supplied captions use the same base values and defer/conditional-use boundary. Video 1 is [riFTVCVTAkg](https://youtu.be/riFTVCVTAkg), reported 3:32 in Studio and 3:31 in playback; the conservative 3:32 is recorded. Video 2 is [081IeHPHwg8](https://youtu.be/081IeHPHwg8), reported 5:56. Video 3 is [jL21GtEr190](https://youtu.be/jL21GtEr190), reported 4:08. All are below the capstone's respective 6/10/8-minute limits. I reported successful Incognito playback for each. Supplied captions/transcripts and their original versions are preserved; caption timing is not used to infer video duration. No independent face-camera, live-opening, complete audio or caption-playback verification is asserted by Codex.

I authorized only three post-recording wording corrections: Video 2's `unnecessary` to `necessary`, and Video 3's model name `GBT OSS` to `GPT-OSS` and `1% percentage point` to `one percentage point`. Corrected SRT copies and readable transcripts label that authorization. Original SRT files remain unchanged, including spoken slips; the corrected text is not proof that different words were spoken. The YouTube caption tracks were not changed by Codex. In particular, if `unnecessary` was actually spoken, `necessary` is a transparent correction to the statement, not a verbatim transcript claim.

At my request the repository was changed from private to public on December 10; unauthenticated GitHub metadata access is verified in `outputs/repository-access-verification.json`. The submission manifest distinguishes reported video playback from checked repository-file access and records attachment hashes. Public visibility does not establish third-party redistribution permission. No Brightspace submission, on-time status or receipt is claimed.

## Material AI use and disposition log

| Interaction | Work and disposition | Evidence / limitation |
|---|---|---|
| December 7, ChatGPT/Codex, underlying model/version not exposed | Inspected current assignment and earlier code; chose reuse and proposed an integrated Target position screen | User chose Target/Project 2 approach; financial/system deferral stated later by me; four classroom limits accepted later; horizon/monitoring plan accepted later; final reconciliation remains pending |
| December 7, same tools | Proposed per-share interface and bounded sleeve; rejected attributing ETF-only performance to the TGT-inclusive portfolio | Independently checked reused universe and absent TGT returns/covariances; combined metrics withheld |
| December 7, same tools | Implemented guarded Purdue route, synthetic adversarial checks, financial tests and document drafts | Actual run results recorded by verification tool; no Purdue output or student acceptance invented |
| December 8 Eastern / December 9 UTC, Purdue GenAI API `gpt-oss:120b` | I executed the actual model request; guard passed, model returned REVIEW with a BLOCK finding | Original prompt/response and hashes preserved; student DCF rejection and unchanged-deferral evidence explanation recorded; other findings remain open |

## Limitations that change the action

The low scenario is not a guaranteed floor; historical ETF estimates are not forecasts; adjusted prices can be revised; no combined Target risk estimate exists. Data rights and original price timing remain unresolved. Debt cost, weights, cutoff cash/debt, dilution and terminal ROIC remain conditional. Production use is deferred rather than treating tests or disclosure as cures. Later real use requires refreshed admissible sources, approved assumptions, independently challenged AI evidence and a committee decision. The recorded deferral decisions do not approve the system for investment use, validate all assumptions, or guarantee a grade.
