# Actual generative-AI component and completion protocol

The component is `ai_review.py:run_genai_review`; the guard is `validate_review`; the release gate is `committee_gate`. The task is qualitative challenge of the valuation/allocation reasoning, dependency and evidence boundaries. Numeric calculations remain in deterministic code. Missing review, altered metrics, incorrect snapshot, unsupported quotes, BLOCK findings or absent human challenge withhold release. No model is allowed to approve an investment.

## API route

Follow [Purdue RCAC's API guide](https://docs.rcac.purdue.edu/services/genai/api/). Sign in yourself and obtain/manage the credential through Purdue. Do not paste it into chat or commit it. Configure `GENAI_API_KEY` and `GENAI_MODEL` in the local process environment; `.env.example` names variables but is not automatically loaded. The model must be an ID actually available to your account, retrieved from `https://genai.rcac.purdue.edu/api/models`. The completion endpoint is `https://genai.rcac.purdue.edu/api/chat/completions`.

In the app choose **Run actual Purdue GenAI review**, then download the actual prompt/output/guard receipt. Read the response. Independently inspect at least one consequential finding, record whether it was accepted, qualified, corrected or rejected and why, and preserve the effect on the decision. Save the redacted receipt under `outputs/ai-review/` only after checking that it contains no personal data or secrets. A checkbox alone is not an adequate disposition record.

## Manual protocol if API access/request fails

Preserve the real access/failure note; do not invent a failed call. Download the exact prompt for the selected input snapshot, use it in Purdue GenAI Studio, and paste the actual response into the app's manual protocol with the model name/ID actually shown. Download the receipt, validate it and document the independent challenge. The exact prompt, raw output and validation must remain available. A canned fixture or code-generated paragraph is not a substitute for a model response.

## Challenge and failure tests

Unit tests use explicitly synthetic fixtures to corrupt copied numbers, quote attribution, verdict, snapshot identity and JSON structure. A separate negative test intentionally supplies semantically false prose that passes the syntactic guard: this exposes the need for independent human challenge. Do not describe that fixture as a real AI mistake. The rubric also requires an actual challenged/corrected in-system generative output; the actual response is now preserved, and I have checked and rejected its DCF guarantee assertion, with an unchanged-deferral evidence explanation. I also accepted the limited margin-evidence concern; final financial validation and the independent-system comparison remain open.

## Status

I successfully called Purdue `gpt-oss:120b` from their local PowerShell environment. The actual receipt is preserved in `outputs/ai-review/first-review.json`, captured at 2026-12-09T03:41:25.269436+00:00. The guard passed; the model returned REVIEW with a BLOCK finding. I checked the DCF claim against the app warning, rejected it, and stated that supporting deferral evidence is unchanged. I accepted that competition language alone does not substantiate margin improvement, without treating its extra causal attribution as established. See `ai-output-check.md`. No API key or blanket acceptance of the model is recorded. The specific student rejection and decision effect are documented separately.
