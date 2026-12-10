# Student-owned work: do not replace it with AI text

The professor requires a new human-authored, AI-off prediction committed before the capstone run, followed by its results. Existing Project 1/2 records and developer stress tests do not substitute. This guide is mechanical preparation, not a prediction or answer.

## Before the protected period

Understand the app, engine controls and units. Choose a genuinely material changed input and a case whose answer you have not already been shown. Do not ask AI to choose your expected direction, magnitude, reasoning or committee decision. The exposed deterministic controls are documented in the README. A new value must stay within the engine's bounds.

## With AI closed

1. Write `docs/changed-input-prediction.md` yourself. Record the control, old/new values and units; expected output direction and rough magnitude; financial reasoning; expected action and system-decision effect; your actual preparation time. Do not backdate anything.
2. Commit and push that unchanged file. Verify the prediction and commit on GitHub before running. Preserve the actual commit; do not overwrite the prediction after observing results.
3. Run the actual changed case and preserve the base, after and restoration evidence. You can operate the app and download outputs, or use the recording tool below. Do not use AI to edit or interpret the protected run.

```powershell
git add docs/changed-input-prediction.md
git commit -m "Preserve my pre-run capstone prediction"
git push
```

Do not continue to execution if the push fails. On GitHub open `docs/changed-input-prediction.md` and confirm your text and commit appear before the run. Keep the original file unchanged afterward. The provided `changed-input-prediction-template.md` is a blank format aid; copy it to the required filename and fill every section with AI closed. The template by itself is not a completed prediction.

Alternatively, after writing the prediction with AI closed, this prewritten local helper performs only the ordinary Git add/commit/push operations:

```powershell
.\.venv\Scripts\python.exe freeze_prediction.py
```

It checks the repository/branch, avoids committing unrelated staged files, and asks for `FREEZE` only after I have filled the form and before I run the changed case. It does not read, generate, critique or correct my prediction. Verify the printed GitHub commit link before execution. Disclose use of this mechanical helper; it does not prove authorship. Do not paste my uncommitted prediction into AI chat for a pre-run review.

Mechanical command conventions for the recorder:

| CLI control name | Baseline value | Units / allowed engine range |
|---|---:|---|
| `price` | `153.29` | USD/share, 1–1000; app widget shows 50–250 |
| `operating_margin_shift_pp` | `0` | Percentage points, −1.5 to +1.0 |
| `annual_cost` | `0` | Annual decimal, 0–0.05; the app widget shows up to 100 bp = 0.01 |
| `minimum_sgov` | `0.10` | Fraction of NAV, 0.10–0.50 |

This table identifies existing controls/units only; it does not choose my changed input or predict its effect. Choose a value whose result has not already been supplied in developer examples.

The optional execution recorder accepts `--control` and `--value`. Allowed control names are `price`, `operating_margin_shift_pp`, `annual_cost`, `minimum_sgov`. Use **your own selected value**; none is supplied here. `annual_cost` is a decimal, not basis points. Example command shape (replace the angle-bracket fields; do not paste them literally):

```text
.\.venv\Scripts\python.exe student_experiment.py --control <your_control> --value <your_value>
```

It refuses an uncommitted/unpushed prediction and records actual outputs without generating a diagnosis. Check the output includes correct units and a matching restored base. Independently write `docs/changed-input-results.md`: actual versus predicted results, why they differed or matched, actual finance/system decision effect, failure diagnosis if applicable, and restoration proof. Commit the evidence. A local tracking check is corroboration, not proof of independent authorship.

The recorder compares the prediction with its committed content while allowing only Windows CRLF versus Git LF line endings; wording and spacing must still match. It records both file and committed-content hashes. It performs only the deterministic numeric case and makes no generative-AI call.

After independently writing the results, preserve them and the actual output before reopening AI:

```powershell
git add docs/changed-input-results.md outputs/student-experiment
git commit -m "Preserve my changed-input run and reconciliation"
git push
```

If a mechanical error occurs during the AI-closed phase, retain its exact error and stop. Do not ask AI to supply a prediction or interpret an unfinished protected run. Preserve the original work and disclose any subsequent permitted technical assistance separately.

After this original record is frozen, disclose any later permitted AI formatting or critique separately. Never relabel a generated prediction as your own. The separate Week 15 fresh-case formative probe cannot retroactively repair this required record.

## Other student work

- Read and challenge the actual Purdue model response, then document a truthful disposition.
- Review the proposed policy and recommendation. Request changes you do not understand or agree with; a draft is not your approval.
- Arrange a reviewer to follow only the README. Preserve their actual environment, command, elapsed time, first failure and response. Developer automation is not a classmate cold review.
- Record the three distinct videos yourself, with face on camera unless accommodated. Actual captions become transcripts only after correction against the final recordings.
- Grant the instructional team access to the private repository before submitting. Do not make a source-rights claim simply by changing visibility.
