# Reuse, source boundaries and repairs

The original projects remain unchanged. `data/reuse-provenance.json` identifies twelve copied files, original and capstone hashes, available Project 2 commit, and the one package-import edit. Project 1 is an existing local distribution without an available Git commit; the audit does not invent one. My attestations in legacy files refer to earlier work, not approval of this capstone.

## Material sources and conventions

| Input | Source/as-of | Definition and treatment |
|---|---|---|
| Corporate statements | Saved Target FY2024/FY2025 10-K and Q2 FY2026 10-Q HTML under `reused/corporate/data/`; SEC URLs retained inside the reported-value ledger | USD millions; historical-reported ledger preserves financial period and locator. August balances are rolled forward as estimates, not reclassified as reported October facts. |
| Sales, costs, capex and working capital | `model-inputs-step6.json` | Six annual driver sets are explicit assumptions. FY2028 extra week is modeled; 52-week growth and 53-week reported sales are not confused. |
| FCFF | `financial_engine` and `valuation_engine` | NOPAT + D&A − capex − increase in operating working capital; future stub and five full years only. Elapsed period establishes cutoff, not an extra discounted cash flow. |
| EV/equity bridge | `model-inputs-step7.json`, `bridge_claim_items` and filing locators | Excess cash added, interest-bearing debt including finance leases deducted once, other net claims −$306m; operating leases stay in operating cash flow. Millions/million shares gives USD/share. |
| WACC | October corporate configuration | Treasury proxy 5.09%, ERP 4.20%, measured beta approximately 0.901, assumed pretax debt cost 6%, tax shield 24%. Equity weight approximately 81.93%; debt weight approximately 18.07%. Debt carrying value is a proxy, not observed market debt. |
| Terminal value | Same configuration | Growth 2%, incremental ROIC 12%, reinvestment growth/ROIC. Assumptions, not demonstrated sustainable economics; high terminal share is a material risk. |
| TGT reference price | Saved provider daily close $153.29 for October 19 | Unadjusted provider close, not independently established official exchange-auction print. Any other comparison price is labeled hypothetical. |
| ETF core | Reused Project 2 `data/prices.csv`, 60 monthly adjusted prices through September | Ratio-minus-one produces 59 returns; annual arithmetic means ×12 and sample volatility ×sqrt(12). Completed months have first-of-month labels. Original October download time is not independently authenticated. |
| DGS10 | Frozen November 20 source HTML, observation November 18 at 5.07% | Source hash/date/value verified. Monitoring evidence only; no rate-to-ETF-return transformation and no substitution into October WACC. |

SEC filing links: [FY2025 10-K](https://www.sec.gov/Archives/edgar/data/27419/000002741926000016/tgt-20260131.htm), [Q2 10-Q](https://www.sec.gov/Archives/edgar/data/27419/000002741926000042/tgt-20260801.htm). Detailed historical locators are in the copied ledger; copied HTML is reproducible evidence, not a claim of a fresh source retrieval.

## Responses to Project 1 feedback

| Earlier weakness | Capstone treatment | Remaining boundary |
|---|---|---|
| Debt cost not sourced; inconsistent market/book weight language | Explicitly identify the 6% assumption and debt carrying proxy everywhere; show WACC/growth sensitivity | No newly verified issuer bond yield or market debt value. Do not claim this gap is repaired by disclosure; defer production use. |
| Core peers weak | Do not use Walmart/Costco comparisons as independent confirmation or average them into value | A peer-multiple cross-check is not part of this capstone's decision evidence. No new peer-validation claim. |
| Slider bounds unvalidated | Restrict controls to labeled scenario probes; finite/unit checks and adverse funding failures stop reliance | Bounds are not economic confidence intervals or validated maximum downside. |
| Prediction/diagnosis/restoration missing | New prediction committed before the reported manual run; original output and restoration preserved | Original mistaken diagnosis and later AI-assisted correction remain separately visible in `changed-input-results.md`; AI-off authorship is reported, not independently proven. Old Project 1/2 records do not substitute. |
| Scripts used as transcripts | Preparation guides kept distinct from transcripts made from supplied recorded captions | Three actual links and caption-derived transcripts preserved; original SRTs retained, with three authorized editorial corrections explicitly labeled rather than described as verified different speech. |
| Stale pending statements and unreviewed assistant text | Readiness checklist and manifest distinguish artifacts present from verification limits | Recordings/evidence now present; Brightspace submission and receipt are not claimed. |
| AI dispositions vague | Actual prompt/output receipt and per-output independent challenge required | Synthetic guard fixtures are labeled tests, not actual model responses or student acceptance. |

## Interface correction demonstrated during development

Passing the reference ETF core's return and volatility through to a TGT-inclusive portfolio would be an unsupported claim: TGT returns/covariances are missing. The capstone therefore withholds combined metrics. This was an AI-assisted design challenge independently checked against the available asset universe in `portfolio_engine.TICKERS`. It is not a successful Purdue model call and does not satisfy the actual in-system AI evidence requirement.

## Rights and timing

SEC filings contain public issuer disclosures; no third-party Yahoo redistribution permission is asserted. The capstone preserves existing coursework files for reproducibility and was changed to public at the author's request. Neither public availability nor classroom purpose establishes redistribution permission. No unverified permission, original retrieval date or current source freshness is invented. Mixed capture dates are disclosed; this is not a live or historical trading strategy validation.
