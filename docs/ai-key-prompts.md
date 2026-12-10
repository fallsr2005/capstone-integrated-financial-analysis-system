# Key prompts and reflection evidence

These prompts are copied from my actual capstone conversation or the saved actual model request. The discussion spans December 7–10; I do not reconstruct exact per-message timestamps that were not exposed. This is a selected material-prompt index, not a claim that it is a full chat export.

## Scope and implementation

Actual request:

> Ok complete all project requirements and make sure to get an A+

Context: I requested the implementation and evidence package after choosing reuse of Target and my investment work. Codex built the integration, tests and drafts. A grade cannot be guaranteed; my independent exercise, recording and review obligations are not replaced by this request.

## Reset defect

Actual request:

> I tried clicking restore all base controls and that button doesn't restore all of the base controls when i click it

Context: I reported an actual app problem. Codex changed reset handling to assign all five baseline values and added a regression check covering all five controls and another rerun. `outputs/reset-verification.json` records the developer checks. The earlier test covered only price/margin and was insufficient to establish full browser reset behavior.

## Actual in-system generative review

The full exact prompt, model identifier, capture timestamp, raw output and hashes are in `outputs/ai-review/first-review.json`. It asked the model to interpret an actual issuer passage and challenge the valuation/allocation reasoning, preserving metrics and evidence quotations. The response passed the structural guard but included a claim I rejected after checking the app warning; the actual response is unchanged.

## My independent output check within AI-assisted discussion

Actual conclusion:

> I reject the AI's claim because the warning from the model says the calculation is not a maximum loss guarentee.

The app warning, my additional explanation and the assistance boundaries are preserved in `ai-output-check.md`. This is not represented as the protected AI-off changed-input exercise.

## My reflection on what AI did well

> AI did well in my capstone by gathering all of my thoughts, research, and previous graded feedback and created an app that connects to the capstone assignment. Codex specifically was the main AI that I used and it helped me to build automated tests and checks for my app and it allowed me to understand certain financial concepts. Within the app, I noticed that the reset-button did not work to essentially change the app's sliders back to its default settings. After I figured that out, I told AI to fix it and it acted accordingly making my app user friendly.

Editing disclosure: I supplied this paragraph and authorized replacing “real time tests within my app” with “automated tests and checks for my app,” correcting “financual” to “financial,” and correcting “accodringly” to “accordingly.” Codex applied those three changes and normalized spacing. Codex had prompted the reflection topics and suggested possible examples. This is AI-assisted reflection, not the AI-off exercise.

The automated test execution is recorded as Codex/developer work; I do not claim to have independently authored or executed all those tests. I reported the reset problem and subsequently confirmed the restored base controls in the app.

My earlier comparison paragraph and warning check cover where the model reasoning struggled, what I checked, and the unchanged defer decision. Two actual model outputs, their identical prompts, the format failure, and my comparison interpretation are preserved in `ai-system-comparison.md`. The technical format diagnostic is attributed to Codex, not presented as a discovery I independently made. The final recordings and independent changed-input/cold-run evidence remain separate requirements.
