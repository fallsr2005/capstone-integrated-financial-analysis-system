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

## Reflection to complete before submission

I still need to provide my own project-specific reflection covering:

- What the AI did well, with an example from the actual app or workflow.
- Where it struggled or overstated a conclusion, with the preserved response or defect.
- What I checked independently and how that changed or confirmed my decision.

The recorded warning check and my supplied comparison paragraph address the checked model error and unchanged decision. Two actual separate model outputs and their identical prompts are preserved; `ai-system-comparison.md` records the factual comparison and my interpretation with editing assistance disclosed. My statement about what AI did well and review of the format-handling lesson remain to complete; this prompt index does not invent those reflections.
