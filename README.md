AI used: ChatGPT/Codex assisted with implementation, testing, source checks and document drafts. My actual Purdue GenAI call is recorded separately with its model, prompt and response. The analysis and the decision are mine.

Education only — not investment advice.

# Capstone — Integrated Financial Analysis System

For a classroom investment committee with no current Target holding, this system asks whether a Target sleeve is justified by a frozen valuation and how its downside scenario constrains position size. I accepted a prospective 12–24-month horizon, quarterly earnings review and earlier stop/reassessment triggers, together with the four classroom policy limits. No actual investment or investor-specific suitability is established.

**Two-part draft recommendation: defer Target at the saved price; defer the system for actual investment use.** Permit only a classroom evaluation after independent review. At the $153.29 saved provider close, the margin-of-safety screen fails. Low/base/high valuations reproduce approximately $86.04/$120.79/$153.12. The reference ETF core reproduces 70% SGOV / 30% ACWI, but its historical estimates do not describe an expanded portfolio containing Target.

## Start from a clean checkout

Python 3.12 or 3.13 must be installed. The reviewer used Python 3.13.14 on Windows.

### Windows: extract, open PowerShell, install and launch

1. Download the repository ZIP from GitHub's **Code → Download ZIP**, or use a clean Git checkout. The repository is public; no collaborator invitation is required to read it.
2. In Windows File Explorer, right-click the downloaded ZIP and select **Extract All**. Opening a ZIP in Chrome is not extraction.
3. Open the extracted inner folder containing **app.py**, **README.md** and **requirements.txt**.
4. Click File Explorer's address bar, type `powershell`, and press Enter. The PowerShell prompt must show that project folder, not `C:\Windows\system32`.
5. Run each line below separately. Wait for each command to finish before entering the next. **If installation reports an error, stop and resolve it before launching.**

The environment uses a shorter temporary path because an actual reviewer encountered Windows' path-length limit when installing inside a deeply nested ZIP folder:

```powershell
$reviewVenv = Join-Path $env:TEMP "fin439-review-1210"
python -m venv $reviewVenv
& "$reviewVenv\Scripts\python.exe" -m pip install -r requirements.txt
& "$reviewVenv\Scripts\python.exe" -m streamlit run app.py
```

6. Wait for **Successfully installed** before running the final launch line. Streamlit prints a **Local URL** and may open the browser automatically. If it does not, type the printed URL into Chrome. Use the printed port; another running app can occupy port 8501.
7. Leave the server's PowerShell window open while using the app. Press **Ctrl+C** there to stop it and return to the prompt.

Use an unused short environment name if `fin439-review-1210` already exists and you need a fresh-install check. A temporary environment can be removed by Windows cleanup; recreate it if that happens. In a new PowerShell window, first return to the project folder and set `$reviewVenv` to the same successful environment path before using its Python executable. The reported reviewer retry installed successfully and reproduced the base, changed and reset states; setup assistance and the original failure are preserved in [the review log](docs/cold-run-review.md). No registry change was required.

No market-data download or AI key is needed to open the numeric app. Without a real AI review the committee packet is withheld; an offline numeric run does not complete the generative-AI requirement.

