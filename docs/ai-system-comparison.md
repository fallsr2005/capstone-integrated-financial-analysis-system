# Two actual AI-model outputs: factual comparison and review

I ran two separate Purdue GenAI requests using different model families. The full original receipts are [GPT-OSS](../outputs/ai-review/first-review.json) and [Gemma](../outputs/ai-review/second-review.json). The [machine comparison](../outputs/ai-review/two-model-comparison.json) checks the prompts, input snapshot, copied metrics and output guards. Codex prepared the factual comparison below; my personal interpretation/reflection is still to be recorded.

| Item | `gpt-oss:120b` | `gemma4:26b-a4b` |
|---|---|---|
| Actual captured time, UTC | 2026-12-09 03:41:25 | 2026-12-10 20:01:31 |
| Input | Same exact prompt and numeric snapshot | Same exact prompt and numeric snapshot; the first response was not supplied |
| Original output format | Raw JSON | JSON enclosed in Markdown code fences, contrary to the requested format |
| Original strict guard | PASS | FAIL: JSON parser rejects the leading code fence |
| Copied numeric metrics | Match the input | Match the first output/input when inspected inside the fence |
| Semantic verdict | REVIEW, including a DCF BLOCK finding | REVIEW, including a similar DCF BLOCK finding |
| Margin concern | Claims competition text does not support a margin lift and attributes the assumption to differentiation | Questions inherent/static margin improvement and competitive pressures |

## What the recorded evidence establishes

The second API call succeeded; its response failed the application format contract. For diagnosis only, Codex removed exactly the outer Markdown wrapper **in memory** and reran the same guard. The inner JSON passed. This diagnostic does not change the original response, mark its original guard as passing, weaken the application guard, or authorize release. Both original receipts are preserved.

Both models repeated a claim that the low DCF scenario is being treated as a hard price floor. In my earlier check, I rejected that claim against the app's explicit no-guarantee warning and stated that the evidence supporting deferral was unchanged. Similar output from a second model does not by itself establish that the accusation is true. The existing warning and complete-loss statement, rather than the count of agreeing models, are the relevant checks.

Both outputs also go beyond the supplied evidence in describing the model's assumed margin behavior. I accepted the narrower concern that the competition passage alone does not substantiate improvement. I do not treat either generated causal attribution as an independently established source fact.

## Independence boundary

Operational check: Codex reran all 35 capstone tests successfully and checked the running app's health. It also verified the original pass/fail results, that the inner Gemma JSON passes the guard when only its outer wrapper is removed for diagnosis, and that a changed financial metric is still rejected. Neither original receipt changed, neither guard was relaxed, and both packet gates still withhold release. The actual check is preserved in `outputs/ai-review/operational-verification.json`. This is developer verification, not my independent final-package cold review or a guarantee of grading credit.

These are different model families and separate generated outputs on the same task, not two uses of ChatGPT/Codex. They share Purdue's API host, the same supplied sources, prompt and case. The second call did not receive the first output. The comparison therefore demonstrates differences and shared model errors; it does not turn the common underlying data into independently verified facts or establish that errors are statistically independent.

## My interpretation and reflection — pending

I still need to explain what I learn from the format difference and similar claims, what I accept/qualify/reject after checking evidence, and the effect on my recommendation. I also need my short reflection on what AI did well, where it struggled, and what I checked independently. My prior DCF and competition reviews remain preserved exactly in `ai-output-check.md`; no new personal conclusion is invented here.