On macOS or Linux, run these commands from the repository instead:

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python -m streamlit run app.py
```

For tests and numeric reproduction on macOS/Linux:

```bash
.venv/bin/python -m unittest discover -s tests -v
.venv/bin/python capstone_engine.py --output outputs/reproduced-results.json
```

These are the platform-equivalent commands; I have not yet recorded a successful macOS/Linux run. Actual execution evidence identifies its operating environment.

For Windows tests and numeric reproduction, use the successful environment in the same PowerShell session:

```powershell
& "$reviewVenv\Scripts\python.exe" -m unittest discover -s tests -v
& "$reviewVenv\Scripts\python.exe" capstone_engine.py --output outputs/reproduced-results.json
```

The second command writes a new timestamped developer run, not an AI-off student record. Original projects are not modified. Every imported source/code file is hash-checked against `data/reuse-provenance.json`; do not silently overwrite imports to clear a failure.

Current developer verification: **38 tests passed**; `outputs/current-test-verification.json` records the time, code commit, Python version and actual log. Earlier isolated and Git-exported checks each passed 32 tests; their historical records remain in `outputs/developer-verification.json` and `outputs/export-verification.json`. The current suite includes subsequent reset and recorder-integrity tests. UI checks use Streamlit's in-process runner; they are not an independent human visual/access review. Earlier server-health and dependency checks are historical evidence, not newly executed checks of a future final package.

## Actual AI component

`ai_review.py:run_genai_review` calls Purdue GenAI Studio. It interprets qualitative evidence and challenges the link between valuation and investment claims; code does not substitute a canned paragraph for that work. `validate_review` checks metrics, snapshot identity and exact evidence quotations. `committee_gate` withholds missing, invalid, blocking or unreviewed output. A valid response is not necessarily true: an explicit adversarial test demonstrates that limit.

Set `GENAI_API_KEY` and `GENAI_MODEL` locally. The app never requests or displays a secret. `.env.example` is a naming guide; the app does not automatically load `.env`. Obtain the actual available model ID from Purdue's `/api/models`; do not assume a display name works. See [AI setup and actual evidence](docs/ai-component.md). The documented manual route requires a real API/access failure, exact prompt, actual pasted output, attribution and independent validation. **An actual Purdue `gpt-oss:120b` response is preserved in `outputs/ai-review/first-review.json`; its guard passed but it contains a BLOCK finding. I rejected the DCF guarantee claim against the displayed warning and stated that the evidence supporting deferral remains unchanged. I also accepted the concern that competition language alone does not establish margin improvement. A second actual Gemma output, its original format failure and my comparison interpretation are preserved in `docs/ai-system-comparison.md`. Source/financial limitations, final package reconciliation and submission evidence remain open.**

## Integration and controls

Reused Project 1 `financial_engine` → `valuation_engine` → typed TGT USD/share contract → position rule → pro-rata funding from the reused Project 2 ETF core → total-reserve/source/accounting checks → generative evidence challenge → committee packet gate.

Controls: comparison price is hypothetical unless equal to the saved $153.29 close; a future operating-margin shift changes FY2027–FY2031 merchandise-cost shares; ETF cost, history window and SGOV floor vary separately. Proposed policy: 20% margin of safety, 5% TGT concentration cap, 0.5% NAV issuer loss-to-low-scenario budget, 0.5-point issuer weight grid. These are policy assumptions, not verified optimal settings.

The ETF core retains its own 6% estimated-net-return hurdle and five-point grid. The expanded portfolio has **no asserted expected return or volatility** because aligned TGT returns/covariances are not provided. A low DCF case is not a worst-case floor; a complete TGT loss costs its entire weight. The total portfolio can lose more through its other assets.

## Repository map

| Location | Purpose |
|---|---|
| `app.py` | Live web interface, results, actual AI route and evidence downloads |
| `capstone_engine.py` | Valuation/allocation integration and fail-closed interface checks |
| `reused/corporate/` | Named Project 1 engines, input snapshots and source HTML |
| `reused/investment/` | Project 2 portfolio engine and frozen signal evidence |
| `data/reuse-provenance.json` | Original and copied hashes; available source commit; exact import change |
| `outputs/reproduced-results.json` | Actual developer base/scenario outputs, inputs, dates and action |
| `tests/` | Known-answer, cross-component, failure and AI guard tests |
| `docs/decision-memo.md` | Two-part committee recommendation draft |
| `docs/validation-and-ai-use.md` | Tests, evidence graph, interface audit, failure budget and linked changed-input record |
| `docs/launch-post.md` | Approximately 800-word draft; publishing optional |
| `docs/video-recording-guide.md` | Short scripts and distinct recording actions; not transcripts |
| `docs/submission-checklist.md` | Actual completion status and remaining student work |
| `manifest.csv` | Fourteen-row submission index with actual video links, reported durations/playback, caption-based indices and attachment hashes |

## Sources and boundaries

Corporate cutoff: October 19, 2026. Estimated cutoff balances originate in August filings; model values are not current quotes. Corporate sources: [Target FY2025 10-K](https://www.sec.gov/Archives/edgar/data/27419/000002741926000016/tgt-20260131.htm) and [Q2 FY2026 10-Q](https://www.sec.gov/Archives/edgar/data/27419/000002741926000042/tgt-20260801.htm). The ETF file contains 60 completed-month price observations through September 2026. DGS10 is a separately frozen November 20 monitoring capture; it is not an optimizer input. This combined case is a retrospective classroom replay, not an as-of-October portfolio backtest. See [source and repair audit](docs/source-and-repair-audit.md).

Marginal debt cost, debt-value proxy, ROIC, cutoff cash/debt and dilution remain uncertain. No taxes, trading spreads, turnover, drawdown or personal liquidity needs are modeled. The original Yahoo retrieval timestamp and redistribution rights are unresolved. Copy hashes establish reproducibility, not economic accuracy or source permission. These limitations support deferral of production use.

Assignment: [Capstone requirements](https://github.com/CinderZhang/FIN43900-Fall2026/blob/main/projects/capstone-integrated-financial-analysis-system.md).
